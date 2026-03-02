"use client";

import { Bell, Search, UserCircle2 } from "lucide-react";
import { Input } from "@/components/ui/input";

interface TopbarProps {
  title: string;
  onOpenSidebar?: () => void;
}

export function Topbar({ title }: TopbarProps) {
  return (
    <header className="sticky top-0 z-20 border-b border-slate-800 bg-bg-900/95 px-4 py-3 backdrop-blur md:px-6">
      <div className="flex items-center justify-between gap-3">
        <div className="space-y-1">
          <p className="text-xs uppercase tracking-wide text-slate-400">Workspace</p>
          <h1 className="text-lg font-semibold text-slate-100">{title}</h1>
        </div>
        <div className="hidden max-w-xs flex-1 md:block">
          <div className="relative">
            <Search className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />
            <Input aria-label="Buscar" placeholder="Buscar comandos, arquivos..." className="pl-9" />
          </div>
        </div>
        <div className="flex items-center gap-2">
          <button
            type="button"
            className="rounded-md p-2 text-slate-400 transition hover:bg-panel-800 hover:text-slate-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent-500"
            aria-label="Notificações"
          >
            <Bell className="h-5 w-5" />
          </button>
          <button
            type="button"
            className="rounded-md p-2 text-slate-300 transition hover:bg-panel-800 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent-500"
            aria-label="Perfil"
          >
            <UserCircle2 className="h-6 w-6" />
          </button>
        </div>
      </div>
    </header>
  );
}
