import { Activity, FolderGit2, Gauge, Timer } from "lucide-react";
import { MetricCard } from "@/components/dashboard/metric-card";
import { ProjectsTable } from "@/components/dashboard/projects-table";
import { RecentActivity } from "@/components/dashboard/recent-activity";
import { Topbar } from "@/components/layout/topbar";

export default function DashboardPage() {
  return (
    <>
      <Topbar title="Dashboard" />
      <main className="flex-1 space-y-6 overflow-y-auto px-4 py-6 md:px-6">
        <section className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
          <MetricCard title="Projetos ativos" value="12" trend="+16% este mês" icon={<FolderGit2 className="h-4 w-4" />} />
          <MetricCard title="Deploys semanais" value="48" trend="+8% vs semana passada" icon={<Gauge className="h-4 w-4" />} />
          <MetricCard title="Lead time médio" value="2.4d" trend="-12% de redução" icon={<Timer className="h-4 w-4" />} />
          <MetricCard title="Saúde do pipeline" value="98%" trend="Estável" icon={<Activity className="h-4 w-4" />} />
        </section>

        <section className="grid gap-6 xl:grid-cols-[2fr,1fr]">
          <div className="space-y-3">
            <h2 className="text-lg font-semibold text-slate-100">Projetos</h2>
            <ProjectsTable />
          </div>
          <RecentActivity />
        </section>
      </main>
    </>
  );
}
