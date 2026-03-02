import { InputHTMLAttributes } from "react";
import { cn } from "@/lib/utils";

interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  helperText?: string;
}

export function Input({ label, helperText, className, id, ...props }: InputProps) {
  return (
    <div className="space-y-2">
      {label ? (
        <label htmlFor={id} className="block text-sm font-medium text-slate-200">
          {label}
        </label>
      ) : null}
      <input
        id={id}
        className={cn(
          "h-11 w-full rounded-lg border border-slate-700 bg-panel-900 px-3 text-sm text-slate-100 placeholder:text-slate-500 focus:outline-none focus:ring-2 focus:ring-accent-500",
          className,
        )}
        {...props}
      />
      {helperText ? <p className="text-xs text-slate-400">{helperText}</p> : null}
    </div>
  );
}
