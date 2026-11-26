import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { api } from "../lib/api";
import { Layout } from "../components/Layout";

type Relatorio = {
  id: number;
  tipo: string;
  titulo: string;
  payload: any;
  criado_em: string;
  documento_id: number | null;
  correcao_id: number | null;
  analise_id: number | null;
};

export default function RelatorioDetalhe() {
  const { id } = useParams<{ id: string }>();
  const [relatorio, setRelatorio] = useState<Relatorio | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [aExportar, setAExportar] = useState(false);

  useEffect(() => {
    api
      .get<Relatorio>(`/relatorios/${id}`)
      .then((r) => setRelatorio(r.data))
      .catch(() => setErro("Relatório não encontrado."));
  }, [id]);

  async function exportar() {
    setAExportar(true);
    try {
      const resposta = await api.get(`/relatorios/${id}/exportar`, {
        responseType: "blob",
      });
      const url = URL.createObjectURL(new Blob([resposta.data]));
      const a = document.createElement("a");
      a.href = url;
      a.download = `escrevai_relatorio_${id}.docx`;
      a.click();
      URL.revokeObjectURL(url);
    } catch {
      alert("Falha ao exportar.");
    } finally {
      setAExportar(false);
    }
  }

  if (erro)
    return (
      <Layout>
        <p className="text-red-600">{erro}</p>
      </Layout>
    );

  if (!relatorio) return <Layout><p className="text-slate-500">A carregar...</p></Layout>;

  const p = relatorio.payload;

  return (
    <Layout>
      <Link to="/relatorios" className="text-sm text-slate-500 hover:underline">
        ← Voltar
      </Link>
      <div className="flex justify-between items-start mt-2 mb-6">
        <div>
          <h1 className="text-2xl font-bold">{relatorio.titulo}</h1>
          <p className="text-sm text-slate-500">
            {relatorio.tipo} · {new Date(relatorio.criado_em).toLocaleString("pt-PT")}
          </p>
        </div>
        <button
          onClick={exportar}
          disabled={aExportar}
          className="bg-slate-800 text-white px-4 py-2 rounded-lg hover:bg-slate-900 disabled:opacity-50"
        >
          {aExportar ? "A exportar..." : "Exportar DOCX"}
        </button>
      </div>

      {relatorio.tipo === "analise" && (
        <SecaoAnalise dados={p} />
      )}

      {relatorio.tipo === "correcao" && (
        <SecaoCorrecao dados={p} />
      )}

      {relatorio.tipo === "combinado" && (
        <>
          <SecaoCorrecao dados={p.correcao} />
          <div className="my-8 border-t border-slate-200" />
          <SecaoAnalise dados={p.analise} />
        </>
      )}
    </Layout>
  );
}

function SecaoCorrecao({ dados }: { dados: any }) {
  return (
    <div>
      <h2 className="text-lg font-semibold mb-2">Texto corrigido</h2>
      <pre className="bg-white border rounded-lg p-4 whitespace-pre-wrap text-sm">
        {dados.texto_corrigido}
      </pre>
      <h2 className="text-lg font-semibold mt-6 mb-2">
        Sugestões ({dados.total_sugestoes})
      </h2>
      <ul className="space-y-1 text-sm">
        {dados.sugestoes.map((s: any, i: number) => (
          <li key={i} className="bg-white border rounded p-2">
            <span className="text-xs bg-slate-100 px-1 rounded">{s.tipo}</span>{" "}
            <span className="text-red-600 line-through">{s.original}</span> →{" "}
            <span className="text-green-700">{s.corrigido}</span>
            <span className="text-xs text-slate-500 ml-2">({s.aceite === true ? "aceite" : s.aceite === false ? "rejeitada" : "pendente"})</span>
          </li>
        ))}
      </ul>
    </div>
  );
}

function SecaoAnalise({ dados }: { dados: any }) {
  return (
    <div>
      <h2 className="text-lg font-semibold mb-2">
        Análise estrutural ({dados.total_encontrados}/{dados.total_elementos})
      </h2>
      <ul className="space-y-1 text-sm">
        {dados.elementos.map((e: any, i: number) => (
          <li key={i} className="bg-white border rounded p-2 flex justify-between">
            <span>{e.elemento}</span>
            <span className="text-xs text-slate-500">
              {e.estado} · {Math.round(e.confianca * 100)}%
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}