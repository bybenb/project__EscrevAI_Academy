from pathlib import Path

from docx import Document as NovoDocx
from docx.shared import Pt
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.configuracao import configuracao
from app.models import (
    AnaliseTrabalho,
    Correcao,
    Documento,
    Relatorio,
    ResultadoElemento,
    TipoRelatorio,
    Utilizador,
    VersaoDocumento,
)
from app.services import analise as servico_analise
from app.services import correcoes as servico_correcoes
from app.services import documentos as servico_documentos

ROTULOS_ELEMENTOS = {
    "capa": "Capa",
    "resumo": "Resumo / Abstract",
    "introducao": "Introdução",
    "problema": "Problema de Investigação",
    "objetivos": "Objetivos",
    "justificacao": "Justificação",
    "metodologia": "Metodologia",
    "desenvolvimento": "Desenvolvimento",
    "conclusao": "Conclusão",
    "referencias": "Referências",
}

ROTULOS_ESTADOS = {
    "encontrado": "Presente",
    "em_falta": "Em falta",
    "necessita_revisao": "Necessita revisão",
    "requer_humano": "Requer avaliação humana",
}


def _gerar_payload_correcao(correcao: Correcao) -> dict:
    return {
        "tipo": "correcao",
        "idioma": correcao.idioma.value,
        "modelo": correcao.modelo_utilizado,
        "texto_original": correcao.texto_original,
        "texto_corrigido": correcao.texto_corrigido,
        "total_sugestoes": len(correcao.sugestoes),
        "sugestoes": [
            {
                "tipo": s.tipo,
                "original": s.original,
                "corrigido": s.corrigido,
                "explicacao": s.explicacao,
                "aceite": s.aceite,
            }
            for s in correcao.sugestoes
        ],
    }


def _gerar_payload_analise(analise: AnaliseTrabalho) -> dict:
    return {
        "tipo": "analise",
        "total_elementos": len(analise.resultados),
        "total_encontrados": sum(
            1 for r in analise.resultados if r.estado.value == "encontrado"
        ),
        "elementos": [
            {
                "elemento": r.elemento.value,
                "estado": r.estado.value,
                "confianca": r.confianca,
                "localizacao": r.localizacao,
                "notas": r.notas,
            }
            for r in analise.resultados
        ],
    }


def criar_relatorio(
    sessao: Session,
    utilizador: Utilizador,
    correcao_id: int | None,
    analise_id: int | None,
) -> Relatorio:
    if not correcao_id and not analise_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Indica correcao_id, analise_id ou ambos.",
        )

    correcao: Correcao | None = None
    analise: AnaliseTrabalho | None = None
    documento_id: int | None = None

    if correcao_id:
        correcao = servico_correcoes.obter_correcao(sessao, utilizador, correcao_id)
        documento_id = correcao.documento_id

    if analise_id:
        analise = servico_analise.obter_analise(sessao, utilizador, analise_id)
        documento_id = analise.documento_id

    if correcao and analise:
        tipo = TipoRelatorio.COMBINADO
        titulo = f"Relatório combinado — Correção #{correcao.id} + Análise #{analise.id}"
        payload = {
            "tipo": "combinado",
            "correcao": _gerar_payload_correcao(correcao),
            "analise": _gerar_payload_analise(analise),
        }
    elif correcao:
        tipo = TipoRelatorio.CORRECAO
        titulo = f"Relatório de correção #{correcao.id}"
        payload = _gerar_payload_correcao(correcao)
    else:
        tipo = TipoRelatorio.ANALISE
        titulo = f"Relatório de análise #{analise.id}"
        payload = _gerar_payload_analise(analise)

    relatorio = Relatorio(
        utilizador_id=utilizador.id,
        documento_id=documento_id,
        correcao_id=correcao.id if correcao else None,
        analise_id=analise.id if analise else None,
        tipo=tipo,
        titulo=titulo,
        payload=payload,
    )
    sessao.add(relatorio)
    sessao.commit()
    sessao.refresh(relatorio)
    return relatorio


def listar_relatorios(sessao: Session, utilizador: Utilizador) -> list[Relatorio]:
    consulta = (
        select(Relatorio)
        .where(Relatorio.utilizador_id == utilizador.id)
        .order_by(Relatorio.criado_em.desc())
    )
    return list(sessao.scalars(consulta))


def obter_relatorio(
    sessao: Session, utilizador: Utilizador, relatorio_id: int
) -> Relatorio:
    relatorio = sessao.get(Relatorio, relatorio_id)
    if relatorio is None or relatorio.utilizador_id != utilizador.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relatório não encontrado.",
        )
    return relatorio


def _estilo_titulo(doc: NovoDocx, texto: str) -> None:
    p = doc.add_paragraph()
    run = p.add_run(texto)
    run.bold = True
    run.font.size = Pt(16)


def _estilo_subtitulo(doc: NovoDocx, texto: str) -> None:
    p = doc.add_paragraph()
    run = p.add_run(texto)
    run.bold = True
    run.font.size = Pt(13)


def _exportar_correcao(doc: NovoDocx, dados: dict) -> None:
    _estilo_subtitulo(doc, "Texto corrigido")
    doc.add_paragraph(dados["texto_corrigido"])

    doc.add_paragraph()
    _estilo_subtitulo(doc, f"Sugestões ({dados['total_sugestoes']})")
    if not dados["sugestoes"]:
        doc.add_paragraph("Sem sugestões.")
        return

    for i, s in enumerate(dados["sugestoes"], start=1):
        p = doc.add_paragraph()
        run = p.add_run(f"{i}. [{s['tipo']}] ")
        run.bold = True
        p.add_run(f"{s['original']} → {s['corrigido']}")
        if s.get("explicacao"):
            doc.add_paragraph(f"   {s['explicacao']}")
        estado = "aceite" if s["aceite"] is True else "rejeitada" if s["aceite"] is False else "pendente"
        doc.add_paragraph(f"   Estado: {estado}")


def _exportar_analise(doc: NovoDocx, dados: dict) -> None:
    _estilo_subtitulo(
        doc,
        f"Análise estrutural — {dados['total_encontrados']}/{dados['total_elementos']} elementos",
    )
    if not dados["elementos"]:
        doc.add_paragraph("Sem resultados.")
        return

    for e in dados["elementos"]:
        p = doc.add_paragraph()
        run = p.add_run(ROTULOS_ELEMENTOS.get(e["elemento"], e["elemento"]))
        run.bold = True
        estado_rotulo = ROTULOS_ESTADOS.get(e["estado"], e["estado"])
        doc.add_paragraph(f"   Estado: {estado_rotulo}")
        doc.add_paragraph(f"   Confiança: {int(e['confianca'] * 100)}%")
        if e.get("localizacao") and e["localizacao"].get("pagina"):
            doc.add_paragraph(f"   Página: {e['localizacao']['pagina']}")
        if e.get("notas"):
            doc.add_paragraph(f"   Notas: {e['notas']}")


def exportar_docx(
    sessao: Session, utilizador: Utilizador, relatorio_id: int
) -> Path:
    relatorio = obter_relatorio(sessao, utilizador, relatorio_id)
    pasta = Path(configuracao.DIRETORIO_ARMAZENAMENTO) / str(utilizador.id) / "relatorios"
    pasta.mkdir(parents=True, exist_ok=True)
    caminho = pasta / f"relatorio_{relatorio.id}.docx"

    doc = NovoDocx()
    _estilo_titulo(doc, "EscrevAI Academic — Relatório")
    doc.add_paragraph(relatorio.titulo)
    doc.add_paragraph(
        f"Gerado em: {relatorio.criado_em.strftime('%d/%m/%Y %H:%M')}"
    )

    if relatorio.documento_id:
        documento = sessao.get(Documento, relatorio.documento_id)
        if documento:
            doc.add_paragraph(f"Documento: {documento.nome_ficheiro}")

    doc.add_paragraph()

    payload = relatorio.payload
    if payload.get("tipo") == "combinado":
        _exportar_correcao(doc, payload["correcao"])
        doc.add_page_break()
        _exportar_analise(doc, payload["analise"])
    elif payload.get("tipo") == "correcao":
        _exportar_correcao(doc, payload)
    elif payload.get("tipo") == "analise":
        _exportar_analise(doc, payload)

    doc.save(str(caminho))
    return caminho