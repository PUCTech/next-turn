export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-4 px-6 text-center">
      <h1 className="text-4xl font-bold">
        Next Turn
      </h1>

      <p className="max-w-xl text-lg text-zinc-600 dark:text-zinc-400">
        Plataforma para descoberta, exploração e recomendação de jogos de mesa.
      </p>

      <p className="text-sm text-zinc-500">
        Inicialmente, com foco em jogos de tabuleiro e cartas.
      </p>
    </main>
  );
}