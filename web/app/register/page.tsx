import Link from "next/link";
import { AuthCard } from "@/components/auth/auth-card";

export default function RegisterPage() {
  return (
    <main className="flex min-h-screen items-center justify-center bg-bg-950 px-4">
      <div className="absolute inset-0 -z-10 bg-hero-grid opacity-70" />
      <div className="space-y-4">
        <AuthCard
          title="Criar conta"
          subtitle="Comece seu workspace em minutos"
          actionLabel="Registrar"
          footerLabel="Já possui acesso?"
          footerLinkLabel="Entrar"
          footerLinkHref="/login"
        />
        <p className="text-center text-xs text-slate-500">
          Voltar para a {" "}
          <Link href="/" className="text-slate-300 hover:text-slate-100">
            página inicial
          </Link>
        </p>
      </div>
    </main>
  );
}
