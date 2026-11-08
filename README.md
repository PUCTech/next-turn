# Next Turn

Plataforma web inteligente para descoberta, exploração, comparação e recomendação de jogos de mesa (*tabletop games*).

## 1. Qual o problema que vocês querem resolver?

Pessoas interessadas em jogos de mesa enfrentam dificuldades para encontrar novos títulos de forma centralizada que combinem com suas preferências, o perfil do grupo de jogadores e a ocasião.

Além disso, algumas plataformas existentes possuem interfaces complexas ou apresentam muitas informações, dificultando a experiência de jogadores casuais e iniciantes que buscam recomendações rápidas e relevantes.

## 2. Qual a solução de vocês?

Desenvolver o Next Turn, uma aplicação web intuitiva e centralizada para descoberta de jogos de mesa, com foco inicial em jogos de tabuleiro e cartas.

A plataforma combinará um catálogo organizado, ferramentas de busca e filtragem e um assistente de inteligência artificial para oferecer recomendações e comparações contextualizadas de acordo com as necessidades dos usuários.

## 3. Que outras soluções existem e por que a de vocês é melhor ou diferente?

Atualmente, quem busca recomendações de jogos de mesa recorre principalmente a dois caminhos:

**Redes sociais (Instagram, TikTok e YouTube):** permitem descobrir tendências e conhecer novos jogos, mas apresentam informações descentralizadas e poucas opções de filtragem por características práticas, como duração da partida e quantidade de jogadores.

**Websites e fóruns especializados (como Ludopedia):** oferecem catálogos extensos e informações detalhadas, mas podem apresentar interfaces complexas para jogadores iniciantes.

O Next Turn pretende se diferenciar por proporcionar uma experiência simples, organizada e acessível, integrando ferramentas de descoberta de jogos com recomendações e comparações conversacionais geradas por inteligência artificial.

Essa proposta de diferenciação ainda deverá ser validada com potenciais usuários.

## 4. Qual o escopo da solução de vocês?

O MVP do Next Turn será uma aplicação web com um catálogo inicial de aproximadamente 10 a 15 jogos comerciais de tabuleiro e cartas, previamente selecionados e cadastrados no banco de dados.

A plataforma permitirá aos usuários:

- Explorar os jogos disponíveis no catálogo.
- Buscar jogos pelo nome.
- Filtrar jogos pela quantidade de jogadores e pelos limites mínimo e máximo de duração da partida.
- Consultar informações e instruções básicas dos jogos por meio de um modal.
- Criar uma conta e realizar autenticação.
- Utilizar um assistente de inteligência artificial para receber recomendações contextualizadas e comparar jogos disponíveis no catálogo.

O catálogo, os filtros e os detalhes dos jogos estarão disponíveis publicamente. A autenticação será necessária para utilizar o assistente de IA.

Funcionalidades como favoritos, avaliações, filtros avançados e interfaces específicas de comparação ficarão fora do escopo inicial, podendo ser consideradas em versões futuras.

## 5. Quais as features?

As funcionalidades essenciais do MVP estão organizadas em quatro módulos:

**Catálogo e filtros:** apresentação dos jogos cadastrados por meio de cards, busca por nome e filtros por quantidade de jogadores e duração mínima e/ou máxima da partida. Os critérios poderão ser utilizados individualmente ou combinados.

**Detalhes dos jogos:** exibição de informações adicionais em um modal, incluindo descrição, características principais e instruções básicas de como jogar.

**Autenticação:** cadastro, login e logout de usuários, utilizando JWT e gerenciamento de sessões. A autenticação será necessária para acessar o assistente de IA, enquanto as funcionalidades do catálogo permanecerão públicas.

**Assistente de IA:** chat integrado à API do Google Gemini, acessível para usuários autenticados, permitindo receber recomendações personalizadas e comparar jogos cadastrados. O assistente considerará as preferências informadas, os filtros selecionados no catálogo e o contexto da conversa ativa.

## 6. Como vocês vão incorporar IA via API na solução?

A inteligência artificial será incorporada por meio de um assistente conversacional integrado à API do Google Gemini.

Quando um usuário autenticado solicitar uma recomendação ou comparação, o frontend enviará a mensagem ao backend desenvolvido em FastAPI.

O assistente utilizará uma abordagem inicial de *Retrieval-Augmented Generation* (RAG), na qual o backend recuperará informações relevantes do catálogo armazenado no PostgreSQL para fundamentar as respostas do Gemini.

Essa abordagem não exigirá a implementação de busca vetorial no MVP.

A utilização de *Function Calling* será avaliada durante o desenvolvimento como uma possível estratégia para permitir que o Gemini solicite consultas ao catálogo. Nesse caso, o backend será responsável por validar os argumentos e executar as operações necessárias.

O assistente deverá considerar o contexto da conversa ativa, permitindo perguntas de acompanhamento e alterações nas preferências informadas. O histórico das conversas não precisará ser armazenado permanentemente.

As recomendações deverão se limitar aos jogos cadastrados no catálogo, respeitando os critérios aplicáveis e evitando apresentar informações desconhecidas como fatos confirmados.

A integração com o Gemini será realizada exclusivamente pelo backend, evitando a exposição da chave da API no frontend.

## 7. O que pode ou vai ficar para o futuro?

Para manter o foco na entrega do MVP, as seguintes funcionalidades estão previstas como possíveis evoluções:

- **Favoritos:** permitir que os usuários salvem e organizem jogos de seu interesse.
- **Avaliações:** permitir que os usuários publiquem opiniões e relatos de experiências sobre os jogos.
- **Filtros avançados:** incorporar critérios como gênero, mecânicas e nível de complexidade.
- **Histórico de conversas:** armazenar recomendações e interações anteriores com o assistente.
- **Comparação estruturada:** disponibilizar uma interface específica para comparar características de diferentes jogos, independentemente do assistente conversacional.
- **Recursos sociais:** comparar preferências entre usuários e encontrar pessoas com interesses semelhantes.
- **Conteúdos audiovisuais:** integrar vídeos demonstrativos e outros materiais relacionados aos jogos.
- **Mapa de locais para jogar:** identificar ludotecas, cafés e espaços públicos destinados aos jogos.
- **Comparação de preços:** integrar informações sobre lojas e preços dos jogos.
- **Agenda de eventos:** divulgar encontros, campeonatos e eventos relacionados a jogos de mesa.
- **Ampliação do catálogo:** incluir outras modalidades de jogos de mesa e expandir a quantidade de títulos disponíveis.

Essas possibilidades não representam compromissos de implementação e poderão ser reavaliadas conforme a evolução do projeto e o interesse dos usuários.

## 8. Como vocês garantem que vão entregar esse projeto dentro de 2 meses?

**Definição de escopo:** priorização de um MVP com funcionalidades essenciais, evitando a implementação de recursos adicionais que comprometam o prazo.

**Gestão ágil e comunicação:** utilização do Jira para organizar as tarefas, acompanhar o progresso e identificar possíveis impedimentos, com comunicação frequente entre os integrantes.

**Padronização de código e versionamento:** utilização do Git e GitHub, com desenvolvimento em branches específicas, adoção de Conventional Commits e revisão de código por meio de Pull Requests antes da integração à branch principal.

As branches seguirão, preferencialmente, as convenções:

- `feature/`: desenvolvimento de novas funcionalidades.
- `chore/`: configurações e tarefas de manutenção.
- `fix/`: correção de problemas.

**Testes e integração:** implementação progressiva de testes automatizados e validação das funcionalidades antes de sua integração à aplicação principal.

**Organização da arquitetura:** separação das responsabilidades entre frontend, backend e banco de dados, facilitando o desenvolvimento paralelo e a manutenção do sistema.

**Entrega incremental:** implementação e integração progressiva das funcionalidades, priorizando os componentes essenciais ao funcionamento da aplicação.

## 9. Estrutura do repositório

O Next Turn está organizado como um monorepositório, contendo frontend, backend e documentação no mesmo repositório.

```text
next-turn/
├── frontend/       # Aplicação Next.js
├── backend/        # API FastAPI
├── docs/           # Documentação do projeto
├── .gitignore
└── README.md
```

O frontend será desenvolvido com Next.js, responsável pela interface e interação com os usuários.

O backend utilizará FastAPI, concentrando a API, as regras de negócio, a autenticação e as integrações com o banco de dados e o Google Gemini.

O PostgreSQL, hospedado no Supabase, será utilizado para armazenar as informações dos jogos, dos usuários e das sessões de autenticação.

As estruturas internas de `frontend/` e `backend/` serão ampliadas conforme o desenvolvimento, seguindo a organização definida no documento de arquitetura.

## 10. Documentação

As decisões de planejamento, arquitetura e implementação do Next Turn estão registradas nos seguintes documentos:

- [Visão e Escopo](docs/visao-e-escopo.md)
- [Requisitos](docs/requisitos.md)
- [Arquitetura](docs/arquitetura.md)
- [Modelagem do Banco de Dados](docs/modelagem-banco-de-dados.md)
- [Fontes de Dados](docs/fontes-de-dados.md)

Esses documentos apresentam os requisitos funcionais e não funcionais, as decisões arquiteturais, a modelagem das entidades e os limites estabelecidos para o MVP.

Eles deverão ser consultados durante o desenvolvimento para garantir a consistência entre a implementação e o planejamento do projeto.