import { HTMLAttributes } from "react";
import { cn } from "@/lib/utils";

export function Card({ className, ...props }: HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn(
        "rounded-xl2 border border-slate-800 bg-panel-900/85 p-5 shadow-soft backdrop-blur",
        className,
      )}
      {...props}
    />
  );
}
