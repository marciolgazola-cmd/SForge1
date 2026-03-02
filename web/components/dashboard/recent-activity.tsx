import { Card } from "@/components/ui/card";

const activities = [
  { event: "Deploy concluído em production", at: "10:42" },
  { event: "Nova issue criada: refine onboarding", at: "09:18" },
  { event: "Pull request #248 aprovado", at: "Ontem" },
  { event: "Configuração de tema atualizada", at: "Ontem" },
];

export function RecentActivity() {
  return (
    <Card>
      <h3 className="mb-4 text-base font-semibold text-slate-100">Atividade Recente</h3>
      <ul className="space-y-3">
        {activities.map((item) => (
          <li key={item.event} className="flex items-start justify-between gap-3 rounded-lg bg-panel-800/60 px-3 py-2">
            <p className="text-sm text-slate-200">{item.event}</p>
            <span className="text-xs text-slate-400">{item.at}</span>
          </li>
        ))}
      </ul>
    </Card>
  );
}
