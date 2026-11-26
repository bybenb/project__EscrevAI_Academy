import { Link } from "react-router-dom";

export default function LandingPage() {
  const funcionalidades = [
    {
      emoji: "📄",
      titulo: "Carregamento de Documentos",
      descricao: "Faz upload de PDFs e DOCX. O sistema extrai o texto automaticamente para análise.",
    },
    {
      emoji: "✍️",
      titulo: "Corretor Académico",
      descricao: "Cola o teu texto e recebe correções gramaticais e estilísticas em Português e Inglês.",
    },
    {
      emoji: "🔬",
      titulo: "Análise Estrutural de TCC",
      descricao: "Avalia a estrutura do teu trabalho científico e devolve um relatório detalhado.",
    },
    {
      emoji: "📊",
      titulo: "Relatórios e Histórico",
      descricao: "Consulta o histórico completo das tuas análises e acompanha a evolução.",
    },
  ];

  return (
    <div className="min-h-screen flex flex-col bg-surface">

      {/* ── Navbar ── */}
      <header className="bg-sidebar shadow-md">
        <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
          <span className="font-bold text-white text-lg tracking-tight">
            Escrev<span className="text-accent">AI</span>{" "}
            <span className="text-brand-300 font-normal text-sm">Academic</span>
          </span>
          <div className="flex items-center gap-3">
            <Link
              to="/login"
              className="text-brand-200 hover:text-white text-sm transition-colors"
            >
              Entrar
            </Link>
            <Link
              to="/registo"
              className="bg-accent hover:bg-accent-hover text-white text-sm px-4 py-2 rounded-lg transition-colors"
            >
              Começar grátis
            </Link>
          </div>
        </div>
      </header>

      {/* ── Hero ── */}
      <section className="bg-gradient-to-br from-sidebar via-sidebar-light to-brand-800 text-white py-24 px-6">
        <div className="max-w-4xl mx-auto text-center space-y-6">
          <span className="inline-block bg-accent text-white text-xs font-semibold px-3 py-1 rounded-full uppercase tracking-widest">
            Inteligência Artificial Académica
          </span>
          <h1 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold leading-tight">
            Escreve melhor,{" "}
            <span className="text-accent">mais rápido</span>
            <br />e com mais confiança.
          </h1>
          <p className="text-brand-200 text-lg sm:text-xl max-w-2xl mx-auto">
            O EscrevAI Academic é a plataforma de IA que corrige, analisa e melhora
            os teus textos e trabalhos académicos — em português e inglês.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center pt-4">
            <Link
              to="/registo"
              className="bg-accent hover:bg-accent-hover text-white font-semibold px-8 py-3 rounded-xl transition-colors text-base shadow-lg"
            >
              Criar conta grátis
            </Link>
            <Link
              to="/login"
              className="bg-white/10 hover:bg-white/20 text-white font-semibold px-8 py-3 rounded-xl transition-colors text-base border border-white/20"
            >
              Já tenho conta
            </Link>
          </div>
        </div>
      </section>

      {/* ── Funcionalidades ── */}
      <section className="py-20 px-6">
        <div className="max-w-6xl mx-auto">
          <h2 className="text-3xl font-bold text-center text-brand-900 mb-3">
            Tudo o que precisas num só lugar
          </h2>
          <p className="text-center text-slate-500 mb-12 max-w-xl mx-auto">
            Desde a correção de texto à análise completa do teu TCC, o EscrevAI Academic
            cobre todas as fases da escrita académica.
          </p>
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {funcionalidades.map((f) => (
              <div
                key={f.titulo}
                className="bg-surface-card border border-brand-100 rounded-2xl p-6 hover:shadow-md hover:border-accent transition-all group"
              >
                <div className="text-3xl mb-3">{f.emoji}</div>
                <h3 className="font-semibold text-sidebar text-sm mb-2 group-hover:text-accent transition-colors">
                  {f.titulo}
                </h3>
                <p className="text-slate-500 text-sm">{f.descricao}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── CTA final ── */}
      <section className="bg-sidebar py-16 px-6 text-center">
        <div className="max-w-2xl mx-auto space-y-5">
          <h2 className="text-3xl font-bold text-white">
            Pronto para começar?
          </h2>
          <p className="text-brand-200">
            Regista-te gratuitamente e experimenta todas as funcionalidades hoje mesmo.
          </p>
          <Link
            to="/registo"
            className="inline-block bg-accent hover:bg-accent-hover text-white font-semibold px-10 py-3 rounded-xl transition-colors shadow-lg"
          >
            Criar conta grátis
          </Link>
        </div>
      </section>

      {/* ── Footer ── */}
      <footer className="bg-sidebar-dark py-6 px-6 text-center text-brand-400 text-xs">
        <p>
          © {new Date().getFullYear()} EscrevAI Academic · Feito com 💜 por{" "}
          <Link to="/24062005" className="hover:text-white underline underline-offset-2 transition-colors">
            Benjamim
          </Link>
        </p>
      </footer>
    </div>
  );
}
