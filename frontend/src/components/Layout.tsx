import { ReactNode } from "react";
import { Link, useNavigate } from "react-router-dom";
import { usarAutenticacao } from "../lib/autenticacao";

export function Layout({ children }: { children: ReactNode }) {
  const { utilizador, sair } = usarAutenticacao();
  const navegar = useNavigate();

  function terminarSessao() {
    sair();
    navegar("/login");
  }

  return (
    <div className="min-h-screen bg-slate-50">
      <header className="bg-white border-b border-slate-200">
        <div className="max-w-5xl mx-auto px-6 py-3 flex items-center justify-between">
          <Link to="/painel" className="font-bold text-slate-800">
            EscrevAI Academic
          </Link>
          <nav className="flex items-center gap-4 text-sm">
            <Link to="/painel" className="text-slate-600 hover:text-slate-900">
              Painel
            </Link>
            
            <Link to="/documentos" className="text-slate-600 hover:text-slate-900">
              Documentos
            </Link>

            <Link to="/corretor" className="text-slate-600 hover:text-slate-900">
              Corretor
            </Link>

            <Link to="/analises" className="text-slate-600 hover:text-slate-900">
              Análises
            </Link>
            <Link to="/relatorios" className="text-slate-600 hover:text-slate-900">
              Relatórios
            </Link>
            <Link to="/planos" className="text-slate-600 hover:text-slate-900">
              Planos
            </Link>
            <span className="text-xs bg-slate-100 text-slate-700 px-2 py-1 rounded">
              {utilizador?.creditos ?? 0} créditos
            </span>

            {utilizador && (
              <span className="text-slate-500 hidden sm:inline">{utilizador.nome_completo}</span>
            )}
            <button onClick={terminarSessao} className="text-red-600 hover:underline">
              Sair
            </button>
          </nav>
        </div>
      </header>
      <main className="max-w-5xl mx-auto p-6">{children}</main>
    </div>
  );
}