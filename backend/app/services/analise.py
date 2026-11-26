from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.ai.validador_estrutural import obter_validador
from app.models import (
    AnaliseTrabalho,
    Documento,
    EstadoElemento,
    EstadoTrabalho,
    ResultadoElemento,
    Utilizador,
)
from app.services import documentos as servico_documentos
from app.services.analise_estrutural import analisar_estrutura_heuristica
from app.services import creditos as servico_creditos





def criar_analise(
    sessao: Session, utilizador: Utilizador, documento_id: int
) -> AnaliseTrabalho:
    documento: Documento = servico_documentos.obter_documento(
        sessao, utilizador, documento_id
    )
    versao = servico_documentos.obter_ultima_versao(documento)
    if versao is None or not versao.texto_extraido:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Documento sem texto extraído. Reenvia após processamento.",
        )

    servico_creditos.consumir_credito(
        sessao, utilizador, f"Análise estrutural do documento #{documento.id}"
    )
    analise = AnaliseTrabalho(
        documento_id=documento.id,
        utilizador_id=utilizador.id,
        estado=EstadoTrabalho.A_PROCESSAR,
    )
    sessao.add(analise)
    sessao.commit()
    sessao.refresh(analise)

    try:
        resultados = analisar_estrutura_heuristica(
            versao.texto_extraido, versao.mapa_paginas
        )

        em_falta = [
            r["elemento"]
            for r in resultados
            if r["estado"] == EstadoElemento.EM_FALTA
        ]

        try:
            validacoes = obter_validador().validar(versao.texto_extraido, em_falta)
        except Exception:
            validacoes = {}

        for r in resultados:
            validacao = validacoes.get(r["elemento"])
            if validacao and validacao.get("existe"):
                r["estado"] = EstadoElemento.ENCONTRADO
                r["confianca"] = 0.75
                r["localizacao"] = {"pagina": validacao.get("pagina")}
                titulo = validacao.get("titulo") or r["elemento"].value
                justificacao = validacao.get("justificacao", "")
                r["notas"] = f"Detetado por IA como '{titulo}'. {justificacao}".strip()

        for indice, dados in enumerate(resultados):
            sessao.add(
                ResultadoElemento(
                    analise_id=analise.id,
                    elemento=dados["elemento"],
                    estado=dados["estado"],
                    confianca=dados["confianca"],
                    localizacao=dados["localizacao"],
                    notas=dados["notas"],
                    ordem=indice,
                )
            )

        analise.estado = EstadoTrabalho.CONCLUIDO
        analise.concluido_em = datetime.now(timezone.utc)
        analise.mensagem_erro = None
    except Exception as erro:
        analise.estado = EstadoTrabalho.FALHADO
        analise.mensagem_erro = f"{erro.__class__.__name__}: {erro}"
        analise.concluido_em = datetime.now(timezone.utc)

    sessao.commit()
    sessao.refresh(analise)
    return analise


def listar_analises(
    sessao: Session, utilizador: Utilizador
) -> list[AnaliseTrabalho]:
    consulta = (
        select(AnaliseTrabalho)
        .where(AnaliseTrabalho.utilizador_id == utilizador.id)
        .order_by(AnaliseTrabalho.iniciado_em.desc())
        .options(selectinload(AnaliseTrabalho.resultados))
    )
    return list(sessao.scalars(consulta))


def obter_analise(
    sessao: Session, utilizador: Utilizador, analise_id: int
) -> AnaliseTrabalho:
    consulta = (
        select(AnaliseTrabalho)
        .where(
            AnaliseTrabalho.id == analise_id,
            AnaliseTrabalho.utilizador_id == utilizador.id,
        )
        .options(selectinload(AnaliseTrabalho.resultados))
    )
    analise = sessao.scalar(consulta)
    if analise is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Análise não encontrada.",
        )
    return analise


def contar_estados(analise: AnaliseTrabalho) -> tuple[int, int]:
    total = len(analise.resultados)
    encontrados = sum(
        1 for r in analise.resultados if r.estado == EstadoElemento.ENCONTRADO
    )
    return total, encontrados