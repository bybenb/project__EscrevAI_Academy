import uuid
from pathlib import Path

import fitz
from docx import Document as LerDocx
from fastapi import HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.configuracao import configuracao
from app.models import Documento, EstadoDocumento, Utilizador, VersaoDocumento

EXTENSOES_PERMITIDAS = {
    "pdf": "application/pdf",
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}
TAMANHO_MAXIMO = configuracao.TAMANHO_MAXIMO_UPLOAD_MB * 1024 * 1024


def _pasta_utilizador(utilizador_id: int) -> Path:
    pasta = Path(configuracao.DIRETORIO_ARMAZENAMENTO) / str(utilizador_id)
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta


def _extensao(nome_ficheiro: str) -> str:
    if "." not in nome_ficheiro:
        return ""
    return nome_ficheiro.rsplit(".", 1)[1].lower()


def _extrair_pdf(caminho: Path) -> tuple[str, list[dict]]:
    partes: list[str] = []
    mapa: list[dict] = []
    cursor = 0
    with fitz.open(caminho) as pdf:
        for numero, pagina in enumerate(pdf, start=1):
            texto = pagina.get_text()
            partes.append(texto)
            mapa.append(
                {
                    "pagina": numero,
                    "inicio": cursor,
                    "fim": cursor + len(texto),
                }
            )
            cursor += len(texto) + 1
            partes.append("\n")
    return "".join(partes).strip(), mapa


def _extrair_docx(caminho: Path) -> tuple[str, list[dict]]:
    doc = LerDocx(str(caminho))
    mapa: list[dict] = []
    partes: list[str] = []
    cursor = 0
    for numero, paragrafo in enumerate(doc.paragraphs, start=1):
        texto = paragrafo.text
        if not texto.strip():
            continue
        partes.append(texto + "\n")
        mapa.append(
            {
                "paragrafo": numero,
                "estilo": paragrafo.style.name if paragrafo.style else None,
                "inicio": cursor,
                "fim": cursor + len(texto),
            }
        )
        cursor += len(texto) + 1
    return "".join(partes).strip(), mapa


def _extrair_texto(caminho: Path, extensao: str) -> tuple[str, list[dict]]:
    if extensao == "pdf":
        return _extrair_pdf(caminho)
    if extensao == "docx":
        return _extrair_docx(caminho)
    raise ValueError(f"Formato não suportado: {extensao}")


async def criar_documento(
    sessao: Session,
    utilizador: Utilizador,
    ficheiro: UploadFile,
) -> Documento:
    extensao = _extensao(ficheiro.filename or "")
    if extensao not in EXTENSOES_PERMITIDAS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Formato não suportado. Envie PDF ou DOCX.",
        )

    conteudo = await ficheiro.read()
    if len(conteudo) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ficheiro vazio.",
        )
    if len(conteudo) > TAMANHO_MAXIMO:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"Ficheiro maior que {configuracao.TAMANHO_MAXIMO_UPLOAD_MB} MB.",
        )

    nome_unico = f"{uuid.uuid4().hex}.{extensao}"
    caminho = _pasta_utilizador(utilizador.id) / nome_unico
    caminho.write_bytes(conteudo)

    documento = Documento(
        utilizador_id=utilizador.id,
        instituicao_id=utilizador.instituicao_id,
        nome_ficheiro=ficheiro.filename or nome_unico,
        tipo_mime=EXTENSOES_PERMITIDAS[extensao],
        tamanho_bytes=len(conteudo),
        caminho_armazenamento=str(caminho),
        estado=EstadoDocumento.A_PROCESSAR,
    )
    sessao.add(documento)
    sessao.commit()
    sessao.refresh(documento)

    try:
        texto, mapa = _extrair_texto(caminho, extensao)
        if not texto.strip():
            raise ValueError("Nenhum texto extraído (possível PDF digitalizado).")

        versao = VersaoDocumento(
            documento_id=documento.id,
            numero_versao=1,
            texto_extraido=texto,
            mapa_paginas=mapa,
        )
        sessao.add(versao)
        documento.estado = EstadoDocumento.PRONTO
        documento.mensagem_erro = None
    except Exception as erro:
        documento.estado = EstadoDocumento.FALHADO
        documento.mensagem_erro = f"{erro.__class__.__name__}: {erro}"

    sessao.commit()
    sessao.refresh(documento)
    return documento


def listar_documentos(sessao: Session, utilizador: Utilizador) -> list[Documento]:
    consulta = (
        select(Documento)
        .where(Documento.utilizador_id == utilizador.id)
        .order_by(Documento.criado_em.desc())
    )
    return list(sessao.scalars(consulta))


def obter_documento(
    sessao: Session, utilizador: Utilizador, documento_id: int
) -> Documento:
    documento = sessao.get(Documento, documento_id)
    if documento is None or documento.utilizador_id != utilizador.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Documento não encontrado.",
        )
    return documento


def obter_ultima_versao(documento: Documento) -> VersaoDocumento | None:
    if not documento.versoes:
        return None
    return max(documento.versoes, key=lambda v: v.numero_versao)


def eliminar_documento(
    sessao: Session, utilizador: Utilizador, documento_id: int
) -> None:
    documento = obter_documento(sessao, utilizador, documento_id)
    try:
        Path(documento.caminho_armazenamento).unlink(missing_ok=True)
    except OSError:
        pass
    sessao.delete(documento)
    sessao.commit()