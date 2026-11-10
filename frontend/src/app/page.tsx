"use client";

import { useEffect, useState } from "react";

type ApiStatus = "checking" | "connected" | "unavailable";

export default function Home() {
  const [apiStatus, setApiStatus] = useState<ApiStatus>("checking");

  useEffect(() => {
    const controller = new AbortController();

    async function checkApiHealth() {
      try {
        const apiUrl = process.env.NEXT_PUBLIC_API_URL;

        if (!apiUrl) {
          throw new Error("Endereço da API não configurado.");
        }

        const response = await fetch(`${apiUrl}/health`, {
          signal: controller.signal,
        });

        if (!response.ok) {
          throw new Error(`Erro HTTP: ${response.status}`);
        }

        const data: unknown = await response.json();

        if (
          typeof data !== "object" ||
          data === null ||
          !("status" in data) ||
          data.status !== "ok"
        ) {
          throw new Error("Resposta inválida da API.");
        }

        setApiStatus("connected");
      } catch {
        if (!controller.signal.aborted) {
          setApiStatus("unavailable");
        }
      }
    }

    void checkApiHealth();

    return () => controller.abort();
  }, []);

  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-4 px-6 text-center">
      <h1 className="text-4xl font-bold">Next Turn</h1>

      <p className="max-w-xl text-lg text-zinc-600 dark:text-zinc-400">
        Plataforma para descoberta, exploração e recomendação de jogos de mesa.
      </p>

      <p className="text-sm text-zinc-500">
        Inicialmente, com foco em jogos de tabuleiro e cartas.
      </p>

      <p className="mt-6 text-sm" role="status">
        {apiStatus === "checking" && "🔄 Verificando conexão com a API..."}

        {apiStatus === "connected" && "✅ API conectada com sucesso!"}

        {apiStatus === "unavailable" &&
          "❌ Não foi possível conectar à API."}
      </p>
    </main>
  );
}