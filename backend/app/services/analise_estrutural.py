import re

from app.models.analise import ElementoTCC, EstadoElemento

PADROES: dict[ElementoTCC, list[re.Pattern]] = {
    ElementoTCC.RESUMO: [
        re.compile(r"^\s*(resumo|abstract|sum[aá]rio\s+executivo)\b", re.IGNORECASE | re.MULTILINE),
    ],
    ElementoTCC.INTRODUCAO: [
        re.compile(r"^\s*(?:1\.?\s*)?(introdu[cç][aã]o|contextualiza[cç][aã]o|enquadramento(?:\s+te[oó]rico)?)\b", re.IGNORECASE | re.MULTILINE),
    ],
    ElementoTCC.PROBLEMA: [
        re.compile(
            r"^\s*(?:\d+\.?\s*)?(problema(?:\s+de\s+investiga[cç][aã]o)?|quest[aã]o\s+de\s+investiga[cç][aã]o|pergunta\s+de\s+partida|formula[cç][aã]o\s+do\s+problema)\b",
            re.IGNORECASE | re.MULTILINE,
        ),
    ],
    ElementoTCC.OBJETIVOS: [
        re.compile(
            r"^\s*(?:\d+\.?\s*)?(objetivos?(?:\s+(geral|espec[ií]ficos?))?|finalidades?)\b",
            re.IGNORECASE | re.MULTILINE,
        ),
    ],
    ElementoTCC.JUSTIFICACAO: [
        re.compile(
            r"^\s*(?:\d+\.?\s*)?(justifica(?:ç|c)[aã]o|justificativa|relev[aâ]ncia(?:\s+(do|da)\s+estudo)?|motiva(?:ç|c)[aã]o)\b",
            re.IGNORECASE | re.MULTILINE,
        ),
    ],
    ElementoTCC.METODOLOGIA: [
        re.compile(
            r"^\s*(?:\d+\.?\s*)?(metodologia|m[eé]todos?|materiais\s+e\s+m[eé]todos|procedimentos?\s+metodol[oó]gicos?|delineamento|desenho\s+da\s+pesquisa|abordagem\s+metodol[oó]gica)\b",
            re.IGNORECASE | re.MULTILINE,
        ),
    ],
    ElementoTCC.DESENVOLVIMENTO: [
        re.compile(
            r"^\s*(?:\d+\.?\s*)?(desenvolvimento|revis[aã]o\s+(?:da\s+)?literatura|fundamenta(?:ç|c)[aã]o\s+te[oó]rica|referencial\s+te[oó]rico|quadro\s+te[oó]rico|estado\s+da\s+arte)\b",
            re.IGNORECASE | re.MULTILINE,
        ),
    ],
    ElementoTCC.CONCLUSAO: [
        re.compile(
            r"^\s*(?:\d+\.?\s*)?(conclus[aã]o|considera(?:ç|c)[oõ]es\s+finais|considera(?:ç|c)[oõ]es\s+conclusivas|notas\s+finais|s[ií]ntese\s+final)\b",
            re.IGNORECASE | re.MULTILINE,
        ),
    ],
    ElementoTCC.REFERENCIAS: [
        re.compile(
            r"^\s*(refer[eê]ncias(?:\s+bibliogr[aá]ficas)?|bibliografia|fontes\s+consultadas|refer[eê]ncias\s+consultadas)\b",
            re.IGNORECASE | re.MULTILINE,
        ),
    ],
}

PALAVRAS_CAPA = [
    "universidade", "faculdade", "instituto", "escola",
    "departamento", "curso", "licenciatura", "mestrado",
    "engenharia", "ciências", "trabalho de fim de curso",
    "trabalho de conclusão de curso", "tcc", "monografia",
    "dissertação", "tese",
]


def _detetar_capa(texto: str) -> tuple[bool, float, dict | None]:
    inicio = texto[:2000].lower()
    encontrados = [p for p in PALAVRAS_CAPA if p in inicio]
    if len(encontrados) >= 2:
        return True, min(0.7 + 0.05 * len(encontrados), 0.95), {"offset": 0, "pagina": 1}
    if encontrados:
        return True, 0.5, {"offset": 0, "pagina": 1}
    return False, 0.0, None


def _pagina_no_offset(offset: int, mapa: list) -> int | None:
    if not mapa:
        return None
    for entrada in mapa:
        if entrada.get("inicio", 0) <= offset <= entrada.get("fim", 0):
            return entrada.get("pagina") or entrada.get("paragrafo")
    return None


def analisar_estrutura_heuristica(texto: str, mapa_paginas: list) -> list[dict]:
    resultados: list[dict] = []

    encontrada_capa, confianca_capa, loc_capa = _detetar_capa(texto)
    resultados.append(
        {
            "elemento": ElementoTCC.CAPA,
            "estado": EstadoElemento.ENCONTRADO if encontrada_capa else EstadoElemento.EM_FALTA,
            "confianca": round(confianca_capa, 2),
            "localizacao": loc_capa,
            "notas": "Elementos institucionais detetados nas primeiras linhas."
            if encontrada_capa
            else "Não foram detetadas palavras institucionais típicas de capa.",
            "origem": "heuristica",
        }
    )

    for elemento, padroes in PADROES.items():
        ocorrencia = None
        for padrao in padroes:
            match = padrao.search(texto)
            if match:
                ocorrencia = match
                break

        if ocorrencia:
            offset = ocorrencia.start()
            resultados.append(
                {
                    "elemento": elemento,
                    "estado": EstadoElemento.ENCONTRADO,
                    "confianca": 0.85,
                    "localizacao": {"offset": offset, "pagina": _pagina_no_offset(offset, mapa_paginas)},
                    "notas": None,
                    "origem": "heuristica",
                }
            )
        else:
            resultados.append(
                {
                    "elemento": elemento,
                    "estado": EstadoElemento.EM_FALTA,
                    "confianca": 0.6,
                    "localizacao": None,
                    "notas": None,
                    "origem": "heuristica",
                }
            )

    return resultados
