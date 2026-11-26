import { Navigate, Route, Routes } from "react-router-dom";
import { ProvedorAutenticacao } from "./lib/autenticacao";
import { RotaProtegida } from "./components/RotaProtegida";
import Login from "./pages/Login";
import Registo from "./pages/Registo";
import Painel from "./pages/Painel";
import Documentos from "./pages/Documentos";
import DocumentoDetalhe from "./pages/DocumentoDetalhe";
import Corretor from "./pages/Corretor";
import CorrecaoDetalhe from "./pages/CorrecaoDetalhe";
import Analises from "./pages/Analises";
import AnaliseDetalhe from "./pages/AnaliseDetalhe";
import Planos from "./pages/Planos";
import Relatorios from "./pages/Relatorios";
import RelatorioDetalhe from "./pages/RelatorioDetalhe";
import LandingPage from "./pages/LandingPage";
import Autor from "./pages/Autor";

export default function App() {
  return (
    <ProvedorAutenticacao>
      <Routes>
        {/* Pública */}
        <Route path="/"         element={<LandingPage />} />
        <Route path="/login"    element={<Login />} />
        <Route path="/registo"  element={<Registo />} />
        <Route path="/24062005" element={<Autor />} />

        {/* Protegidas */}
        <Route path="/painel"         element={<RotaProtegida><Painel /></RotaProtegida>} />
        <Route path="/documentos"     element={<RotaProtegida><Documentos /></RotaProtegida>} />
        <Route path="/documentos/:id" element={<RotaProtegida><DocumentoDetalhe /></RotaProtegida>} />
        <Route path="/corretor"       element={<RotaProtegida><Corretor /></RotaProtegida>} />
        <Route path="/correcoes/:id"  element={<RotaProtegida><CorrecaoDetalhe /></RotaProtegida>} />
        <Route path="/analises"       element={<RotaProtegida><Analises /></RotaProtegida>} />
        <Route path="/analises/:id"   element={<RotaProtegida><AnaliseDetalhe /></RotaProtegida>} />
        <Route path="/planos"         element={<RotaProtegida><Planos /></RotaProtegida>} />
        <Route path="/relatorios"     element={<RotaProtegida><Relatorios /></RotaProtegida>} />
        <Route path="/relatorios/:id" element={<RotaProtegida><RelatorioDetalhe /></RotaProtegida>} />

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </ProvedorAutenticacao>
  );
}
