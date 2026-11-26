import { Link } from "react-router-dom";
import { Layout } from "../components/Layout";
import { usarAutenticacao } from "../lib/autenticacao";

export default function Painel() {
  const { utilizador } = usarAutenticacao();

  return (
    <Layout>
      <h1 className="text-2xl font-bold">Painel</h1>
      <p className="text-slate-500 mb-6">Bem-vindo(a), {utilizador?.nome_completo}</p>

      <div className="flex items-center justify-between mb-6">
        <div className="bg-white border border-slate-200 rounded-xl p-4 flex items-center gap-4">
          <div>
            <p className="text-xs text-slate-500">Créditos</p>
            <p className="text-2xl font-bold">{utilizador?.creditos ?? 0}</p>
          </div>
          <Link
            to="/planos"
            className="bg-green-600 text-white text-sm px-3 py-2 rounded-lg hover:bg-green-700"
          >
            Comprar créditos
          </Link>
        </div>
      </div>

      <div className="grid sm:grid-cols-2 gap-4">
        <Link to="/documentos" className="bg-white border border-slate-200 rounded-xl p-6 hover:border-slate-400 transition" >
          <h2 className="font-semibold text-slate-800">Carregar documento</h2>
          <p className="text-sm text-slate-500 mt-1">
            Envia PDF ou DOCX para extração de texto e análise.
          </p>
        </Link>
        <Link to="/corretor" className="bg-white border border-slate-200 rounded-xl p-6 hover:border-slate-400 transition" >
          <h2 className="font-semibold text-slate-800">Corrigir texto</h2>
          <p className="text-sm text-slate-500 mt-1">
            Cola ou escreve texto para correção gramatical em PT/EN.
          </p>
        </Link>
        <Link to="/analises" className="bg-white border border-slate-200 rounded-xl p-6 hover:border-slate-400 transition" >
          <h2 className="font-semibold text-slate-800">Ver análises</h2>
          <p className="text-sm text-slate-500 mt-1">
            Histórico de análises estruturais de TCC.
          </p>
        </Link>
      </div>
    </Layout>
  );
}


