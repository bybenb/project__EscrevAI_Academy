import { ReactNode, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { usarAutenticacao } from "../lib/autenticacao";

export function Layout({ children }: { children: ReactNode }) {
  const { utilizador, sair } = usarAutenticacao();
  const navegar = useNavigate();
  const [menuAberto, setMenuAberto] = useState(false);

  function terminarSessao() {
    sair();
    navegar("/login");
  }

  const navLinks = [
    { to: "/painel",     label: "Painel" },
    { to: "/documentos", label: "Documentos" },
    { to: "/corretor",   label: "Corretor" },
    { to: "/analises",   label: "Análises" },
    { to: "/relatorios", label: "Relatórios" },
    { to: "/planos",     label: "Planos" },
  ];

  return (
    <div className="min-h-screen bg-surface">
      {/* ── Cabeçalho ── */}
      <header className="bg-sidebar shadow-md">
        <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
          {/* Logo */}
          <Link
            to="/painel"
            className="font-bold text-white text-lg tracking-tight"
          >
            Escrev<span className="text-accent">AI</span>
          </Link>

          {/* Nav desktop */}
          <nav className="hidden md:flex items-center gap-4 text-sm">
            {navLinks.map((l) => (
              <Link
                key={l.to}
                to={l.to}
                className="text-brand-200 hover:text-white transition-colors"
              >
                {l.label}
              </Link>
            ))}

            <span className="text-xs bg-sidebar-light text-brand-200 px-2 py-1 rounded">
              {utilizador?.creditos ?? 0} créditos
            </span>

            {utilizador && (
              <span className="text-brand-300 text-xs hidden lg:inline truncate max-w-[140px]">
                {utilizador.nome_completo}
              </span>
            )}

            <button
              onClick={terminarSessao}
              className="bg-accent hover:bg-accent-hover text-white text-xs px-3 py-1.5 rounded-lg transition-colors"
            >
              Sair
            </button>
          </nav>

          {/* Botão hamburguer (mobile) */}
          <button
            onClick={() => setMenuAberto(!menuAberto)}
            className="md:hidden text-white focus:outline-none"
            aria-label="Abrir menu"
          >
            {menuAberto ? (
              /* X */
              <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            ) : (
              /* Hamburguer */
              <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
              </svg>
            )}
          </button>
        </div>

        {/* Menu mobile dropdown */}
        {menuAberto && (
          <div className="md:hidden bg-sidebar-dark border-t border-brand-900 px-4 pb-4 space-y-2">
            {navLinks.map((l) => (
              <Link
                key={l.to}
                to={l.to}
                onClick={() => setMenuAberto(false)}
                className="block text-brand-200 hover:text-white py-2 border-b border-brand-900 text-sm transition-colors"
              >
                {l.label}
              </Link>
            ))}
            <div className="pt-2 flex items-center justify-between">
              <span className="text-xs bg-sidebar-light text-brand-200 px-2 py-1 rounded">
                {utilizador?.creditos ?? 0} créditos
              </span>
              <button
                onClick={() => { setMenuAberto(false); terminarSessao(); }}
                className="bg-accent hover:bg-accent-hover text-white text-xs px-3 py-1.5 rounded-lg transition-colors"
              >
                Sair
              </button>
            </div>
          </div>
        )}
      </header>

      {/* ── Conteúdo ── */}
      <main className="max-w-6xl mx-auto p-6">{children}</main>
    </div>
  );
}
