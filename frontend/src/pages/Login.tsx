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
    <div className="min-h-screen flex items-center justify-center p-6">
      <form onSubmit={submeter} className="bg-white shadow rounded-xl p-8 w-full max-w-md space-y-4">
        <h1 className="text-2xl font-bold">Entrar — EscrevAI Academic</h1>
        {erro && <p className="text-red-600 text-sm">{erro}</p>}
        <div>
          <label className="block text-sm font-medium text-slate-700">Email</label>
          <input
            type="email"
            required
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            className="mt-1 w-full border rounded-lg px-3 py-2"
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-slate-700">Palavra-passe</label>
          <input
            type="password"
            required
            value={palavraPasse}
            onChange={(e) => setPalavraPasse(e.target.value)}
            className="mt-1 w-full border rounded-lg px-3 py-2"
          />
        </div>
        <button
          type="submit"
          disabled={aSubmeter}
          className="w-full bg-slate-800 text-white rounded-lg py-2 hover:bg-slate-900 disabled:opacity-50"
        >
          {aSubmeter ? "A entrar..." : "Entrar"}
        </button>
        <p className="text-sm text-slate-600 text-center">
          Sem conta? <Link to="/registo" className="text-blue-600 hover:underline">Registar</Link>
        </p>
      </form>
    </div>
  );
}