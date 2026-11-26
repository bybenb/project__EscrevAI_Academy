import json

from groq import Groq

from app.ai.provedor import ProvedorIA, RespostaCorrecaoIA, SugestaoIA
from app.core.configuracao import configuracao

PROMPT_SISTEMA = """És um corretor profissional de textos académicos.
Corrige erros ortográficos, gramaticais, de pontuação e concordância.
Melhora clareza e fluidez preservando rigorosamente o significado original.

Responde APENAS com JSON válido, sem markdown, no seguinte formato:
{
  "texto_corrigido": "texto completo corrigido",
  "sugestoes": [
    {
      "original": "trecho original",
      "corrigido": "trecho corrigido",
      "tipo": "ortografia",
      "explicacao": "razão breve"
    }
  ]
}

O campo "tipo" DEVE ser APENAS UMA das seguintes palavras exatas: 
"ortografia", "gramatica", "pontuacao", "concordancia" ou "clareza".
Não uses "|" nem combines palavras. Escolhe a categoria que melhor descreve a correção.
"""

class ProvedorGroq:
    def __init__(self) -> None:
        self._cliente = Groq(api_key=configuracao.GROQ_API_KEY)
        self._modelo = configuracao.MODELO_IA_PADRAO

    def corrigir_texto(self, texto: str, idioma: str) -> RespostaCorrecaoIA:
        if not configuracao.GROQ_API_KEY:
            raise RuntimeError("GROQ_API_KEY não configurada.")

        idioma_nome = {"pt": "português", "en": "inglês"}.get(idioma, idioma)

        resposta = self._cliente.chat.completions.create(
            model=self._modelo,
            messages=[
                {"role": "system", "content": PROMPT_SISTEMA},
                {
                    "role": "user",
                    "content": f"Idioma: {idioma_nome}\n\nTexto:\n{texto}",
                },
            ],
            temperature=0.2,
            response_format={"type": "json_object"},
        )

        conteudo = resposta.choices[0].message.content or "{}"
        dados = json.loads(conteudo)

        return RespostaCorrecaoIA(
            texto_corrigido=dados.get("texto_corrigido", texto),
            sugestoes=[SugestaoIA(**s) for s in dados.get("sugestoes", [])],
        )


_provedor: ProvedorGroq | None = None


def obter_provedor() -> ProvedorIA:
    global _provedor
    if _provedor is None:
        _provedor = ProvedorGroq()
    return _provedor