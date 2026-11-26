import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { api } from "../lib/api";
import { Layout } from "../components/Layout";

type DocumentoDetalhe = {
  id: number;
  nome_ficheiro: string;
  estado: string;
  mensagem_erro: string | null;
  texto_extraido: string | null;
  mapa_paginas: any[] | null;
  criado_em: string;
};

export default function DocumentoDetalhe() {
  const { id } = useParams<{ id: string }>();
  const navegar = useNavigate();
  const [documento, setDocumento] = useState<DocumentoDetalhe | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [aAnalisar, setAAnalisar] = useState(false);

  useEffect(() => {
    api
      .get<DocumentoDetalhe>(`/documentos/${id}`)
      .then((r) => setDocumento(r.data))
      .catch(() => setErro("Documento não encontrado."));
  }, [id]);

  async function iniciarAnalise() {
    if (!documento) return;
    setAAnalisar(true);
    try {
      const resposta = await api.post<{ id: number }>(
        `/analises/documentos/${documento.id}`
      );
      navegar(`/analises/${resposta.data.id}`);
    } catch (e: any) {
        if (e.response?.status === 402) {
          if (confirm("Sem créditos disponíveis. Queres ver os planos?")) {
            navegar("/planos");
          }
        } else {
          alert(e.response?.data?.detail ?? "Falha ao iniciar análise.");
        }
      } finally {
      setAAnalisar(false);
    }
  }

  return (
    <Layout>
      <Link to="/documentos" className="text-sm text-slate-500 hover:underline">
        ← Voltar
      </Link>

      {erro && <p className="text-red-600 mt-4">{erro}</p>}

      {documento && (
        <div className="mt-4">
          <h1 className="text-2xl font-bold">{documento.nome_ficheiro}</h1>
          <p className="text-sm text-slate-500 mb-3">
            Estado: <strong>{documento.estado}</strong> ·{" "}
            {new Date(documento.criado_em).toLocaleString("pt-PT")}
          </p>

          <button
            onClick={iniciarAnalise}
            disabled={aAnalisar || documento.estado !== "pronto"}
            className="bg-slate-800 text-white px-4 py-2 rounded-lg hover:bg-slate-900 disabled:opacity-50 mb-4"
          >
            {aAnalisar ? "A analisar..." : "Analisar estrutura de TCC"}
          </button>

          {documento.mensagem_erro && (
            <div className="bg-red-50 border border-red-200 text-red-700 rounded-lg p-3 mb-4 text-sm">
              {documento.mensagem_erro}
            </div>
          )}

          {documento.texto_extraido ? (
            <div className="bg-white border border-slate-200 rounded-lg p-4">
              <h2 className="font-semibold text-slate-700 mb-2">Texto extraído</h2>
              <pre className="whitespace-pre-wrap text-sm text-slate-800 max-h-[60vh] overflow-auto">
                {documento.texto_extraido}
              </pre>
            </div>
          ) : (
            <p className="text-slate-500">Sem texto extraído.</p>
          )}
        </div>
      )}
    </Layout>
  );
}