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

  return (
    <div className="min-h-screen flex items-center justify-center p-6">
      <form onSubmit={submeter} className="bg-white shadow rounded-xl p-8 w-full max-w-md space-y-3">
        <h1 className="text-2xl font-bold">Criar conta</h1>
        {erro && <p className="text-red-600 text-sm">{erro}</p>}
        <input
          required placeholder="Nome da instituição"
          value={dados.nome_instituicao}
          onChange={(e) => alterar("nome_instituicao", e.target.value)}
          className="w-full border rounded-lg px-3 py-2"
        />
        <input
          required placeholder="Sigla (ex: UNITIC)"
          value={dados.sigla_instituicao}
          onChange={(e) => alterar("sigla_instituicao", e.target.value)}
          className="w-full border rounded-lg px-3 py-2"
        />
        <input
          required placeholder="Nome completo"
          value={dados.nome_completo}
          onChange={(e) => alterar("nome_completo", e.target.value)}
          className="w-full border rounded-lg px-3 py-2"
        />
        <input
          required type="email" placeholder="Email"
          value={dados.email}
          onChange={(e) => alterar("email", e.target.value)}
          className="w-full border rounded-lg px-3 py-2"
        />
        <input
          required type="password" placeholder="Palavra-passe (mín. 8)"
          value={dados.palavra_passe}
          onChange={(e) => alterar("palavra_passe", e.target.value)}
          className="w-full border rounded-lg px-3 py-2"
        />
        <button
          type="submit"
          disabled={aSubmeter}
          className="w-full bg-slate-800 text-white rounded-lg py-2 hover:bg-slate-900 disabled:opacity-50"
        >
          {aSubmeter ? "A criar..." : "Criar conta"}
        </button>
        <p className="text-sm text-slate-600 text-center">
          Já tens conta? <Link to="/login" className="text-blue-600 hover:underline">Entrar</Link>
        </p>
      </form>
    </div>
  );
}