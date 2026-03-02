import { Topbar } from "@/components/layout/topbar";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

export default function ProjectsPage() {
  return (
    <>
      <Topbar title="Projetos" />
      <main className="flex-1 overflow-y-auto px-4 py-6 md:px-6">
        <Card className="space-y-4">
          <h2 className="text-xl font-semibold text-slate-100">Gerenciamento de Projetos</h2>
          <p className="max-w-2xl text-sm text-slate-400">
            Esta área foi preparada para você conectar dados reais de projetos, milestones e automações.
            Use este template como base para integrações com API e estado global.
          </p>
          <Button>Novo projeto</Button>
        </Card>
      </main>
    </>
  );
}
