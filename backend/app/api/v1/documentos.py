from fastapi import APIRouter, Depends, File, UploadFile, status
from sqlalchemy.orm import Session

from app.core.dependencias import obter_utilizador_actual
from app.db.sessao import obter_sessao
from app.models import Documento, Utilizador
from app.schemas.documento import (
    DocumentoDetalheResposta,
    DocumentoResposta,
    ListaDocumentosResposta,
)
from app.services import documentos as servico

router = APIRouter(prefix="/documentos", tags=["documentos"])


@router.post(
    "",
    response_model=DocumentoDetalheResposta,
    status_code=status.HTTP_201_CREATED,
)
async def carregar(
    ficheiro: UploadFile = File(...),
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> DocumentoDetalheResposta:
    documento = await servico.criar_documento(sessao, utilizador, ficheiro)
    versao = servico.obter_ultima_versao(documento)
    return DocumentoDetalheResposta(
        id=documento.id,
        nome_ficheiro=documento.nome_ficheiro,
        tipo_mime=documento.tipo_mime,
        tamanho_bytes=documento.tamanho_bytes,
        estado=documento.estado,
        mensagem_erro=documento.mensagem_erro,
        criado_em=documento.criado_em,
        texto_extraido=versao.texto_extraido if versao else None,
        mapa_paginas=versao.mapa_paginas if versao else None,
    )


@router.get("", response_model=ListaDocumentosResposta)
def listar(
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> ListaDocumentosResposta:
    lista = servico.listar_documentos(sessao, utilizador)
    return ListaDocumentosResposta(
        total=len(lista),
        items=[DocumentoResposta.model_validate(d) for d in lista],
    )


@router.get("/{documento_id}", response_model=DocumentoDetalheResposta)
def detalhe(
    documento_id: int,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> DocumentoDetalheResposta:
    documento: Documento = servico.obter_documento(sessao, utilizador, documento_id)
    versao = servico.obter_ultima_versao(documento)
    return DocumentoDetalheResposta(
        id=documento.id,
        nome_ficheiro=documento.nome_ficheiro,
        tipo_mime=documento.tipo_mime,
        tamanho_bytes=documento.tamanho_bytes,
        estado=documento.estado,
        mensagem_erro=documento.mensagem_erro,
        criado_em=documento.criado_em,
        texto_extraido=versao.texto_extraido if versao else None,
        mapa_paginas=versao.mapa_paginas if versao else None,
    )


@router.delete("/{documento_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(
    documento_id: int,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> None:
    servico.eliminar_documento(sessao, utilizador, documento_id)

