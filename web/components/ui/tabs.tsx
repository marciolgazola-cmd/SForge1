"use client";

import { cn } from "@/lib/utils";

interface TabsProps {
  tabs: string[];
  activeTab: string;
  onChange: (value: string) => void;
}

export function Tabs({ tabs, activeTab, onChange }: TabsProps) {
  return (
    <div className="inline-flex rounded-lg border border-slate-700 bg-panel-900 p-1">
      {tabs.map((tab) => (
        <button
          key={tab}
          type="button"
          onClick={() => onChange(tab)}
          className={cn(
            "rounded-md px-3 py-1.5 text-sm transition-colors",
            activeTab === tab
              ? "bg-accent-500 text-white"
              : "text-slate-300 hover:bg-panel-800",
          )}
        >
          {tab}
        </button>
      ))}
    </div>
  );
}
