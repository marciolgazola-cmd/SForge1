import { Card } from "@/components/ui/card";

const testimonials = [
  {
    quote: "Reduzimos o tempo de setup de projetos em 40% na primeira semana.",
    author: "Larissa Costa",
    role: "Engineering Manager",
  },
  {
    quote: "A interface lembra nosso editor, então o time adotou sem fricção.",
    author: "Pedro Nunes",
    role: "Tech Lead",
  },
  {
    quote: "Finalmente uma stack visual para IA + operações de desenvolvimento.",
    author: "Camila Freitas",
    role: "Product Engineer",
  },
];

export function Testimonials() {
  return (
    <section className="mx-auto w-full max-w-6xl px-4 py-20 md:px-6">
      <div className="mb-8 max-w-xl">
        <p className="text-sm text-accent-400">Depoimentos</p>
        <h2 className="mt-2 text-3xl font-semibold text-slate-100">Times técnicos já estão construindo com mais foco</h2>
      </div>
      <div className="grid gap-4 md:grid-cols-3">
        {testimonials.map((item) => (
          <Card key={item.author} className="space-y-3">
            <p className="text-sm italic text-slate-200">&ldquo;{item.quote}&rdquo;</p>
            <div>
              <p className="text-sm font-semibold text-slate-100">{item.author}</p>
              <p className="text-xs text-slate-400">{item.role}</p>
            </div>
          </Card>
        ))}
      </div>
    </section>
  );
}
