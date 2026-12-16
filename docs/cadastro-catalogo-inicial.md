# Next Turn - Cadastro do Catálogo Inicial de Jogos

## 1. Objetivo

Este documento descreve o catálogo inicial de jogos do Next Turn e o procedimento para cadastrá-lo, de forma reproduzível, nos bancos de desenvolvimento e produção.

O processo segue as diretrizes de `fontes-de-dados.md`, a modelagem da entidade `games` em `modelagem-banco-de-dados.md` (seção 2) e a regra RN-07 de `requisitos.md`.

## 2. Arquivos

| Arquivo | Função |
|---|---|
| `backend/data/games_seed.json` | Dados dos jogos e suas fontes. |
| `backend/scripts/seed_games.py` | Script de cadastro (validação e inserção/atualização). |
| `backend/tests/test_seed_games.py` | Testes do arquivo de dados e do script. |

## 3. Critérios de seleção

Foram selecionados 15 jogos comerciais (8 de tabuleiro e 7 de cartas), buscando variedade em:

- quantidade de jogadores (de 1 a 10);
- duração das partidas (de 15 a 120 minutos);
- estilo e dinâmica (cooperativo, blefe, estratégia, reflexos, negociação etc.);
- complexidade, incluindo jogos fáceis de aprender para iniciantes.

## 4. Jogos cadastrados

| Jogo (edição de referência) | Tipo | Jogadores | Duração (min) | Editora |
|---|---|---|---|---|
| Ticket to Ride (Edição Base - EUA) | tabuleiro | 2–5 | 30–60 | Days of Wonder |
| Azul (Edição Base) | tabuleiro | 2–4 | 30–45 | Next Move Games |
| Carcassonne (3ª Edição) | tabuleiro | 2–5 | 35 | Hans im Glück |
| Catan (5ª Edição) | tabuleiro | 3–4 | 60 | Catan Studio |
| Pandemic (Edição Revisada) | tabuleiro | 2–4 | 45 | Z-Man Games |
| Wingspan (Edição Base) | tabuleiro | 1–5 | 40–70 | Stonemaier Games |
| Root (Edição Base) | tabuleiro | 2–4 | 60–90 | Leder Games |
| Terraforming Mars (Edição Base) | tabuleiro | 1–5 | 120 | FryxGames |
| UNO (Edição Clássica) | cartas | 2–10 | desconhecida (`NULL`) | Mattel |
| Dobble (Edição Clássica) | cartas | 2–8 | 15 | Zygomatic |
| Sushi Go! (Edição Base) | cartas | 2–5 | 15 | Gamewright |
| Exploding Kittens (Edição Original) | cartas | 2–5 | 15 | Exploding Kittens |
| Coup (Edição Base) | cartas | 2–6 | 15 | Indie Boards & Cards |
| Jaipur (Edição 2019) | cartas | 2 | 30 | Space Cowboys |
| 7 Wonders (2ª Edição) | cartas | 3–7 | 30 | Repos Production |

Os dados correspondem à edição indicada entre parênteses e não incorporam informações de expansões (RN-07). Edições diferentes de um mesmo jogo devem ser cadastradas com nomes distintos.

## 5. Estrutura do arquivo de dados

O arquivo `games_seed.json` é uma lista de objetos. Cada objeto possui:

| Campo | Obrigatório | Observação |
|---|---|---|
| `name` | Sim | Nome único (sem diferenciar maiúsculas/minúsculas e espaços nas pontas). Inclui a edição. |
| `game_type` | Sim | `tabuleiro` ou `cartas`. |
| `description` | Sim | Texto próprio, em linguagem acessível. |
| `how_to_play` | Sim | Resumo próprio das regras básicas. |
| `min_players`, `max_players` | Não | Inteiros positivos ou `null`. |
| `min_duration_minutes`, `max_duration_minutes` | Não | Inteiros positivos ou `null`. |
| `publisher` | Não | Editora da edição consultada. |
| `image_url` | Não | Somente se houver autorização de uso. |
| `manual_url` | Não | Manual oficial, quando disponível. |
| `sources` | Sim (no arquivo) | Lista de fontes: `url`, `accessed_at`, `notes`. |
| `image_credit` | Não (no arquivo) | Autor, origem e licença da imagem, quando houver. |

Os campos `sources` e `image_credit` existem **apenas no arquivo**. Eles documentam a origem das informações, não são colunas do banco e são ignorados pelo script ao gravar.

Regras de preenchimento:

- Informação desconhecida é `null` (ou omitida), nunca `0` ou um valor presumido.
- Quando a fonte traz uma duração única, o mesmo valor vai em `min_duration_minutes` e `max_duration_minutes`.
- Descrições e explicações são escritas pela equipe, sem reproduzir textos promocionais ou manuais de terceiros.

## 6. Fontes consultadas

As fontes de cada jogo ficam no campo `sources` do `games_seed.json`, com a URL, a data de acesso e observações sobre a edição consultada. Priorizam-se os sites oficiais das editoras.

| Jogo | Fonte principal |
|---|---|
| Ticket to Ride | https://www.daysofwonder.com |
| Azul | https://www.nextmovegames.com |
| Carcassonne | https://www.hans-im-glueck.de |
| Catan | https://www.catan.com |
| Pandemic | https://www.zmangames.com |
| Wingspan | https://stonemaiergames.com |
| Root | https://ledergames.com |
| Terraforming Mars | https://www.fryxgames.se |
| UNO | https://shop.mattel.com |
| Dobble | https://www.zygomatic-games.com |
| Sushi Go! | https://gamewright.com |
| Exploding Kittens | https://www.explodingkittens.com |
| Coup | https://indieboardsandcards.com |
| Jaipur | https://www.spacecowboys.fr |
| 7 Wonders | https://www.rprod.com |

## 7. Imagens

Nenhuma imagem foi cadastrada nesta etapa (`image_url = null` para todos os jogos), pois não foi identificado material com autorização ou licença compatível. A ausência de imagem não impede o cadastro.

Para incluir uma imagem futuramente, verifique a página de origem, o autor, a licença e as condições de atribuição (conforme `fontes-de-dados.md`, seção 6). Registre essas informações em `image_credit` e preencha `image_url`.

## 8. Executando o cadastro

Pré-requisitos:

- `backend/.env` com `DATABASE_URL` apontando para o banco desejado;
- migrações aplicadas.

Com o Docker Compose:

```bash
docker compose up -d --build backend
docker compose exec backend alembic upgrade head
docker compose exec backend python -m scripts.seed_games
```

O script exibe um resumo, por exemplo: `Criados: 15 | Atualizados: 0`.

Para popular **produção**, execute o mesmo comando com o `DATABASE_URL` de produção configurado no ambiente. Confirme o banco de destino antes de rodar.

## 9. Idempotência

O script pode ser executado várias vezes sem criar duplicatas:

- cada jogo é localizado pelo nome normalizado (`lower(btrim(name))`), a mesma regra do índice único `uq_games_name_normalized`;
- se o jogo já existe, seus dados são **atualizados**; caso contrário, é **criado**;
- antes de gravar, todos os itens são validados. Se houver erro (campo obrigatório vazio, `game_type` inválido, mínimo maior que máximo ou nomes repetidos no arquivo), nada é gravado.

Uma segunda execução imediata resulta em `Criados: 0 | Atualizados: 15`.

> O script não remove jogos. Para retirar um jogo do catálogo, é necessário removê-lo do banco manualmente.

## 10. Adicionando ou alterando jogos

1. Pesquise a edição em fontes confiáveis e anote as fontes.
2. Edite `backend/data/games_seed.json`, seguindo a estrutura da seção 5.
3. Rode os testes: `docker compose exec backend python -m pytest tests/test_seed_games.py`.
4. Execute o script (seção 8).

Para alterar um jogo existente, mantenha o `name` e modifique os demais campos. Mudar o `name` cria um novo registro.

## 11. Verificação

Após o cadastro, confira os jogos pelos endpoints do catálogo (documentação interativa em `http://localhost:8000/docs`):

- listagem do catálogo, esperando 15 jogos;
- detalhe de um jogo, como o UNO, que deve apresentar duração `null`.

## 12. Testes

`backend/tests/test_seed_games.py` cobre:

- número de jogos, obrigatórios, fontes e nomes únicos no arquivo de dados;
- rejeição de dados inválidos;
- idempotência e atualização de registros existentes;
- equivalência de nomes sem diferenciar maiúsculas/minúsculas e espaços;
- armazenamento de valores desconhecidos como `NULL`.

Os testes usam transações com rollback e não deixam dados no banco.