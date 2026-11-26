from app.schemas.autenticacao import LoginPedido, RegistoPedido, TokenResposta
from app.schemas.utilizador import InstituicaoResposta, UtilizadorResposta
from app.schemas.documento import (
    DocumentoDetalheResposta,
    DocumentoResposta,
    ListaDocumentosResposta,
)
from app.schemas.correcao import (
    CorrecaoListaResposta,
    CorrecaoPedido,
    CorrecaoResposta,
    SugestaoResposta,
)
from app.schemas.analise import (
    AnaliseListaResposta,
    AnaliseResposta,
    ResultadoElementoResposta,
)

from app.schemas.creditos import SaldoResposta, TransacaoResposta
from app.schemas.relatorio import (
    GerarRelatorioPedido,
    RelatorioListaResposta,
    RelatorioResposta,
)




__all__ = [
    "RegistoPedido",
    "LoginPedido",
    "TokenResposta",
    "UtilizadorResposta",
    
    "InstituicaoResposta",
    
    "DocumentoResposta",
    "DocumentoDetalheResposta",
    "ListaDocumentosResposta",
    
    "CorrecaoPedido",
    "CorrecaoResposta",
    "CorrecaoListaResposta",
    "SugestaoResposta",
    
    "AnaliseResposta",
    "AnaliseListaResposta",
    "ResultadoElementoResposta",

    "SaldoResposta",
    "TransacaoResposta",

    "RelatorioListaResposta",
    "RelatorioResposta",
    "GerarRelatorioPedido",
]
