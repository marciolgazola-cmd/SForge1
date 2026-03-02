import { Bot, LayoutTemplate, ShieldCheck } from "lucide-react";
import { Card } from "@/components/ui/card";

const features = [
  {
    title: "Command Palette First",
    description: "Dispare fluxos de trabalho e automações com poucos atalhos, sem sair da tela principal.",
    icon: LayoutTemplate,
  },
  {
    title: "Contexto por Projeto",
    description: "Mantenha estado, tarefas e histórico organizados para cada workspace de forma clara.",
    icon: Bot,
  },
  {
    title: "Controle e Segurança",
    description: "Permissões granulares, logs de atividade e governança para equipes técnicas.",
    icon: ShieldCheck,
  },
];

export function FeatureGrid() {
  return (
    <section className="mx-auto w-full max-w-6xl px-4 py-20 md:px-6">
      <div className="mb-10 max-w-xl">
        <p className="text-sm text-accent-400">Features</p>
        <h2 className="mt-2 text-3xl font-semibold text-slate-100">Tudo para um fluxo de engenharia mais rápido</h2>
      </div>
      <div className="grid gap-4 md:grid-cols-3">
        {features.map((feature) => {
          const Icon = feature.icon;
          return (
            <Card key={feature.title} className="space-y-4">
              <div className="w-fit rounded-lg bg-accent-500/15 p-3 text-accent-400">
                <Icon className="h-5 w-5" />
              </div>
              <h3 className="text-lg font-semibold text-slate-100">{feature.title}</h3>
              <p className="text-sm leading-relaxed text-slate-400">{feature.description}</p>
            </Card>
          );
        })}
      </div>
    </section>
  );
}
