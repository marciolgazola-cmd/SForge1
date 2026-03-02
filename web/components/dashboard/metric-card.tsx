import { ReactNode } from "react";
import { Card } from "@/components/ui/card";

interface MetricCardProps {
  title: string;
  value: string;
  trend: string;
  icon: ReactNode;
}

export function MetricCard({ title, value, trend, icon }: MetricCardProps) {
  return (
    <Card className="space-y-3">
      <div className="flex items-center justify-between">
        <p className="text-sm text-slate-400">{title}</p>
        <div className="rounded-md bg-accent-500/10 p-2 text-accent-400">{icon}</div>
      </div>
      <p className="text-2xl font-semibold text-slate-100">{value}</p>
      <p className="text-xs text-emerald-400">{trend}</p>
    </Card>
  );
}
