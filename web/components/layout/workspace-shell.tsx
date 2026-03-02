import { ReactNode } from "react";
import { Sidebar } from "@/components/layout/sidebar";

export function WorkspaceShell({ children }: { children: ReactNode }) {
  return (
    <div className="flex min-h-screen bg-bg-950">
      <Sidebar />
      <div className="flex min-h-screen flex-1 flex-col">{children}</div>
    </div>
  );
}
