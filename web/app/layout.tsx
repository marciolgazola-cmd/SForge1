import type { Metadata } from "next";
import "./globals.css";
import { ThemeProvider } from "@/components/ui/theme-provider";

export const metadata: Metadata = {
  title: "Synapse Forge",
  description: "Developer workspace inspired by VS Code, Cursor and Lovable",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="pt-BR" className="dark">
      <body className="font-[var(--font-manrope)]">
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  );
}
