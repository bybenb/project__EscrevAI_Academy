import { Layout } from "../components/Layout";
import { usarAutenticacao } from "../lib/autenticacao";

const WHATSAPP = "929997293";
const PACOTES = [
  { nome: "Básico", creditos: 10, preco: "500 Kz", destaque: false },
  { nome: "Estudante", creditos: 25, preco: "1.000 Kz", destaque: true },
  { nome: "Intensivo", creditos: 60, preco: "2.000 Kz", destaque: false },
];

export default function Planos() {
  const { utilizador } = usarAutenticacao();

  function pedir(pacote: string, creditos: number, preco: string) {
    const texto = `Olá! Quero adquirir o pacote ${pacote} (${creditos} créditos — ${preco}) no EscrevAI Academic. O meu email é ${utilizador?.email}.`;
    window.open(`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(texto)}`, "_blank");
  }

  return (
    <Layout>
      <h1 className="text-2xl font-bold">Planos de créditos</h1>
      <p className="text-slate-500 mb-2">
        Cada análise estrutural consome 1 crédito. A correção de texto é ilimitada.
      </p>
      {utilizador && (
        <p className="text-sm text-slate-600 mb-6">
          Saldo atual: <strong>{utilizador.creditos}</strong> créditos
        </p>
      )}

      <div className="grid sm:grid-cols-3 gap-4">
        {PACOTES.map((p) => (
          <div
            key={p.nome}
            className={`rounded-xl p-6 border ${
              p.destaque ? "border-slate-800 shadow-lg" : "border-slate-200 bg-white"
            }`}
          >
            {p.destaque && (
              <span className="text-xs bg-slate-800 text-white px-2 py-0.5 rounded">
                Recomendado
              </span>
            )}
            <h2 className="text-lg font-semibold mt-2">{p.nome}</h2>
            <p className="text-3xl font-bold text-slate-800 mt-1">{p.creditos}</p>
            <p className="text-sm text-slate-500">créditos</p>
            <p className="text-xl font-semibold mt-3">{p.preco}</p>
            <button
              onClick={() => pedir(p.nome, p.creditos, p.preco)}
              className="mt-4 w-full bg-green-600 text-white py-2 rounded-lg hover:bg-green-700 flex items-center justify-center gap-2"
            >
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
                <path d="M20.52 3.48A11.85 11.85 0 0 0 12.06 0C5.5 0 .16 5.34.16 11.9c0 2.1.55 4.14 1.6 5.94L0 24l6.34-1.66a11.84 11.84 0 0 0 5.72 1.46h.01c6.56 0 11.9-5.34 11.9-11.9 0-3.18-1.24-6.17-3.45-8.42zM12.07 21.8h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.85 9.85 0 0 1-1.51-5.27c0-5.45 4.44-9.89 9.9-9.89 2.64 0 5.12 1.03 6.98 2.9a9.83 9.83 0 0 1 2.89 6.99c0 5.45-4.44 9.9-9.88 9.9zm5.42-7.4c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.48-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.07-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51-.17-.01-.37-.01-.57-.01-.2 0-.52.07-.79.37-.27.3-1.03 1.01-1.03 2.46 0 1.45 1.05 2.85 1.2 3.05.15.2 2.06 3.15 5 4.42.7.3 1.24.48 1.66.61.7.22 1.33.19 1.83.12.56-.08 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.42-.07-.13-.27-.2-.57-.35z" />
              </svg>
              Comprar via WhatsApp
            </button>
          </div>
        ))}
      </div>

      <div className="mt-8 bg-slate-100 rounded-xl p-4 text-sm text-slate-600">
        <p>
          <strong>Como funciona?</strong> Clica no pacote, envia-nos mensagem no WhatsApp,
          confirma o pagamento e nós adicionamos os créditos manualmente em menos de 24h.
        </p>
      </div>
    </Layout>
  );
}