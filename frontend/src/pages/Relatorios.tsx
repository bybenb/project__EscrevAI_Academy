import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../lib/api";
import { Layout } from "../components/Layout";

type Relatorio = {
  id: number;
  tipo: string;
  titulo: string;
  criado_em: string;
  documento_id: number | null;
};

export default function Relatorios() {
  const [relatorios, setRelatorios] = useState<Relatorio[]>([]);
  const [erro, setErro] = useState<string | null>(null);

  useEffect(() => {
    api
      .get<Relatorio[]>("/relatorios")
      .then((r) => setRelatorios(r.data))
      .catch(() => setErro("Falha ao carregar relatórios."));
  }, []);

  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-4">Relatórios</h1>
      {erro && <p className="text-red-600">{erro}</p>}
      {relatorios.length === 0 && !erro && (
        <p className="text-slate-500">
          Sem relatórios. Gera um a partir de uma correção ou análise.
        </p>
      )}
      <ul className="space-y-2">
        {relatorios.map((r) => (
          <li key={r.id} className="bg-white border border-slate-200 rounded-lg p-4">
            <Link
              to={`/relatorios/${r.id}`}
              className="font-medium text-slate-800 hover:underline"
            >
              {r.titulo}
            </Link>
            <p className="text-xs text-slate-500 mt-1">
              {r.tipo} · {new Date(r.criado_em).toLocaleString("pt-PT")}
            </p>
          </li>
        ))}
      </ul>
    </Layout>
  );
}