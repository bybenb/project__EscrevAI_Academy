import json

from groq import Groq

from app.core.configuracao import configuracao
from app.models.analise import ElementoTCC

PROMPT_VALIDACAO = """És um revisor académico especializado em estrutura de TCC.
Vais receber uma lista de elementos estruturais que NÃO foram encontrados por heurística, e o texto do trabalho.
Para CADA elemento, verifica se ele existe no texto com outro título.

Elementos possíveis: __ELEMENTOS__

Responde APENAS com JSON válido, sem markdown, no formato:
{
  "resultados": [
    {
      "elemento": "nome_do_elemento",
      "existe": true,
      "titulo_encontrado": "título real, se existir",
      "pagina_aproximada": 3,
      "justificacao": "razão breve"
    }
  ]
}
"""


class ValidadorEstrutural:
    def __init__(self) -> None:
        self._cliente = Groq(api_key=configuracao.GROQ_API_KEY)
        self._modelo = configuracao.MODELO_IA_PADRAO

    def validar(
        self, texto: str, elementos_em_falta: list[ElementoTCC]
    ) -> dict[ElementoTCC, dict]:
        if not elementos_em_falta:
            return {}
        if not configuracao.GROQ_API_KEY:
            return {}

        nomes = ", ".join(e.value for e in elementos_em_falta)
        recorte = texto[:6000] if len(texto) > 6000 else texto
        if len(texto) > 6000:
            recorte += "\n\n[... resto do documento omitido por brevidade ...]"

        prompt = PROMPT_VALIDACAO.replace("__ELEMENTOS__", nomes)

        try:
            resposta = self._cliente.chat.completions.create(
                model=self._modelo,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": recorte},
                ],
                temperature=0.0,
                response_format={"type": "json_object"},
            )
            dados = json.loads(resposta.choices[0].message.content or "{}")
            return self._interpretar(dados, elementos_em_falta)
        except Exception:
            return {}

    def _interpretar(
        self, dados: dict, elementos_esperados: list[ElementoTCC]
    ) -> dict[ElementoTCC, dict]:
        mapa: dict[ElementoTCC, dict] = {}
        for item in dados.get("resultados", []):
            try:
                elemento = ElementoTCC(item.get("elemento", ""))
            except ValueError:
                continue
            if elemento not in elementos_esperados:
                continue
            mapa[elemento] = {
                "existe": bool(item.get("existe")),
                "titulo": item.get("titulo_encontrado"),
                "pagina": item.get("pagina_aproximada"),
                "justificacao": item.get("justificacao", ""),
            }
        return mapa


_validador: ValidadorEstrutural | None = None


def obter_validador() -> ValidadorEstrutural:
    global _validador
    if _validador is None:
        _validador = ValidadorEstrutural()
    return _validador