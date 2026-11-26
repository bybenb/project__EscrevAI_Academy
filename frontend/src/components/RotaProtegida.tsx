import { Navigate } from "react-router-dom";
import { ReactNode } from "react";
import { usarAutenticacao } from "../lib/autenticacao";

export function RotaProtegida({ children }: { children: ReactNode }) {
  const { utilizador, carregando } = usarAutenticacao();

  if (carregando) {
    return <div className="p-8 text-center text-slate-500">A carregar...</div>;
  }
  if (!utilizador) {
    return <Navigate to="/login" replace />;
  }
  return <>{children}</>;
}