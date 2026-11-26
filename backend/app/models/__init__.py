from app.models.instituicao import Instituicao
from app.models.utilizador import PerfilUtilizador, Utilizador
from app.models.documento import Documento, EstadoDocumento, VersaoDocumento
from app.models.correcao import Correcao, IdiomaTexto, Sugestao
from app.models.analise import (
    AnaliseTrabalho,
    ElementoTCC,
    EstadoElemento,
    EstadoTrabalho,
    ResultadoElemento,
)


from app.models.transacao_credito import TipoTransacao, TransacaoCredito
from app.models.relatorio import Relatorio, TipoRelatorio



__all__ = [
    "Instituicao",
    "Utilizador",
    "PerfilUtilizador",
    "Documento",
    "VersaoDocumento",
    "EstadoDocumento",
    "Correcao",
    "Sugestao",
    "IdiomaTexto",
    "AnaliseTrabalho",
    "ResultadoElemento",
    "EstadoTrabalho",
    "EstadoElemento",
    "ElementoTCC",
    "TransacaoCredito",
    "TipoTransacao",
    "Relatorio",
    "TipoRelatorio",
]
