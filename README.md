# Next Turn

Plataforma web inteligente para descoberta, comparação e recomendação de jogos de tabuleiro (board games) e cartas (card games).

## 1. Qual o problema que vocês querem resolver?

Pessoas interessadas em jogos de tabuleiro e de cartas enfrentam dificuldade para encontrar novos títulos de forma centralizada que combinem com seus gêneros preferidos, o perfil do seu grupo de amigos e o interesse do momento. Além disso, as aplicações existentes no mercado costumam ser visualmente poluídas, complexas e pouco acolhedoras para jogadores casuais ou iniciantes que buscam uma recomendação rápida e certeira.

## 2. Qual a solução de vocês?

Desenvolver o Next Turn, uma aplicação web intuitiva e centralizada voltada para o público interessado em jogos físicos. A plataforma auxilia na descoberta de títulos que atendam exatamente às necessidades do usuário naquele momento, combinando um catálogo organizado e limpo com um assistente de Inteligência Artificial para recomendação e comparação de jogos.

## 3. Que outras soluções existem e por que a de vocês é melhor ou diferente?

Atualmente, quem busca recomendações de jogos recorre principalmente a dois caminhos:

Redes Sociais (Instagram, TikTok e YouTube): São ótimas para descobrir tendências de forma rápida e visual, mas a informação é descentralizada. O usuário não consegue filtrar jogos por critérios práticos (como tempo de partida ou número de jogadores) nem comparar títulos estruturalmente. O Next Turn resolve isso oferecendo uma plataforma centralizada de busca e decisão.

Websites e Fóruns Especializados (como Ludopedia): Possuem bancos de dados muito completos, mas apresentam interfaces densas, excesso de informações na tela e uma curva de uso intimidadora para novos jogadores. O diferencial do Next Turn é entregar uma experiência simples, moderna e sem poluição visual, aliada à Inteligência Artificial integrada para recomendar e comparar títulos de forma conversacional e personalizada.

## 4. Qual o escopo da solução de vocês?

O escopo do nosso MVP consiste em uma aplicação web contendo um catálogo estruturado de jogos de tabuleiro e cartas, com descrições, ficha técnica, resumo de regras/como jogar e avaliações da comunidade, sistema de autenticação de usuários com lista de favoritos e um chat integrado com IA para auxiliar na recomendação personalizada e na comparação direta entre títulos.

## 5. Quais as features?

As funcionalidades essenciais do MVP foram divididas em cinco módulos principais:

- Autenticação de Usuários: Cadastro (Sign up), entrada (Log in) e saída (Log out) com proteção de sessão via JWT.

- Catálogo e Filtros Inteligentes: Listagem de jogos com busca e filtros por gênero, duração média da partida, nível de dificuldade/complexidade e quantidade de jogadores.

- Página de Detalhes do Jogo: Visualização de descrição, ficha técnica e guia básico de como jogar.

- Sistema de Favoritos e Avaliações: Possibilidade de marcar jogos como favoritos (construindo o perfil de gosto do usuário) e publicar avaliações em texto sobre os títulos.

- Chat com IA para Recomendação e Comparação: Assistente virtual integrado para sugerir jogos com base no contexto do usuário e comparar mecânicas e estilos entre diferentes títulos.

## 6. Como vocês vão incorporar IA via API na solução?

A Inteligência Artificial será incorporada por meio de um assistente conversacional (chatbot) alimentado pela API do Google Gemini, consumida exclusivamente pelo nosso backend em FastAPI.

Onde entra no fluxo: Quando o usuário solicita uma sugestão ou comparação no chat do frontend, a requisição passa pelo backend, que coleta o contexto relevante (como os jogos favoritados pelo usuário, dados do catálogo no banco de dados e a pergunta feita) e envia um prompt estruturado para a API do Gemini, retornando a resposta formatada ao usuário.

## 7. O que pode ou vai ficar para o futuro?

Para manter o foco na qualidade da engenharia e garantir a entrega do MVP no prazo, as seguintes ideias ficam mapeadas para evoluções futuras pós-entrega:

- Match e Comparação entre Usuários: Funcionalidade social para comparar a lista de favoritos com a de outros usuários e encontrar pessoas com gostos semelhantes.

- Avaliações Multimídia: Suporte para upload de fotos e vídeos nas avaliações dos jogos.

- Mapa de Locais para Jogar: Mapeamento geolocalizado de ludotecas, cafés e espaços públicos que disponibilizam mesas e acervos para jogar.

- Mapeamento de Lojas e Preços: Integração para buscar onde comprar cada jogo e comparar preços entre diferentes lojas.

- Agenda de Eventos: Divulgação de encontros, campeonatos e eventos relacionados a jogos de tabuleiro e cartas.

## 8. Como vocês garantem que vão entregar esse projeto dentro de 2 meses?

Gestão Ágil e Comunicação: Utilização do Jira para quebra de tarefas em sprints semanais e comunicação rápida da equipe para reportar o que foi feito, o planejamento da semana seguinte, eventuais impeditivos e ajustes de escopo.

Padronização de Código e Versionamento: Uso da branch main protegida, desenvolvimento isolado em branches feature/* para cada etapa, adoção de Conventional Commits e revisão de código via Pull Requests antes de cada merge.