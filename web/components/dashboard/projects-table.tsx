import { Card } from "@/components/ui/card";

const projects = [
  { name: "Engine Core", status: "Ativo", owner: "Marcio", updated: "2h atrás" },
  { name: "UX Runtime", status: "Review", owner: "Amanda", updated: "5h atrás" },
  { name: "API Gateway", status: "Planejado", owner: "Renato", updated: "1 dia atrás" },
  { name: "Copilot Tasks", status: "Ativo", owner: "Julia", updated: "2 dias atrás" },
];

export function ProjectsTable() {
  return (
    <Card className="overflow-x-auto p-0">
      <table className="min-w-full text-sm">
        <thead>
          <tr className="border-b border-slate-800 text-left text-slate-400">
            <th className="px-5 py-4 font-medium">Projeto</th>
            <th className="px-5 py-4 font-medium">Status</th>
            <th className="px-5 py-4 font-medium">Responsável</th>
            <th className="px-5 py-4 font-medium">Última atualização</th>
          </tr>
        </thead>
        <tbody>
          {projects.map((project) => (
            <tr key={project.name} className="border-b border-slate-800/80 text-slate-200">
              <td className="px-5 py-4">{project.name}</td>
              <td className="px-5 py-4">
                <span className="rounded-full bg-panel-800 px-2 py-1 text-xs">{project.status}</span>
              </td>
              <td className="px-5 py-4">{project.owner}</td>
              <td className="px-5 py-4 text-slate-400">{project.updated}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </Card>
  );
}
