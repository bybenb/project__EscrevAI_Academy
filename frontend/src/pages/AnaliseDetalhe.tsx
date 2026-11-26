import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { api } from "../lib/api";
import { Layout } from "../components/Layout";

type Resultado = {
  id: number;
  elemento: string;
  estado: string;
  confianca: number;
  localizacao: { offset: number; pagina: number | null } | null;
  notas: string | null;
};

type Analise = {
  id: number;
  documento_id: number;
  estado: string;
  mensagem_erro: string | null;
  iniciado_em: string;
  concluido_em: string | null;
  resultados: Resultado[];
};

const ROTULOS: Record<string, string> = {
  capa: "Capa",
  resumo: "Resumo / Abstract",
  introducao: "Introdução",
  problema: "Problema de Investigação",
  objetivos: "Objetivos",
  justificacao: "Justificação",
  metodologia: "Metodologia",
  desenvolvimento: "Desenvolvimento",
  conclusao: "Conclusão",
  referencias: "Referências",
};

function corEstado(estado: string) {
  switch (estado) {
    case "encontrado":
      return "bg-green-100 text-green-700 border-green-300";
    case "em_falta":
      return "bg-red-100 text-red-700 border-red-300";
    case "necessita_revisao":
      return "bg-yellow-100 text-yellow-700 border-yellow-300";
    default:
      return "bg-slate-100 text-slate-700 border-slate-300";
  }
}

function iconeEstado(estado: string) {
  switch (estado) {
    case "encontrado":
      return "✓";
    case "em_falta":
      return "✕";
    case "necessita_revisao":
      return "!";
    default:
      return "?";
  }
}

export default function AnaliseDetalhe() {
  const { id } = useParams<{ id: string }>();
  const navegar = useNavigate();
  const [analise, setAnalise] = useState<Analise | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [aGerar, setAGerar] = useState(false);

  useEffect(() => {
    api
      .get<Analise>(`/analises/${id}`)
      .then((r) => setAnalise(r.data))
      .catch(() => setErro("Análise não encontrada."));
  }, [id]);

  async function gerarRelatorio() {
    setAGerar(true);
    try {
      const r = await api.post<{ id: number }>("/relatorios", {
        analise_id: Number(id),
      });
      navegar(`/relatorios/${r.data.id}`);
    } catch (e: any) {
      alert(e.response?.data?.detail ?? "Falha ao gerar relatório.");
    } finally {
      setAGerar(false);
    }
  }

  if (erro) {
    return (
      <Layout>
        <p className="text-red-600">{erro}</p>
        <Link to="/documentos" className="text-sm text-slate-500">
          ← Voltar
        </Link>
      </Layout>
    );
  }

  if (!analise) {
    return (
      <Layout>
        <p className="text-slate-500">A carregar...</p>
      </Layout>
    );
  }

  const encontrados = analise.resultados.filter((r) => r.estado === "encontrado").length;
  const total = analise.resultados.length;

  return (
    <Layout>
      <Link
        to={`/documentos/${analise.documento_id}`}
        className="text-sm text-slate-500 hover:underline"
      >
        ← Voltar ao documento
      </Link>

      <div className="flex justify-between items-start mt-2 mb-6">
        <div>
          <h1 className="text-2xl font-bold">Análise estrutural #{analise.id}</h1>
          <p className="text-sm text-slate-500">
            {new Date(analise.iniciado_em).toLocaleString("pt-PT")} ·{" "}
            <strong>
              {encontrados}/{total}
            </strong>{" "}
            elementos encontrados
          </p>
        </div>
        <button
          onClick={gerarRelatorio}
          disabled={aGerar}
          className="bg-slate-800 text-white px-4 py-2 rounded-lg hover:bg-slate-900 disabled:opacity-50"
        >
          {aGerar ? "A gerar..." : "Gerar relatório"}
        </button>
      </div>

      {analise.mensagem_erro && (
        <div className="bg-red-50 border border-red-200 text-red-700 rounded-lg p-3 mb-4 text-sm">
          {analise.mensagem_erro}
        </div>
      )}

      <ul className="space-y-2">
        {analise.resultados.map((r) => (
          <li key={r.id} className={`border rounded-lg p-4 ${corEstado(r.estado)}`}>
            <div className="flex items-start justify-between gap-3">
              <div>
                <p className="font-semibold">
                  {iconeEstado(r.estado)} {ROTULOS[r.elemento] ?? r.elemento}
                </p>
                {r.notas && <p className="text-xs mt-1 opacity-80">{r.notas}</p>}
                {r.localizacao?.pagina && (
                  <p className="text-xs mt-1 opacity-70">
                    Página / parágrafo: {r.localizacao.pagina}
                  </p>
                )}
              </div>
              <span className="text-xs opacity-70">
                confiança {(r.confianca * 100).toFixed(0)}%
              </span>
            </div>
          </li>
        ))}
      </ul>
    </Layout>
  );
}