import { FormEvent, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { usarAutenticacao } from "../lib/autenticacao";

export default function Registo() {
  const { registar } = usarAutenticacao();
  const navegar = useNavigate();
  const [dados, setDados] = useState({
    nome_instituicao: "",
    sigla_instituicao: "",
    nome_completo: "",
    email: "",
    palavra_passe: "",
  });
  const [erro, setErro] = useState<string | null>(null);
  const [aSubmeter, setASubmeter] = useState(false);

  async function submeter(e: FormEvent) {
    e.preventDefault();
    setErro(null);
    setASubmeter(true);
    try {
      await registar(dados);
      navegar("/painel");
    } catch (e: any) {
      setErro(e.response?.data?.detail ?? "Erro ao registar.");
    } finally {
      setASubmeter(false);
    }
  }

  function alterar(campo: keyof typeof dados, valor: string) {
    setDados((d) => ({ ...d, [campo]: valor }));
  }

  const inputClass =
    "w-full bg-white/10 border border-white/20 text-white placeholder-brand-400 rounded-xl px-4 py-2.5 focus:outline-none focus:ring-2 focus:ring-accent";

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
          className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-2xl p-8 shadow-2xl space-y-4"
        >
          <h1 className="text-xl font-bold text-white">Criar conta</h1>

          {erro && (
            <p className="text-accent-light bg-accent/20 border border-accent/30 rounded-lg px-3 py-2 text-sm">
              {erro}
            </p>
          )}

          <input
            required
            placeholder="Nome da instituição"
            value={dados.nome_instituicao}
            onChange={(e) => alterar("nome_instituicao", e.target.value)}
            className={inputClass}
          />
          <input
            required
            placeholder="Sigla (ex: UNITIC)"
            value={dados.sigla_instituicao}
            onChange={(e) => alterar("sigla_instituicao", e.target.value)}
            className={inputClass}
          />
          <input
            required
            placeholder="Nome completo"
            value={dados.nome_completo}
            onChange={(e) => alterar("nome_completo", e.target.value)}
            className={inputClass}
          />
          <input
            required
            type="email"
            placeholder="Email"
            value={dados.email}
            onChange={(e) => alterar("email", e.target.value)}
            className={inputClass}
          />
          <input
            required
            type="password"
            placeholder="Palavra-passe (mín. 8 caracteres)"
            value={dados.palavra_passe}
            onChange={(e) => alterar("palavra_passe", e.target.value)}
            className={inputClass}
          />

          <button
            type="submit"
            disabled={aSubmeter}
            className="w-full bg-accent hover:bg-accent-hover text-white font-semibold rounded-xl py-2.5 transition-colors disabled:opacity-50"
          >
            {aSubmeter ? "A criar conta..." : "Criar conta"}
          </button>

          <p className="text-sm text-brand-300 text-center">
            Já tens conta?{" "}
            <Link to="/login" className="text-white hover:text-accent underline underline-offset-2 transition-colors">
              Entrar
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
