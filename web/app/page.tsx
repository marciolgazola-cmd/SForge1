import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { Button } from "@/components/ui/button";
import { FeatureGrid } from "@/components/marketing/feature-grid";
import { HowItWorks } from "@/components/marketing/how-it-works";
import { Testimonials } from "@/components/marketing/testimonials";

export default function LandingPage() {
  return (
    <main>
      <section className="relative overflow-hidden border-b border-slate-800 bg-hero-grid">
        <div className="mx-auto flex min-h-[76vh] w-full max-w-6xl flex-col items-start justify-center px-4 py-20 md:px-6">
          <span className="rounded-full border border-accent-400/30 bg-accent-500/10 px-3 py-1 text-xs text-accent-300">
            Dev workspace for modern teams
          </span>
          <h1 className="mt-6 max-w-3xl font-[var(--font-space)] text-4xl font-semibold leading-tight text-slate-50 md:text-6xl">
            Desenvolva, organize e entregue em um único ambiente de engenharia
          </h1>
          <p className="mt-5 max-w-2xl text-base text-slate-300 md:text-lg">
            Uma interface inspirada em VS Code e Cursor com experiência SaaS moderna para
            planejamento, execução e acompanhamento de projetos técnicos.
          </p>
          <div className="mt-9 flex flex-wrap gap-3">
            <Link href="/register">
              <Button size="lg" className="gap-2">
                Criar conta gratuita <ArrowRight className="h-4 w-4" />
              </Button>
            </Link>
            <Link href="/login">
              <Button variant="secondary" size="lg">
                Ver demo do workspace
              </Button>
            </Link>
          </div>
        </div>
      </section>

      <FeatureGrid />
      <HowItWorks />
      <Testimonials />

      <section className="mx-auto w-full max-w-6xl px-4 pb-24 md:px-6">
        <div className="rounded-2xl border border-slate-800 bg-gradient-to-r from-panel-900 to-bg-900 px-6 py-10 text-center md:px-10">
          <h3 className="text-2xl font-semibold text-slate-100 md:text-3xl">
            Pronto para transformar seu fluxo de desenvolvimento?
          </h3>
          <p className="mx-auto mt-3 max-w-2xl text-sm text-slate-400 md:text-base">
            Centralize contexto, automatize rotina e aumente previsibilidade das entregas.
          </p>
          <div className="mt-7 flex justify-center gap-3">
            <Link href="/register">
              <Button>Começar agora</Button>
            </Link>
            <Link href="/dashboard">
              <Button variant="ghost">Abrir dashboard</Button>
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
