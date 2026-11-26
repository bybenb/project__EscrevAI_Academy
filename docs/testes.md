# Relatório de Testes — EscrevAI Academic MVP

Data: [data]
Ambiente: Desenvolvimento local + Neon (PostgreSQL)

## Resultados

| # | Critério | Estado | Notas |
|---|---|---|---|
| 1 | Autenticação | ✅ | Registo, login, logout, redirecionamento |
| 2 | Upload PDF/DOCX | ✅ | Validação de formato e tamanho |
| 3 | Extracção de texto | ✅ | PDF e DOCX testados |
| 4 | Correcção PT | ✅ | Groq com openai/gpt-oss-120b |
| 5 | Sugestões | ✅ | Aceitar/rejeitar persistentes |
| 6 | Análise estrutural | ✅ | Heurística + fallback IA |
| 7 | Relatórios | ✅ | Correção, análise e combinado |
| 8 | Exportação DOCX | ✅ | Abre em Word/LibreOffice |
| 9 | Original preservado | ✅ | Versões separadas |
| 10 | Tratamento de erros | ✅ | 402, 413, 400, 502 testados |
| 11 | Isolamento por utilizador | ✅ | User B não acede a User A |

## Limitações conhecidas
- Processamento síncrono (sem filas).
- OCR não implementado (PDF digitalizado falha com mensagem).
- Sem painel admin (créditos adicionados via SQL).
- Sem RAG (v2.1).

## Próximos passos
- v2.1: RAG com base de conhecimento institucional.
- v2.1: OCR com Tesseract.
- v3.0: Área de orientadores, comentários, versões comparadas.