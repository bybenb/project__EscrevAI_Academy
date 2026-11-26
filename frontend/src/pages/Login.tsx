import { FormEvent, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { usarAutenticacao } from "../lib/autenticacao";

export default function Login() {
  const { entrar } = usarAutenticacao();
  const navegar = useNavigate();
  const [email, setEmail] = useState("");
  const [palavraPasse, setPalavraPasse] = useState("");
  const [erro, setErro] = useState<string | null>(null);
  const [aSubmeter, setASubmeter] = useState(false);

  async function submeter(e: FormEvent) {
    e.preventDefault();
    setErro(null);
    setASubmeter(true);
    try {
      await entrar(email, palavraPasse);
      navegar("/painel");
    } catch (e: any) {
      setErro(e.response?.data?.detail ?? "Erro ao entrar.");
    } finally {
      setASubmeter(false);
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-sidebar via-sidebar-light to-brand-800 flex items-center justify-center p-6">
      <div className="w-full max-w-md">
        {/* Logo */}
        <div className="text-center mb-8">
          <Link to="/" className="text-2xl font-extrabold text-white tracking-tight">
            Escrev<span className="text-accent">AI</span>
          </Link>
          <p className="text-brand-300 text-sm mt-1">Academic</p>
        </div>

        <form
          onSubmit={submeter}
          className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-2xl p-8 shadow-2xl space-y-5"
        >
          <h1 className="text-xl font-bold text-white">Entrar na conta</h1>

          {erro && (
            <p className="text-accent-light bg-accent/20 border border-accent/30 rounded-lg px-3 py-2 text-sm">
              {erro}
            </p>
          )}

          <div>
            <label className="block text-sm font-medium text-brand-200 mb-1">Email</label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full bg-white/10 border border-white/20 text-white placeholder-brand-400 rounded-xl px-4 py-2.5 focus:outline-none focus:ring-2 focus:ring-accent"
              placeholder="o-teu@email.com"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-brand-200 mb-1">Palavra-passe</label>
            <input
              type="password"
              required
              value={palavraPasse}
              onChange={(e) => setPalavraPasse(e.target.value)}
              className="w-full bg-white/10 border border-white/20 text-white placeholder-brand-400 rounded-xl px-4 py-2.5 focus:outline-none focus:ring-2 focus:ring-accent"
              placeholder="••••••••"
            />
          </div>

          <button
            type="submit"
            disabled={aSubmeter}
            className="w-full bg-accent hover:bg-accent-hover text-white font-semibold rounded-xl py-2.5 transition-colors disabled:opacity-50"
          >
            {aSubmeter ? "A entrar..." : "Entrar"}
          </button>

          <p className="text-sm text-brand-300 text-center">
            Sem conta?{" "}
            <Link to="/registo" className="text-white hover:text-accent underline underline-offset-2 transition-colors">
              Registar
            </Link>
          </p>

          <p className="text-sm text-brand-400 text-center">
            <Link to="/" className="hover:text-white transition-colors">
              ← Voltar ao início
            </Link>
          </p>
        </form>
      </div>
    </div>
  );
}
