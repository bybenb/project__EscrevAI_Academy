import { createContext, useContext, useEffect, useState, ReactNode } from "react";
import { api } from "./api";

type Utilizador = {
  id: number;
  instituicao_id: number;
  nome_completo: string;
  email: string;
  perfil: string;
  activo: boolean;
  criado_em: string;
  creditos: number;
};

type ContextoAutenticacao = {
  utilizador: Utilizador | null;
  carregando: boolean;
  entrar: (email: string, palavraPasse: string) => Promise<void>;
  registar: (dados: RegistoDados) => Promise<void>;
  sair: () => void;
};

type RegistoDados = {
  nome_instituicao: string;
  sigla_instituicao: string;
  nome_completo: string;
  email: string;
  palavra_passe: string;
};

const Contexto = createContext<ContextoAutenticacao | null>(null);

export function ProvedorAutenticacao({ children }: { children: ReactNode }) {
  const [utilizador, setUtilizador] = useState<Utilizador | null>(null);
  const [carregando, setCarregando] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      setCarregando(false);
      return;
    }
    api
      .get<Utilizador>("/autenticacao/eu")
      .then((r) => setUtilizador(r.data))
      .catch(() => localStorage.removeItem("token"))
      .finally(() => setCarregando(false));
  }, []);

  async function entrar(email: string, palavraPasse: string) {
    const resposta = await api.post<{ token_acesso: string }>("/autenticacao/login", {
      email,
      palavra_passe: palavraPasse,
    });
    localStorage.setItem("token", resposta.data.token_acesso);
    const perfil = await api.get<Utilizador>("/autenticacao/eu");
    setUtilizador(perfil.data);
  }

  async function registar(dados: RegistoDados) {
    const resposta = await api.post<{ token_acesso: string }>("/autenticacao/registo", dados);
    localStorage.setItem("token", resposta.data.token_acesso);
    const perfil = await api.get<Utilizador>("/autenticacao/eu");
    setUtilizador(perfil.data);
  }

  function sair() {
    localStorage.removeItem("token");
    setUtilizador(null);
  }

  return (
    <Contexto.Provider value={{ utilizador, carregando, entrar, registar, sair }}>
              {children}
    </Contexto.Provider>
  );
}

export function usarAutenticacao() {
  const contexto = useContext(Contexto);
  if (!contexto) {
    throw new Error("usarAutenticacao deve ser usado dentro de ProvedorAutenticacao");
  }
  return contexto;
}


