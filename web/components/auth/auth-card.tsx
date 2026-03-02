import Link from "next/link";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

interface AuthCardProps {
  title: string;
  subtitle: string;
  actionLabel: string;
  footerLabel: string;
  footerLinkLabel: string;
  footerLinkHref: string;
}

export function AuthCard({
  title,
  subtitle,
  actionLabel,
  footerLabel,
  footerLinkLabel,
  footerLinkHref,
}: AuthCardProps) {
  return (
    <Card className="w-full max-w-md space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-100">{title}</h1>
        <p className="mt-2 text-sm text-slate-400">{subtitle}</p>
      </div>

      <form className="space-y-4">
        <Input id="email" type="email" label="Email" placeholder="voce@empresa.com" />
        <Input id="password" type="password" label="Senha" placeholder="********" />
        <Button className="w-full">{actionLabel}</Button>
      </form>

      <p className="text-center text-sm text-slate-400">
        {footerLabel} {" "}
        <Link href={footerLinkHref} className="text-accent-400 hover:text-accent-300">
          {footerLinkLabel}
        </Link>
      </p>
    </Card>
  );
}
