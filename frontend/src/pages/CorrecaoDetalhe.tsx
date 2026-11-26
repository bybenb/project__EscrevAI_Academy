import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { api } from "../lib/api";
import { Layout } from "../components/Layout";

type Sugestao = {
  id: number;
  original: string;
  corrigido: string;
  tipo: string;
  explicacao: string;
  aceite: boolean | null;
};

type Correcao = {
  id: number;
  idioma: "pt" | "en";
  texto_original: string;
  texto_corrigido: string;
  modelo_utilizado: string;
  criado_em: string;
  sugestoes: Sugestao[];
};

function corTipo(tipo: string) {
  const mapa: Record<string, string> = {
    ortografia: "bg-red-100 text-red-700",
    gramatica: "bg-orange-100 text-orange-700",
    pontuacao: "bg-yellow-100 text-yellow-700",
    concordancia: "bg-purple-100 text-purple-700",
    clareza: "bg-blue-100 text-blue-700",
  };
  return mapa[tipo] ?? "bg-slate-100 text-slate-700";
}

export default function CorrecaoDetalhe() {
  const { id } = useParams<{ id: string }>();
  const navegar = useNavigate();
  const [correcao, setCorrecao] = useState<Correcao | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [aGerar, setAGerar] = useState(false);

  async function recarregar() {
    try {
      const r = await api.get<Correcao>(`/correcoes/${id}`);
      setCorrecao(r.data);
    } catch {
      setErro("Correção não encontrada.");
    }
  }

  useEffect(() => {
    recarregar();
  }, [id]);

  async function marcar(sugestaoId: number, aceite: boolean) {
    try {
      await api.patch(`/correcoes/${id}/sugestoes/${sugestaoId}`, { aceite });
      await recarregar();
    } catch {
      setErro("Falha ao marcar sugestão.");
    }
  }

  async function gerarRelatorio() {
    setAGerar(true);
    try {
      const r = await api.post<{ id: number }>("/relatorios", {
        correcao_id: Number(id),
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
        <Link to="/corretor" className="text-slate-500 text-sm">← Voltar</Link>
      </Layout>
    );
  }

  if (!correcao) {
    return (
      <Layout>
        <p className="text-slate-500">A carregar...</p>
      </Layout>
    );
  }

  const totalAceites = correcao.sugestoes.filter((s) => s.aceite === true).length;

  return (
    <Layout>
      <Link to="/corretor" className="text-sm text-slate-500 hover:underline">← Voltar</Link>
      
      <div className="flex justify-between items-start mt-2 mb-4">
        <div>
          <h1 className="text-2xl font-bold">
            Correção #{correcao.id} · {correcao.idioma.toUpperCase()}
          </h1>
          <p className="text-sm text-slate-500">
            {new Date(correcao.criado_em).toLocaleString("pt-PT")} · {correcao.modelo_utilizado} ·{" "}
            {correcao.sugestoes.length} sugestões ({totalAceites} aceites)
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

      <div className="grid md:grid-cols-2 gap-4">
        <div className="bg-white border border-slate-200 rounded-lg p-4">
          <h2 className="font-semibold text-slate-700 mb-2">Original</h2>
          <pre className="whitespace-pre-wrap text-sm">{correcao.texto_original}</pre>
        </div>
        <div className="bg-white border border-green-200 rounded-lg p-4">
          <h2 className="font-semibold text-green-700 mb-2 flex justify-between items-center">
            <span>Texto corrigido</span>
            <button
              onClick={() => {
                navigator.clipboard.writeText(correcao.texto_corrigido);
              }}
              className="text-xs text-slate-500 hover:underline"
            >
              Copiar
            </button>
          </h2>
          <pre className="whitespace-pre-wrap text-sm">{correcao.texto_corrigido}</pre>
        </div>
      </div>

      <h2 className="text-lg font-semibold mt-8 mb-3">Sugestões</h2>
      {correcao.sugestoes.length === 0 && (
        <p className="text-slate-500 text-sm">Sem sugestões (texto já correto ou erro na IA).</p>
      )}
      <ul className="space-y-2">
        {correcao.sugestoes.map((s) => (
          <li
            key={s.id}
            className={`bg-white border rounded-lg p-3 ${
              s.aceite === true
                ? "border-green-300"
                : s.aceite === false
                ? "border-red-300 opacity-60"
                : "border-slate-200"
            }`}
          >
            <div className="flex justify-between items-start gap-2">
              <div className="flex-1">
                <span className={`text-xs px-2 py-0.5 rounded ${corTipo(s.tipo)}`}>{s.tipo}</span>
                <p className="text-sm mt-2">
                  <span className="line-through text-red-600">{s.original}</span>{" "}
                  → <span className="text-green-700 font-medium">{s.corrigido}</span>
                </p>
                <p className="text-xs text-slate-500 mt-1">{s.explicacao}</p>
              </div>
              <div className="flex flex-col gap-1">
                <button
                  onClick={() => marcar(s.id, true)}
                  className={`text-xs px-2 py-1 rounded ${
                    s.aceite === true
                      ? "bg-green-600 text-white"
                      : "bg-green-100 text-green-700 hover:bg-green-200"
                  }`}
                >
                  Aceitar
                </button>
                <button
                  onClick={() => marcar(s.id, false)}
                  className={`text-xs px-2 py-1 rounded ${
                    s.aceite === false
                      ? "bg-red-600 text-white"
                      : "bg-red-100 text-red-700 hover:bg-red-200"
                  }`}
                >
                  Rejeitar
                </button>
              </div>
            </div>
          </li>
        ))}
      </ul>
    </Layout>
  );
}