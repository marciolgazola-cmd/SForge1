"use client";

import { useState } from "react";
import { Topbar } from "@/components/layout/topbar";
import { Card } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Tabs } from "@/components/ui/tabs";
import { Button } from "@/components/ui/button";
import { useTheme } from "@/components/ui/theme-provider";

export default function SettingsPage() {
  const [activeTab, setActiveTab] = useState("Usuário");
  const [density, setDensity] = useState("Confortável");
  const { theme, setTheme } = useTheme();

  return (
    <>
      <Topbar title="Configurações" />
      <main className="flex-1 space-y-6 overflow-y-auto px-4 py-6 md:px-6">
        <Tabs tabs={["Usuário", "Interface"]} activeTab={activeTab} onChange={setActiveTab} />

        {activeTab === "Usuário" ? (
          <Card className="max-w-2xl space-y-4">
            <h2 className="text-lg font-semibold text-slate-100">Dados do usuário</h2>
            <Input id="name" label="Nome" defaultValue="Marcio Gazola" />
            <Input id="email" label="Email" type="email" defaultValue="marcio@empresa.com" />
            <Input id="role" label="Cargo" defaultValue="Software Engineer" />
            <div>
              <Button>Salvar alterações</Button>
            </div>
          </Card>
        ) : (
          <Card className="max-w-2xl space-y-5">
            <div>
              <h2 className="text-lg font-semibold text-slate-100">Preferências de interface</h2>
              <p className="text-sm text-slate-400">Ajuste aparência e densidade para seu fluxo.</p>
            </div>

            <div className="space-y-2">
              <p className="text-sm font-medium text-slate-200">Tema</p>
              <div className="flex gap-2">
                <Button
                  variant={theme === "dark" ? "primary" : "secondary"}
                  onClick={() => setTheme("dark")}
                >
                  Escuro
                </Button>
                <Button
                  variant={theme === "light" ? "primary" : "secondary"}
                  onClick={() => setTheme("light")}
                >
                  Claro
                </Button>
              </div>
            </div>

            <div className="space-y-2">
              <p className="text-sm font-medium text-slate-200">Densidade de layout</p>
              <div className="flex gap-2">
                {[
                  "Compacto",
                  "Confortável",
                  "Espaçado",
                ].map((item) => (
                  <Button
                    key={item}
                    variant={density === item ? "primary" : "ghost"}
                    onClick={() => setDensity(item)}
                  >
                    {item}
                  </Button>
                ))}
              </div>
            </div>
          </Card>
        )}
      </main>
    </>
  );
}
