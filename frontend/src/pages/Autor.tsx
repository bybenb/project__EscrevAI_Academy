import { Link } from "react-router-dom";

export default function Autor() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-sidebar via-sidebar-light to-brand-800 flex flex-col items-center justify-center p-6 text-white">

      {/* Card principal */}
      <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-3xl p-10 max-w-lg w-full text-center shadow-2xl space-y-6">

        {/* Avatar / emoji */}
        <div className="w-20 h-20 mx-auto rounded-full bg-accent flex items-center justify-center text-4xl shadow-lg">
          👨‍💻
        </div>

        <div>
          <h1 className="text-3xl font-extrabold tracking-tight">Benjamim</h1>
          <p className="text-brand-200 text-sm mt-1">
            Nascido a <span className="text-accent font-semibold">24 de Junho de 2005</span>
          </p>
        </div>

        {/* Sobre o projeto */}
        <div className="bg-white/10 rounded-2xl p-5 text-left space-y-2">
          <h2 className="font-semibold text-sm text-brand-200 uppercase tracking-widest mb-3">
            Sobre este site
          </h2>
          <p className="text-sm text-brand-100 leading-relaxed">
            O <strong className="text-white">EscrevAI Academic</strong> foi desenvolvido por mim,
            Benjamim, como um projeto académico e de portfólio.
          </p>
          <p className="text-sm text-brand-100 leading-relaxed">
            Foi construído com <span className="text-accent font-medium">React</span>,{" "}
            <span className="text-accent font-medium">FastAPI</span>,{" "}
            <span className="text-accent font-medium">PostgreSQL</span> e integração com
            modelos de linguagem para correcção e análise de textos académicos.
          </p>
        </div>

        {/* Stack */}
        <div className="flex flex-wrap gap-2 justify-center">
          {["React", "TypeScript", "TailwindCSS", "FastAPI", "Python", "PostgreSQL", "AI"].map((tech) => (
            <span
              key={tech}
              className="bg-accent/20 border border-accent/30 text-accent text-xs px-3 py-1 rounded-full font-medium"
            >
              {tech}
            </span>
          ))}
        </div>

        {/* Data de criação */}
        <div className="text-xs text-brand-300 pt-2">
          🗓️ Site criado em 2025 · Desenvolvido com 💜
        </div>

        {/* Voltar */}
        <Link
          to="/"
          className="inline-block bg-accent hover:bg-accent-hover text-white text-sm font-semibold px-6 py-2.5 rounded-xl transition-colors shadow-md"
        >
          ← Voltar ao início
        </Link>
      </div>

      {/* Easter egg subtil */}
      <p className="mt-6 text-brand-400 text-xs opacity-60">
        24 / 06 / 2005 — a data que prova que este site é meu 😄
      </p>
    </div>
  );
}
