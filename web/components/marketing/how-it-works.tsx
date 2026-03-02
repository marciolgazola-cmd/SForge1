import { Card } from "@/components/ui/card";

const steps = [
  {
    title: "Conecte suas ferramentas",
    description: "Integre repositórios, tarefas e modelos IA em poucos minutos.",
  },
  {
    title: "Desenhe seu fluxo",
    description: "Use templates e ações customizadas para padronizar entregas.",
  },
  {
    title: "Entregue com confiança",
    description: "Monitore métricas e atividade em um dashboard único para o time.",
  },
];

export function HowItWorks() {
  return (
    <section className="mx-auto w-full max-w-6xl px-4 py-20 md:px-6">
      <div className="mb-8 max-w-xl">
        <p className="text-sm text-accent-400">Como funciona</p>
        <h2 className="mt-2 text-3xl font-semibold text-slate-100">Três passos para organizar todo o ciclo de dev</h2>
      </div>
      <div className="grid gap-4 md:grid-cols-3">
        {steps.map((step, index) => (
          <Card key={step.title} className="space-y-3">
            <span className="inline-flex h-8 w-8 items-center justify-center rounded-full bg-accent-500/20 text-sm font-semibold text-accent-400">
              {index + 1}
            </span>
            <h3 className="text-lg font-semibold text-slate-100">{step.title}</h3>
            <p className="text-sm text-slate-400">{step.description}</p>
          </Card>
        ))}
      </div>
    </section>
  );
}
