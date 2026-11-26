import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../lib/api";
import { Layout } from "../components/Layout";

type Analise = {
  id: number;
  documento_id: number;
  estado: string;
  iniciado_em: string;
  total_resultados: number;
  total_encontrados: number;
};

function corEstado(estado: string) {
  switch (estado) {
    case "concluido":
      return "bg-green-100 text-green-700";
    case "falhado":
      return "bg-red-100 text-red-700";
    case "a_processar":
      return "bg-yellow-100 text-yellow-700";
    default:
      return "bg-slate-100 text-slate-700";
  }
}

export default function Analises() {
  const [analises, setAnalises] = useState<Analise[]>([]);
  const [erro, setErro] = useState<string | null>(null);

  useEffect(() => {
    api
      .get<Analise[]>("/analises")
      .then((r) => setAnalises(r.data))
      .catch(() => setErro("Falha ao carregar análises."));
  }, []);

  return (
    <Layout>
      <div className="flex items-center justify-between mb-4">
        <h1 className="text-2xl font-bold">Análises</h1>
        <Link
          to="/documentos"
          className="bg-slate-800 text-white px-4 py-2 rounded-lg hover:bg-slate-900"
        >
          Nova análise
        </Link>
      </div>

      {erro && <p className="text-red-600 mb-4">{erro}</p>}

      {analises.length === 0 && !erro && (
        <p className="text-slate-500">
          Ainda não tens análises. Carrega um documento e clica em "Analisar estrutura de TCC".
        </p>
      )}

      <ul className="space-y-2">
        {analises.map((a) => (
          <li
            key={a.id}
            className="bg-white border border-slate-200 rounded-lg p-4 flex items-center justify-between"
          >
            <div>
              <Link
                to={`/analises/${a.id}`}
                className="font-medium text-slate-800 hover:underline"
              >
                Análise #{a.id} — Documento #{a.documento_id}
              </Link>
              <p className="text-xs text-slate-500 mt-1">
                {new Date(a.iniciado_em).toLocaleString("pt-PT")} · {a.total_encontrados}/
                {a.total_resultados} elementos encontrados
              </p>
            </div>
            <span className={`text-xs px-2 py-1 rounded ${corEstado(a.estado)}`}>
              {a.estado}
            </span>
          </li>
        ))}
      </ul>
    </Layout>
  );
}