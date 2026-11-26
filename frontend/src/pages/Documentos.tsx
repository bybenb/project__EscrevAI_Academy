import { ChangeEvent, useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../lib/api";
import { Layout } from "../components/Layout";

type Documento = {
  id: number;
  nome_ficheiro: string;
  tipo_mime: string;
  tamanho_bytes: number;
  estado: string;
  mensagem_erro: string | null;
  criado_em: string;
};

function formatarTamanho(bytes: number) {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

function corEstado(estado: string) {
  switch (estado) {
    case "pronto":
      return "bg-green-100 text-green-700";
    case "falhado":
      return "bg-red-100 text-red-700";
    case "a_processar":
      return "bg-yellow-100 text-yellow-700";
    default:
      return "bg-slate-100 text-slate-700";
  }
}

export default function Documentos() {
  const [documentos, setDocumentos] = useState<Documento[]>([]);
  const [aCarregar, setACarregar] = useState(false);
  const [erro, setErro] = useState<string | null>(null);

  async function carregarLista() {
    const resposta = await api.get<{ items: Documento[]; total: number }>("/documentos");
    setDocumentos(resposta.data.items);
  }

  useEffect(() => {
    carregarLista().catch(() => setErro("Falha ao carregar documentos."));
  }, []);

  async function aoEscolherFicheiro(evento: ChangeEvent<HTMLInputElement>) {
    const ficheiro = evento.target.files?.[0];
    if (!ficheiro) return;
    setErro(null);
    setACarregar(true);
    const dados = new FormData();
    dados.append("ficheiro", ficheiro);
    try {
      await api.post("/documentos", dados, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      await carregarLista();
    } catch (e: any) {
      setErro(e.response?.data?.detail ?? "Falha no upload.");
    } finally {
      setACarregar(false);
      evento.target.value = "";
    }
  }

  async function eliminar(id: number) {
    if (!confirm("Eliminar este documento?")) return;
    await api.delete(`/documentos/${id}`);
    await carregarLista();
  }

  return (
    <Layout>
      <div className="flex items-center justify-between mb-4">
        <h1 className="text-2xl font-bold">Documentos</h1>
        <label className="bg-slate-800 text-white px-4 py-2 rounded-lg cursor-pointer hover:bg-slate-900 disabled:opacity-50">
          {aCarregar ? "A carregar..." : "Carregar PDF/DOCX"}
          <input
            type="file"
            accept=".pdf,.docx"
            className="hidden"
            onChange={aoEscolherFicheiro}
            disabled={aCarregar}
          />
        </label>
      </div>

      {erro && <p className="text-red-600 mb-4">{erro}</p>}

      {documentos.length === 0 && !aCarregar && (
        <p className="text-slate-500">Ainda não tens documentos. Carrega um PDF ou DOCX para começar.</p>
      )}

      <ul className="space-y-2">
        {documentos.map((d) => (
          <li
            key={d.id}
            className="bg-white border border-slate-200 rounded-lg p-4 flex items-center justify-between"
          >
            <div>
              <Link
                to={`/documentos/${d.id}`}
                className="font-medium text-slate-800 hover:underline"
              >
                {d.nome_ficheiro}
              </Link>
              <p className="text-xs text-slate-500 mt-1">
                {formatarTamanho(d.tamanho_bytes)} ·{" "}
                {new Date(d.criado_em).toLocaleString("pt-PT")}
              </p>
              {d.mensagem_erro && (
                <p className="text-xs text-red-600 mt-1">{d.mensagem_erro}</p>
              )}
            </div>
            <div className="flex items-center gap-3">
              <span className={`text-xs px-2 py-1 rounded ${corEstado(d.estado)}`}>
                {d.estado}
              </span>
              <button
                onClick={() => eliminar(d.id)}
                className="text-red-600 text-sm hover:underline"
              >
                Eliminar
              </button>
            </div>
          </li>
        ))}
      </ul>
    </Layout>
  );
}