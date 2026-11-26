from pathlib import Path

from fastapi import APIRouter, Depends, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.core.dependencias import obter_utilizador_actual
from app.db.sessao import obter_sessao
from app.models import Utilizador
from app.schemas.relatorio import (
    GerarRelatorioPedido,
    RelatorioListaResposta,
    RelatorioResposta,
)
from app.services import relatorios as servico

router = APIRouter(prefix="/relatorios", tags=["relatorios"])


@router.post(
    "",
    response_model=RelatorioResposta,
    status_code=status.HTTP_201_CREATED,
)
def gerar(
    dados: GerarRelatorioPedido,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> RelatorioResposta:
    relatorio = servico.criar_relatorio(
        sessao, utilizador, dados.correcao_id, dados.analise_id
    )
    return RelatorioResposta.model_validate(relatorio)


@router.get("", response_model=list[RelatorioListaResposta])
def listar(
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> list[RelatorioListaResposta]:
    return [
        RelatorioListaResposta.model_validate(r)
        for r in servico.listar_relatorios(sessao, utilizador)
    ]


@router.get("/{relatorio_id}", response_model=RelatorioResposta)
def detalhe(
    relatorio_id: int,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> RelatorioResposta:
    relatorio = servico.obter_relatorio(sessao, utilizador, relatorio_id)
    return RelatorioResposta.model_validate(relatorio)


@router.get("/{relatorio_id}/exportar")
def exportar(
    relatorio_id: int,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> FileResponse:
    caminho: Path = servico.exportar_docx(sessao, utilizador, relatorio_id)
    return FileResponse(
        path=caminho,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename=f"escrevai_relatorio_{relatorio_id}.docx",
    )