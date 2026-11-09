# Next Turn - Frontend

Aplicação frontend do Next Turn, uma plataforma voltada à descoberta, exploração, comparação e recomendação de jogos de mesa, com foco inicial em jogos de tabuleiro e cartas.

## Tecnologias

- Next.js (App Router)
- React
- TypeScript
- Tailwind CSS

## Pré-requisitos

- Node.js 20.9 ou superior
- npm

## Instalação

A partir do diretório `frontend/`, instale as dependências:

```bash
npm install
```

## Ambiente de desenvolvimento

Para iniciar o servidor de desenvolvimento:

```bash
npm run dev
```

A aplicação estará disponível em:

http://localhost:3000

## Verificações

Para executar a análise estática do código:

```bash
npm run lint
```

Para gerar a versão de produção da aplicação:

```bash
npm run build
```

Para iniciar a aplicação utilizando a versão compilada:

```bash
npm run start
```

O comando `npm run start` requer a execução prévia de `npm run build`.

## Estrutura inicial

```text
frontend/
├── public/          # Arquivos estáticos
├── src/
│   └── app/
│       ├── globals.css
│       ├── layout.tsx
│       └── page.tsx
├── package.json
├── package-lock.json
├── next.config.ts
└── tsconfig.json
```

A estrutura será ampliada conforme o desenvolvimento das funcionalidades do MVP.

## Documentação

Para conhecer o projeto, seus requisitos e sua arquitetura, consulte o [README principal](../README.md) e a documentação disponível no diretório [`docs/`](../docs/).