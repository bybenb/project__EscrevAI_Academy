import { FormEvent, useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../lib/api";
import { Layout } from "../components/Layout";

type Correcao = {
  id: number;
  idioma: "pt" | "en";
  criado_em: string;
  trecho: string;
};

export default function Corretor() {
  const [texto, setTexto] = useState("");
  const [idioma, setIdioma] = useState<"pt" | "en">("pt");
  const [aCorrigir, setACorrigir] = useState(false);
  const [erro, setErro] = useState<string | null>(null);
  const [historico, setHistorico] = useState<Correcao[]>([]);

  async function carregarHistorico() {
    const r = await api.get<Correcao[]>("/correcoes");
    setHistorico(r.data);
  }

  useEffect(() => {
    carregarHistorico().catch(() => {});
  }, []);

  async function submeter(e: FormEvent) {
    e.preventDefault();
    if (!texto.trim()) return;
    setErro(null);
    setACorrigir(true);
    try {
      const resposta = await api.post("/correcoes", { texto, idioma });
      setTexto("");
      await carregarHistorico();
      window.location.href = `/correcoes/${resposta.data.id}`;
    } catch (e: any) {
      setErro(e.response?.data?.detail ?? "Falha ao corrigir.");
    } finally {
      setACorrigir(false);
    }
  }

  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-4">Corretor textual</h1>

      <form onSubmit={submeter} className="space-y-3">
        <div className="flex gap-2">
          <select
            value={idioma}
            onChange={(e) => setIdioma(e.target.value as "pt" | "en")}
            className="border rounded-lg px-3 py-2 text-sm"
          >
            <option value="pt">Português</option>
            <option value="en">Inglês</option>
          </select>
        </div>
        <textarea
          value={texto}
          onChange={(e) => setTexto(e.target.value)}
          rows={8}
          placeholder="Cola ou escreve aqui o texto a corrigir..."
          className="w-full border rounded-lg px-3 py-2 font-mono text-sm"
        />
        {erro && <p className="text-red-600 text-sm">{erro}</p>}
        <button
          type="submit"
          disabled={aCorrigir || !texto.trim()}
          className="bg-slate-800 text-white px-4 py-2 rounded-lg hover:bg-slate-900 disabled:opacity-50"
        >
          {aCorrigir ? "A corrigir..." : "Corrigir"}
        </button>
      </form>

      <h2 className="text-lg font-semibold mt-10 mb-3">Histórico</h2>
      {historico.length === 0 && <p className="text-slate-500 text-sm">Sem correções ainda.</p>}
      <ul className="space-y-2">
        {historico.map((c) => (
          <li key={c.id} className="bg-white border border-slate-200 rounded-lg p-3">
            <Link
              to={`/correcoes/${c.id}`}
              className="font-medium text-slate-800 hover:underline"
            >
              {new Date(c.criado_em).toLocaleString("pt-PT")} · {c.idioma.toUpperCase()}
            </Link>
            <p className="text-sm text-slate-500 mt-1 truncate">{c.trecho}</p>
          </li>
        ))}
      </ul>
    </Layout>
  );
}