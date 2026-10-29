# Next Turn - Modelagem do Banco de Dados

## 1. Visão Geral

O banco de dados do Next Turn será desenvolvido utilizando PostgreSQL, hospedado no Supabase, e acessado pelo backend FastAPI por meio do SQLAlchemy.

A modelagem busca representar as informações necessárias ao funcionamento do MVP, considerando os requisitos estabelecidos para o catálogo de jogos, a autenticação dos usuários e o gerenciamento das sessões.

Inicialmente, o banco de dados será composto por três entidades principais:

| Entidade | Responsabilidade |
|---|---|
| `games` | Armazenar as informações dos jogos disponíveis no catálogo. |
| `users` | Armazenar os dados necessários ao cadastro e à autenticação dos usuários. |
| `user_sessions` | Armazenar e gerenciar as sessões autenticadas dos usuários. |

As entidades utilizarão identificadores do tipo UUID como chaves primárias.

A estrutura do banco será gerenciada por meio de migrações versionadas, permitindo realizar alterações de maneira controlada durante o desenvolvimento.

A modelagem inicial priorizará os atributos e relacionamentos necessários ao MVP, evitando estruturas adicionais sem justificativa funcional.

### 1.1. Diagrama Entidade-Relacionamento

O diagrama a seguir apresenta as entidades que compõem o banco de dados do Next Turn, seus atributos e os relacionamentos definidos para o MVP.

![Diagrama Entidade-Relacionamento do Next Turn](images/diagrama-banco.svg)

## 2. Entidade `games`

A entidade `games` será responsável por armazenar as informações dos jogos disponíveis no catálogo do Next Turn.

Seus atributos deverão permitir a apresentação dos jogos, a realização de buscas e filtros, a consulta aos detalhes e a recuperação das informações utilizadas pelo assistente de inteligência artificial.

### 2.1. Atributos

| Atributo | Tipo PostgreSQL | Obrigatório | Descrição |
|---|---|---|---|
| `id` | UUID | Sim | Identificador único do jogo. |
| `name` | TEXT | Sim | Nome do jogo. |
| `game_type` | TEXT | Sim | Tipo do jogo, inicialmente tabuleiro ou cartas. |
| `min_players` | INTEGER | Não | Quantidade mínima de jogadores. |
| `max_players` | INTEGER | Não | Quantidade máxima de jogadores. |
| `min_duration_minutes` | INTEGER | Não | Duração mínima estimada da partida, em minutos. |
| `max_duration_minutes` | INTEGER | Não | Duração máxima estimada da partida, em minutos. |
| `description` | TEXT | Sim | Descrição resumida do jogo. |
| `how_to_play` | TEXT | Sim | Explicação básica de como jogar. |
| `publisher` | TEXT | Não | Editora responsável pela publicação do jogo. |
| `image_url` | TEXT | Não | Referência à imagem do jogo, quando sua utilização estiver autorizada. |
| `manual_url` | TEXT | Não | Endereço do manual oficial, quando disponível. |
| `created_at` | TIMESTAMPTZ | Sim | Data e hora de criação do registro. |
| `updated_at` | TIMESTAMPTZ | Sim | Data e hora da última atualização do registro. |

Os atributos opcionais poderão receber `NULL` quando suas informações não estiverem disponíveis.

As informações desconhecidas não deverão ser substituídas por valores presumidos.

### 2.2. Chave Primária e Unicidade

O atributo `id` será definido como chave primária da entidade, utilizando UUIDs gerados automaticamente.

O atributo `name` deverá possuir uma restrição de unicidade que desconsidere diferenças entre letras maiúsculas e minúsculas, além de espaços no início e no final do texto.

Essa restrição será implementada por meio de um índice único sobre a versão normalizada do nome.

Dessa forma, registros como `UNO`, `uno` e ` UNO ` serão considerados duplicados.

Edições diferentes de um mesmo jogo poderão ser cadastradas separadamente, desde que sejam identificadas por nomes distintos.

### 2.3. Restrições de Integridade

A entidade deverá respeitar as seguintes restrições:

| Atributo | Restrição |
|---|---|
| `id` | Chave primária, não nula e gerada automaticamente. |
| `name` | Não poderá ser nulo, vazio ou composto apenas por espaços. |
| `game_type` | Aceitará somente os valores `tabuleiro` e `cartas`. |
| `min_players` | Quando informado, deverá ser maior que zero. |
| `max_players` | Quando informado, deverá ser maior que zero. |
| `min_players` e `max_players` | Quando ambos forem conhecidos, o mínimo não poderá superar o máximo. |
| `min_duration_minutes` | Quando informado, deverá ser maior que zero. |
| `max_duration_minutes` | Quando informado, deverá ser maior que zero. |
| `min_duration_minutes` e `max_duration_minutes` | Quando ambos forem conhecidos, o mínimo não poderá superar o máximo. |
| `description` | Não poderá ser nula, vazia ou composta apenas por espaços. |
| `how_to_play` | Não poderá ser nula, vazia ou composta apenas por espaços. |
| `created_at` | Deverá ser preenchido automaticamente durante a criação do registro. |
| `updated_at` | Deverá ser preenchido na criação e atualizado quando o registro for modificado. |

O preenchimento inicial dos atributos created_at e updated_at deverá ser automatizado. A atualização de updated_at após modificações nos registros será implementada por meio de um mecanismo apropriado na aplicação ou no banco de dados.

As restrições deverão ser aplicadas no PostgreSQL quando apropriado, utilizando mecanismos como `PRIMARY KEY`, `NOT NULL`, `CHECK` e índices únicos.

O backend também deverá validar os dados recebidos antes de realizar operações no banco.

### 2.4. Representação de Informações Incompletas

Os atributos relacionados à quantidade de jogadores e à duração das partidas poderão apresentar valores desconhecidos.

Para a quantidade de jogadores, os limites mínimo e máximo serão armazenados separadamente.

Quando apenas um limite for conhecido, o outro permanecerá como `NULL`, sem que isso represente necessariamente uma quantidade ilimitada de participantes.

As operações de filtragem deverão respeitar as regras estabelecidas no documento de requisitos, utilizando os limites disponíveis.

Para a duração das partidas, serão utilizados os atributos `min_duration_minutes` e `max_duration_minutes`.

Quando a fonte apresentar uma estimativa única de duração, o mesmo valor será armazenado em ambos os atributos.

Por exemplo, uma duração estimada de 30 minutos será representada por `min_duration_minutes = 30` e `max_duration_minutes = 30`.

Quando houver um intervalo conhecido, seus limites serão armazenados separadamente.

A apresentação das informações deverá respeitar essa distinção, evitando representar estimativas únicas artificialmente como intervalos.

### 2.5. Origem das Informações

Os jogos serão cadastrados inicialmente de maneira manual, utilizando informações obtidas de fontes confiáveis, conforme estabelecido no documento de fontes de dados.

As referências utilizadas serão documentadas e associadas aos respectivos jogos durante o processo de cadastro, sem a necessidade de criar uma entidade específica para armazená-las no PostgreSQL.

No caso das imagens, deverão ser registradas as informações necessárias para verificar a autorização de utilização, incluindo sua origem e eventuais condições aplicáveis.

A ausência de uma imagem autorizada não impedirá o cadastro do jogo.

## 3. Entidade `users`

A entidade `users` será responsável por armazenar as informações necessárias ao cadastro e à autenticação dos usuários do Next Turn.

Seus atributos deverão permitir a identificação dos usuários, a verificação de suas credenciais e o relacionamento com as sessões autenticadas.

### 3.1. Atributos

| Atributo | Tipo PostgreSQL | Obrigatório | Descrição |
|---|---|---|---|
| `id` | UUID | Sim | Identificador único do usuário. |
| `email` | TEXT | Sim | Endereço de e-mail utilizado para cadastro e login. |
| `password_hash` | TEXT | Sim | Hash da senha do usuário. |
| `created_at` | TIMESTAMPTZ | Sim | Data e hora de criação da conta. |
| `updated_at` | TIMESTAMPTZ | Sim | Data e hora da última atualização do registro. |

A entidade conterá apenas os atributos necessários às funcionalidades de autenticação previstas para o MVP, sem exigir informações pessoais adicionais.

### 3.2. Chave Primária e Unicidade

O atributo `id` será definido como chave primária da entidade, utilizando UUIDs gerados automaticamente.

O atributo `email` deverá possuir uma restrição de unicidade que desconsidere diferenças entre letras maiúsculas e minúsculas, além de espaços no início e no final do texto.

Essa restrição será implementada por meio de um índice único sobre a versão normalizada do endereço de e-mail.

Dessa forma, endereços como `usuario@exemplo.com` e `USUARIO@exemplo.com` serão considerados equivalentes para fins de cadastro e login.

O backend também deverá utilizar essa normalização ao consultar os usuários durante a autenticação.

### 3.3. Armazenamento das Senhas

As senhas dos usuários não deverão ser armazenadas em texto simples.

O atributo `password_hash` armazenará o resultado do processamento da senha utilizando o algoritmo Argon2id, desenvolvido especificamente para o armazenamento seguro de senhas.

Durante o cadastro, o backend será responsável por gerar o hash antes de persistir o registro no PostgreSQL.

Durante o login, a senha informada será verificada utilizando o algoritmo correspondente, sem a necessidade de recuperar a senha original.

A configuração dos parâmetros de segurança do algoritmo será definida durante a implementação, considerando as recomendações técnicas e os recursos disponíveis no ambiente de execução.

### 3.4. Restrições de Integridade

A entidade deverá respeitar as seguintes restrições:

| Atributo | Restrição |
|---|---|
| `id` | Chave primária, não nula e gerada automaticamente. |
| `email` | Não poderá ser nulo, vazio ou composto apenas por espaços. Deverá possuir unicidade normalizada. |
| `password_hash` | Não poderá ser nulo, vazio ou composto apenas por espaços. |
| `created_at` | Deverá ser preenchido automaticamente durante a criação do registro. |
| `updated_at` | Deverá ser preenchido na criação e atualizado quando o registro for modificado. |

O preenchimento inicial dos atributos `created_at` e `updated_at` deverá ser automatizado. A atualização de `updated_at` após modificações nos registros será implementada por meio de um mecanismo apropriado na aplicação ou no banco de dados.

As restrições deverão ser aplicadas no PostgreSQL quando apropriado, utilizando mecanismos como `PRIMARY KEY`, `NOT NULL`, `CHECK` e índices únicos.

O backend também deverá validar os dados recebidos, incluindo o formato dos endereços de e-mail e os critérios estabelecidos para aceitação das senhas.

### 3.5. Relacionamento com as Sessões

A entidade `users` possuirá um relacionamento de um para muitos com a entidade `user_sessions`.

Cada usuário poderá possuir múltiplas sessões simultâneas, enquanto cada sessão estará associada a um único usuário.

O relacionamento será estabelecido por meio de uma chave estrangeira na entidade `user_sessions`, referenciando o atributo `id` de `users`.

As informações relacionadas à validade e à revogação das sessões serão armazenadas em `user_sessions`, mantendo separadas as responsabilidades das duas entidades.

## 4. Entidade `user_sessions`

A entidade `user_sessions` será responsável por armazenar e gerenciar as sessões dos usuários autenticados no Next Turn.

Seus atributos deverão permitir a identificação das sessões, o controle de seus períodos de validade e a revogação do acesso às funcionalidades protegidas da aplicação.

Cada sessão estará associada a um JWT emitido pelo backend FastAPI, permitindo verificar se a autenticação correspondente permanece válida.

### 4.1. Atributos

| Atributo | Tipo PostgreSQL | Obrigatório | Descrição |
|---|---|---|---|
| `id` | UUID | Sim | Identificador único da sessão. |
| `user_id` | UUID | Sim | Identificador do usuário ao qual a sessão pertence. |
| `created_at` | TIMESTAMPTZ | Sim | Data e hora de criação da sessão. |
| `expires_at` | TIMESTAMPTZ | Sim | Data e hora de expiração da sessão. |
| `revoked_at` | TIMESTAMPTZ | Não | Data e hora em que a sessão foi revogada, quando aplicável. |

A entidade conterá apenas os atributos necessários ao gerenciamento das sessões previsto para o MVP, sem armazenar informações adicionais sobre dispositivos, endereços IP ou histórico de utilização.

### 4.2. Chave Primária e Relacionamento

O atributo `id` será definido como chave primária da entidade, utilizando UUIDs gerados automaticamente.

O atributo `user_id` será uma chave estrangeira obrigatória, referenciando `users.id`.

O relacionamento entre as entidades será de um para muitos, permitindo que um usuário possua múltiplas sessões simultâneas, enquanto cada sessão pertencerá a um único usuário.

A chave estrangeira utilizará a configuração `ON DELETE CASCADE`, garantindo que as sessões associadas a um usuário sejam excluídas automaticamente caso seu registro seja removido do banco de dados.

Essa configuração preservará a integridade referencial, impedindo a existência de sessões associadas a usuários inexistentes.

### 4.3. Validade e Revogação das Sessões

As sessões possuirão validade fixa de 24 horas, contadas a partir do momento do login, sem renovação automática durante sua utilização.

O atributo `created_at` registrará o momento de criação da sessão, enquanto `expires_at` armazenará seu prazo de expiração.

O JWT emitido pelo FastAPI deverá conter o identificador do usuário (`sub`), o identificador da sessão (`sid`) e a informação de expiração (`exp`).

O prazo de validade do JWT deverá corresponder ao prazo estabelecido para a sessão associada.

O atributo `revoked_at` será utilizado para registrar o encerramento antecipado de uma sessão.

Enquanto não houver revogação, esse atributo permanecerá como `NULL`. Quando o usuário realizar logout, o backend deverá registrar o momento da revogação da sessão correspondente.

Uma sessão somente será considerada ativa quando não estiver expirada nem tiver sido revogada.

Durante a validação de uma requisição protegida, o FastAPI deverá verificar a validade do JWT e consultar a sessão identificada pelo campo `sid`, confirmando sua existência, seu vínculo com o usuário e seu estado.

O logout deverá revogar somente a sessão atual, preservando as demais sessões válidas do mesmo usuário.

Não será necessário armazenar os JWTs completos no PostgreSQL, uma vez que o identificador da sessão permitirá realizar as verificações necessárias.

### 4.4. Restrições de Integridade

A entidade deverá respeitar as seguintes restrições:

| Atributo | Restrição |
|---|---|
| `id` | Chave primária, não nula e gerada automaticamente. |
| `user_id` | Chave estrangeira obrigatória, referenciando `users.id`, com `ON DELETE CASCADE`. |
| `created_at` | Deverá ser preenchido automaticamente durante a criação da sessão. |
| `expires_at` | Não poderá ser nulo e deverá representar um momento posterior a `created_at`. |
| `revoked_at` | Poderá ser nulo. Quando informado, deverá representar um momento igual ou posterior a created_at. |

O preenchimento de `created_at` deverá ser automatizado, enquanto o valor de `expires_at` será determinado pelo backend de acordo com a política de validade estabelecida.

As restrições deverão ser aplicadas no PostgreSQL quando apropriado, utilizando mecanismos como `PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL` e `CHECK`.

O backend também deverá garantir que as operações de criação, validação e revogação das sessões respeitem as regras de autenticação definidas para a aplicação.