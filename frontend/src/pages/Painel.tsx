import { Link } from "react-router-dom";
import { Layout } from "../components/Layout";
import { usarAutenticacao } from "../lib/autenticacao";

export default function Painel() {
  const { utilizador } = usarAutenticacao();

  const cards = [
    {
      to: "/documentos",
      titulo: "Carregar documento",
      descricao: "Envia PDF ou DOCX para extração de texto e análise.",
      emoji: "📄",
    },
    {
      to: "/corretor",
      titulo: "Corrigir texto",
      descricao: "Cola ou escreve texto para correção gramatical em PT/EN.",
      emoji: "✍️",
    },
    {
      to: "/analises",
      titulo: "Ver análises",
      descricao: "Histórico de análises estruturais de TCC.",
      emoji: "🔬",
    },
    {
      to: "/relatorios",
      titulo: "Relatórios",
      descricao: "Consulta todos os teus relatórios gerados.",
      emoji: "📊",
    },
  ];

  return (
    <Layout>
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-brand-900">Painel</h1>
        <p className="text-slate-500 mt-1">
          Bem-vindo(a), <span className="text-sidebar font-medium">{utilizador?.nome_completo}</span>
        </p>
      </div>

      {/* Créditos */}
      <div className="bg-gradient-to-r from-sidebar to-sidebar-light rounded-2xl p-5 flex items-center justify-between mb-8 shadow-sm">
        <div>
          <p className="text-brand-200 text-xs uppercase tracking-widest font-medium mb-1">Créditos disponíveis</p>
          <p className="text-white text-3xl font-extrabold">{utilizador?.creditos ?? 0}</p>
        </div>
        <Link
          to="/planos"
          className="bg-accent hover:bg-accent-hover text-white text-sm font-semibold px-5 py-2.5 rounded-xl transition-colors shadow"
        >
          Comprar créditos
        </Link>
      </div>

      {/* Cards de acção */}
      <div className="grid sm:grid-cols-2 gap-4">
        {cards.map((c) => (
          <Link
            key={c.to}
            to={c.to}
            className="bg-white border border-brand-100 rounded-2xl p-6 hover:border-accent hover:shadow-md transition-all group"
          >
            <div className="text-2xl mb-3">{c.emoji}</div>
            <h2 className="font-semibold text-sidebar group-hover:text-accent transition-colors">
              {c.titulo}
            </h2>
            <p className="text-sm text-slate-500 mt-1">{c.descricao}</p>
          </Link>
        ))}
      </div>
    </Layout>
  );
}
