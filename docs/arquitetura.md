# Next Turn - Arquitetura do Sistema

## 1. Visão Geral da Arquitetura

O Next Turn será desenvolvido utilizando uma arquitetura cliente-servidor, com separação entre frontend, backend e banco de dados.

A aplicação contará com uma interface web responsável pela interação com os usuários e uma API responsável pelo processamento das solicitações, aplicação das regras de negócio e comunicação com os serviços externos.

Essa organização busca facilitar o desenvolvimento, a manutenção e a evolução da aplicação, considerando os requisitos estabelecidos para o MVP e a experiência técnica da equipe.

### 1.1. Tecnologias Utilizadas

As principais tecnologias previstas para o desenvolvimento do Next Turn são:

| Camada | Tecnologia | Responsabilidade |
|---|---|---|
| Frontend | Next.js | Construção da interface, navegação e interação com os usuários. |
| Backend | FastAPI | Disponibilização da API, processamento das solicitações e aplicação das regras de negócio. |
| Validação de dados | Pydantic | Validação e estruturação dos dados recebidos e retornados pela API. |
| Acesso aos dados | SQLAlchemy | Comunicação entre o backend e o banco de dados. |
| Banco de dados | PostgreSQL (Supabase) | Armazenamento das informações dos jogos e dos usuários. |
| Inteligência artificial | Google Gemini API | Interpretação das solicitações e geração de recomendações e comparações contextualizadas. |
| Testes | pytest e Postman | Verificação dos comportamentos implementados e dos endpoints da API. |
| Containerização | Docker e Docker Compose | Configuração e execução dos serviços necessários ao desenvolvimento. |
| Integração contínua | GitHub Actions | Execução automatizada das verificações e dos testes do projeto. |

### 1.2. Comunicação entre os Componentes

O frontend será desenvolvido com Next.js e ficará responsável pela apresentação do catálogo, utilização dos filtros, visualização dos detalhes dos jogos e interação com o assistente de inteligência artificial.

O backend será desenvolvido com FastAPI e concentrará a API da aplicação, as regras de negócio, a autenticação dos usuários e as integrações com o banco de dados e os serviços externos.

A comunicação entre frontend e backend ocorrerá por meio de requisições HTTP, utilizando dados em formato JSON.

Ao receber uma solicitação, o backend deverá validar os dados, executar as operações necessárias e retornar uma resposta apropriada ao frontend.

Para consultar e armazenar informações, o backend utilizará SQLAlchemy na comunicação com o PostgreSQL, hospedado no Supabase.

As chamadas à API do Gemini também serão realizadas pelo backend, evitando a exposição de credenciais no frontend.

O assistente utilizará uma abordagem inicial de *Retrieval-Augmented Generation* (RAG), na qual informações relevantes serão recuperadas do catálogo e utilizadas como contexto para a elaboração de recomendações e comparações. Essa abordagem não exigirá a implementação de busca vetorial no MVP.

Para permitir que o assistente consulte o catálogo conforme a conversa evolui, será avaliada a utilização de *Function Calling*, recurso da API do Gemini que permite ao modelo solicitar a execução de funções disponibilizadas pela aplicação.

Nessa abordagem, o Gemini poderá identificar a necessidade de uma nova consulta e fornecer os argumentos necessários. O backend será responsável por validar esses argumentos, executar a operação e retornar os resultados ao modelo.

As funções de consulta deverão reutilizar as regras de filtragem estabelecidas para o catálogo, evitando a duplicação de lógica entre os mecanismos tradicionais de busca e o assistente.

A escolha definitiva da estratégia de integração com o Gemini será realizada após uma validação prática, considerando a confiabilidade das consultas, a complexidade de implementação, o consumo da API e os requisitos do MVP.

```mermaid
flowchart LR
    U["Usuário<br/>Navegador web"]

    subgraph V["Frontend — Vercel"]
        FE["Next.js<br/>Catálogo, filtros e interface do assistente"]
    end

    subgraph R["Backend — Render"]
        BE["FastAPI<br/>API, validação e autenticação"]
        SERV["Serviços<br/>Consultas, filtros e recomendações"]
        ORM["SQLAlchemy<br/>Acesso aos dados"]

        BE --> SERV
        SERV --> ORM
    end

    subgraph S["Banco de Dados — Supabase"]
        PG[("PostgreSQL<br/>games, users e user_sessions")]
    end

    GEM["Google Gemini API"]

    U <--> FE
    FE <-->|"HTTP / JSON"| BE
    ORM <-->|"Consultas e gravações"| PG
    SERV <-->|"Contexto do catálogo e respostas"| GEM
```

### 1.3. Princípios da Arquitetura

A organização do sistema seguirá os seguintes princípios:

- **Separação de responsabilidades:** frontend, backend e banco de dados deverão possuir responsabilidades claramente definidas, evitando a duplicação desnecessária de funcionalidades.

- **Simplicidade:** a arquitetura deverá priorizar soluções compatíveis com a dimensão do MVP, o prazo de desenvolvimento e a experiência técnica da equipe.

- **Segurança:** credenciais e informações sensíveis deverão ser protegidas, e as funcionalidades restritas deverão possuir mecanismos de autenticação e controle de acesso.

- **Reutilização de código:** operações compartilhadas, especialmente as regras de consulta e filtragem dos jogos, deverão ser organizadas de maneira que possam ser utilizadas por diferentes funcionalidades da aplicação.

- **Manutenibilidade:** o código deverá possuir uma organização que facilite sua compreensão, realização de testes e implementação de melhorias.

- **Desenvolvimento incremental:** a aplicação deverá permitir a implementação e integração progressiva das funcionalidades, começando pelos componentes essenciais ao funcionamento do catálogo.

## 2. Organização da Aplicação

O Next Turn será organizado em dois projetos principais: frontend e backend, mantidos em um mesmo repositório.

Essa separação busca facilitar a identificação das responsabilidades de cada componente, permitindo que o desenvolvimento e a manutenção da aplicação sejam realizados de maneira organizada.

A estrutura adotada seguirá uma abordagem modular, priorizando a simplicidade e evitando abstrações desnecessárias para o escopo do MVP.

### 2.1. Organização do Frontend

O frontend será desenvolvido utilizando Next.js e ficará responsável pela apresentação da interface e pelas interações dos usuários com a aplicação.

Sua organização deverá permitir a separação entre páginas, componentes reutilizáveis e funções responsáveis pela comunicação com o backend.

Entre suas principais responsabilidades estarão:

- Apresentar o catálogo de jogos e suas informações.
- Disponibilizar os mecanismos de busca e filtragem.
- Exibir os detalhes dos jogos por meio de modais.
- Disponibilizar as interfaces de cadastro, login e logout.
- Permitir a interação com o assistente conversacional.
- Apresentar os resultados e as mensagens retornadas pelo backend.

As regras de negócio relacionadas à validação dos dados, autenticação, filtragem e recomendação serão centralizadas no FastAPI.

O frontend poderá realizar validações básicas para melhorar a experiência do usuário, mas não será responsável por garantir o cumprimento das regras de negócio.

### 2.2. Organização do Backend

O backend será desenvolvido com FastAPI e concentrará as responsabilidades de processamento, validação das solicitações, aplicação das regras de negócio e integração com os demais serviços.

Sua organização seguirá uma separação em módulos com responsabilidades específicas:

- **Rotas:** receber as requisições HTTP, encaminhá-las para as operações correspondentes e retornar as respostas da API.
- **Esquemas de dados:** definir as estruturas utilizadas para validar entradas e saídas por meio do Pydantic.
- **Modelos:** representar as entidades persistidas no banco de dados utilizando SQLAlchemy.
- **Serviços:** implementar as operações e regras de negócio da aplicação, incluindo consultas ao catálogo, autenticação e integração com o assistente de IA.
- **Acesso ao banco de dados:** gerenciar a conexão e as sessões utilizadas nas operações com o PostgreSQL.
- **Configurações:** centralizar parâmetros e configurações necessários ao funcionamento da aplicação, incluindo o acesso seguro às variáveis de ambiente.

Essa separação deverá facilitar a reutilização das operações e a realização de testes, sem exigir a criação de camadas adicionais que não sejam necessárias ao MVP.

### 2.3. Reutilização das Operações do Catálogo

As operações de consulta e filtragem dos jogos deverão ser implementadas no backend de maneira reutilizável.

Essa organização permitirá que diferentes funcionalidades utilizem as mesmas regras de negócio, especialmente:

- A busca e os filtros tradicionais disponíveis na interface.
- As consultas realizadas pelo assistente de inteligência artificial.
- As verificações automatizadas das regras de filtragem.

Dessa forma, o assistente poderá recuperar informações do catálogo utilizando as operações já existentes, sem a necessidade de implementar uma segunda lógica de filtragem.

Caso seja adotado Function Calling, as funções disponibilizadas ao Gemini deverão utilizar essas operações internas do backend.

O FastAPI permanecerá responsável por validar os argumentos fornecidos pelo modelo e controlar a execução das consultas.

### 2.4. Estrutura Inicial de Diretórios

O repositório será organizado inicialmente de forma a distinguir os códigos do frontend, backend e a documentação do projeto.

A estrutura sugerida é:

```text
next-turn/
├── frontend/
│   └── src/
│       ├── app/
│       ├── components/
│       └── lib/
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── schemas/
│   │   ├── models/
│   │   ├── services/
│   │   ├── db/
│   │   ├── core/
│   │   └── main.py
│   └── tests/
│
└── docs/
```

No frontend, o diretório `app` será utilizado para organizar as páginas e rotas da aplicação, enquanto `components` reunirá os componentes reutilizáveis da interface. O diretório `lib` poderá concentrar funções auxiliares, incluindo a comunicação com a API.

No backend, os diretórios representarão os principais grupos de responsabilidades definidos anteriormente.

O diretório `tests` reunirá os testes automatizados do backend, enquanto `docs` continuará armazenando a documentação do projeto.

Essa estrutura representa uma proposta inicial e poderá ser ajustada conforme as necessidades identificadas durante o desenvolvimento, preservando a separação de responsabilidades estabelecida.

## 3. Fluxos Principais

Os fluxos principais descrevem como os componentes do Next Turn deverão interagir para executar as funcionalidades essenciais do MVP.

Nesta seção, serão apresentados os processos de consulta ao catálogo, autenticação dos usuários e interação com o assistente de inteligência artificial.

### 3.1. Fluxo do Catálogo e Filtragem

O catálogo será disponibilizado publicamente, permitindo que usuários autenticados e não autenticados consultem os jogos cadastrados.

Ao acessar a aplicação, o frontend realizará uma requisição ao backend para recuperar as informações necessárias à apresentação do catálogo.

O FastAPI receberá a solicitação por meio das rotas correspondentes e utilizará os serviços responsáveis pelas consultas ao PostgreSQL.

As informações recuperadas serão retornadas ao frontend em formato JSON e utilizadas para apresentar os jogos por meio de cards.

Quando o usuário realizar uma busca ou selecionar filtros, os critérios informados serão enviados ao backend, que deverá validá-los e aplicar as regras de negócio estabelecidas no documento de requisitos.

As consultas deverão considerar os critérios de nome, quantidade de jogadores e duração mínima e/ou máxima, permitindo sua utilização individual ou combinada.

O processamento dos filtros será centralizado nos serviços do backend, utilizando SQLAlchemy para realizar as consultas ao PostgreSQL.

Após a execução da consulta, o backend retornará os jogos compatíveis com os critérios solicitados.

Quando nenhum jogo atender aos critérios, a aplicação deverá informar a ausência de resultados. Eventuais falhas de comunicação ou processamento deverão ser tratadas separadamente.

A consulta ao catálogo e a utilização dos filtros não exigirão autenticação.

### 3.2. Fluxo de Autenticação

A autenticação dos usuários será implementada no backend FastAPI, utilizando JSON Web Tokens (JWT) associados a sessões armazenadas no PostgreSQL.

O frontend será responsável por disponibilizar as interfaces de cadastro, login e logout, enquanto o backend realizará a validação das credenciais, a emissão e verificação dos tokens e o gerenciamento das sessões.

A autenticação será exigida para a utilização do assistente de inteligência artificial. As funcionalidades de consulta ao catálogo, busca, filtragem e visualização dos detalhes dos jogos permanecerão públicas.

#### 3.2.1. Cadastro de Usuários

O cadastro será realizado por meio de um formulário no frontend, no qual o usuário informará seu endereço de e-mail e uma senha.

Os dados serão encaminhados ao FastAPI, responsável por validar as informações recebidas e verificar se o endereço de e-mail já está associado a outra conta.

Antes do armazenamento no PostgreSQL, a senha deverá ser processada utilizando um algoritmo adequado de hash, evitando seu armazenamento em texto simples.

Após a conclusão do cadastro, o backend retornará uma resposta informando o resultado da operação, que será apresentada ao usuário pelo frontend.

#### 3.2.2. Login e Manutenção da Sessão

O login será realizado mediante o envio do endereço de e-mail e da senha informados pelo usuário ao backend.

O FastAPI deverá localizar o usuário correspondente no PostgreSQL e verificar se a senha fornecida corresponde ao hash armazenado.

Quando as credenciais forem válidas, o backend criará um registro de sessão no banco de dados e emitirá um JWT assinado, contendo as informações necessárias para identificar o usuário e a sessão correspondente.

O JWT utilizará um identificador de usuário (`sub`), um identificador de sessão (`sid`) e um prazo de expiração (`exp`).

Tanto o JWT quanto a sessão terão validade fixa de 24 horas, contadas a partir do login. Não será implementado um mecanismo de renovação automática por meio de refresh tokens no MVP.

O sistema permitirá que um mesmo usuário mantenha múltiplas sessões simultâneas, cada uma identificada individualmente.

A estratégia de armazenamento e transporte do JWT no navegador será definida antes da implementação da integração de autenticação entre frontend e backend, considerando os requisitos de segurança e a infraestrutura de publicação.

Quando as credenciais forem inválidas, o backend deverá recusar a autenticação e retornar uma resposta apropriada, sem revelar informações sensíveis.

#### 3.2.3. Controle de Acesso e Logout

As funcionalidades protegidas deverão verificar a autenticação das requisições antes de executar suas operações.

O FastAPI será responsável por validar a assinatura e a expiração do JWT, identificar a sessão correspondente e consultar seu estado no PostgreSQL.

O acesso somente será autorizado quando o token estiver válido e a sessão associada pertencer ao usuário identificado, não estiver expirada e não tiver sido revogada.

No MVP, essa verificação será necessária principalmente para as solicitações destinadas ao assistente de inteligência artificial.

Quando o usuário realizar logout, o backend deverá revogar a sessão atual no PostgreSQL, impedindo que o JWT associado continue autorizando operações protegidas.

A credencial também deverá ser descartada do navegador, conforme o mecanismo de armazenamento adotado.

O encerramento de uma sessão não deverá invalidar automaticamente outras sessões ativas do mesmo usuário.

Após a expiração do JWT ou da sessão, será necessário realizar um novo login para acessar as funcionalidades protegidas.

O encerramento ou a expiração da sessão não deverá comprometer a utilização das funcionalidades públicas do Next Turn.

### 3.3. Fluxo do Assistente de Inteligência Artificial

O Next Turn disponibilizará um assistente conversacional integrado ao catálogo, utilizando a API do Google Gemini para auxiliar os usuários na descoberta, recomendação e comparação de jogos.

A interação com o assistente será realizada pelo frontend, enquanto o FastAPI será responsável pelo processamento das solicitações, controle de acesso, recuperação das informações do catálogo e comunicação com o Gemini.

O assistente utilizará uma abordagem inicial de *Retrieval-Augmented Generation* (RAG), fundamentando suas respostas nas informações disponíveis no PostgreSQL, sem a necessidade de implementar busca vetorial no MVP.

#### 3.3.1. Processamento das Solicitações

Quando um usuário enviar uma mensagem ao assistente, o frontend encaminhará a solicitação ao backend.

Antes de processá-la, o FastAPI deverá verificar a autenticação do usuário e aplicar os controles de utilização estabelecidos nos requisitos não funcionais.

Após essas verificações, o backend realizará a comunicação com o Gemini, fornecendo as informações necessárias para interpretar a solicitação e considerar o contexto da conversa.

As respostas destinadas ao usuário serão retornadas pelo backend e apresentadas na interface do assistente.

#### 3.3.2. Recuperação de Informações do Catálogo

Para permitir a recuperação de informações durante a conversa, será avaliada a utilização de *Function Calling*, mecanismo que permite ao Gemini solicitar a execução de funções disponibilizadas pela aplicação.

Nessa abordagem, o modelo poderá identificar a necessidade de consultar o catálogo e fornecer os argumentos necessários para a operação.

O backend será responsável por validar esses argumentos e executar as consultas utilizando os serviços internos responsáveis pelo catálogo.

Essas operações deverão reutilizar as regras de busca e filtragem já implementadas para a aplicação, evitando a duplicação de lógica.

Após a consulta ao PostgreSQL, os resultados relevantes serão fornecidos ao Gemini como contexto para a elaboração da resposta.

A definição final dessa estratégia dependerá de sua validação prática, considerando a confiabilidade das consultas, a complexidade de implementação e o consumo da API.

#### 3.3.3. Gerenciamento do Contexto da Conversa

O assistente deverá considerar as mensagens anteriores da conversa ativa para interpretar perguntas de acompanhamento e alterações nos critérios informados pelo usuário.

Os filtros selecionados no catálogo serão utilizados como referência inicial para as recomendações.

Quando o usuário solicitar uma alteração durante a conversa, os critérios atualizados deverão prevalecer sobre os anteriores, preservando os demais que continuarem aplicáveis.

Essas alterações deverão permanecer válidas durante a conversa ativa, até que sejam novamente modificadas, sem atualizar automaticamente os filtros apresentados na interface do catálogo.

O sistema deverá manter as informações necessárias para preservar esse contexto durante a interação, sem exigir o armazenamento permanente do histórico das conversas.

A forma de gerenciamento desse contexto será definida durante a implementação, considerando a simplicidade e os requisitos do MVP.

#### 3.3.4. Recomendações e Comparações

As recomendações deverão ser elaboradas com base nos jogos recuperados do catálogo e nas preferências informadas pelo usuário.

A aplicação deverá garantir que as regras objetivas de filtragem sejam aplicadas pelo backend, sem depender exclusivamente da interpretação do Gemini.

O assistente também deverá permitir comparações entre jogos cadastrados, utilizando suas características para apresentar diferenças e semelhanças relevantes.

Quando uma comparação envolver jogos que não atendam aos filtros ativos, essa incompatibilidade deverá ser esclarecida quando relevante.

O assistente não deverá apresentar títulos inexistentes no catálogo como recomendações disponíveis, nem tratar informações desconhecidas como fatos confirmados.

#### 3.3.5. Tratamento de Limitações e Falhas

Quando não existirem jogos compatíveis com os critérios solicitados, o assistente deverá comunicar a ausência de resultados.

Solicitações relacionadas a jogos não cadastrados ou informações indisponíveis deverão ser tratadas de maneira apropriada, evitando respostas fundamentadas em dados presumidos.

Falhas na comunicação com o Gemini, argumentos inválidos nas solicitações de funções ou limitações de utilização da API deverão ser tratados pelo backend.

Nessas situações, a aplicação deverá apresentar mensagens adequadas ao usuário, sem comprometer a utilização das funcionalidades públicas do catálogo.

## 4. Infraestrutura e Execução

A infraestrutura do Next Turn será organizada para permitir o desenvolvimento local, a execução de testes e a publicação de uma versão funcional da aplicação.

A configuração dos ambientes deverá considerar as tecnologias estabelecidas para o projeto, priorizando a simplicidade, a segurança das informações e a facilidade de reprodução do ambiente de desenvolvimento.

### 4.1. Ambiente de Desenvolvimento

O desenvolvimento será realizado localmente, utilizando Docker e Docker Compose para configurar e executar os serviços da aplicação.

O frontend Next.js e o backend FastAPI serão executados em contêineres separados, permitindo padronizar seus ambientes de execução e facilitar a configuração do projeto pelos integrantes da equipe.

O Docker Compose será responsável por coordenar a execução desses serviços e permitir sua comunicação.

O ambiente deverá possibilitar que as alterações realizadas no código sejam refletidas durante o desenvolvimento, sem a necessidade de reconstruir os contêineres a cada modificação.

O banco de dados será disponibilizado pelo Supabase, por meio de um projeto compartilhado pela equipe, destinado ao desenvolvimento e à validação das funcionalidades antes de sua publicação.

Esse projeto será separado do ambiente de produção, permitindo realizar alterações e experimentos sem comprometer os dados utilizados pela versão pública da aplicação.

As configurações deverão permitir que os integrantes da equipe reproduzam o ambiente de desenvolvimento a partir das instruções disponíveis no repositório.

As alterações na estrutura do banco de dados deverão ser controladas por meio de migrações versionadas, mantendo a consistência entre os ambientes.

### 4.2. Containerização dos Serviços

A aplicação utilizará Docker para definir ambientes de execução reproduzíveis para o frontend e o backend.

O Docker Compose será utilizado para gerenciar esses serviços, incluindo suas configurações, dependências e comunicação.

Inicialmente, a configuração deverá contemplar:

- A execução do frontend Next.js em um contêiner.
- A execução do backend FastAPI em um contêiner separado.
- A comunicação entre frontend e backend.
- A conexão do backend com o PostgreSQL hospedado no Supabase.
- O gerenciamento das configurações necessárias por meio de variáveis de ambiente.
- A utilização de mecanismos que facilitem o desenvolvimento, permitindo a atualização do código sem reconstruções desnecessárias dos contêineres.

O banco de dados não precisará ser executado localmente por meio de contêineres, uma vez que será disponibilizado pelo Supabase.

Caso necessário, uma instância temporária do PostgreSQL poderá ser utilizada para a execução de testes automatizados que exijam isolamento dos dados.

A estrutura de containerização poderá ser ajustada conforme as necessidades identificadas durante o desenvolvimento, evitando a inclusão de serviços desnecessários ao MVP.

### 4.3. Publicação da Aplicação

Para a disponibilização da versão inicial do Next Turn, está prevista a utilização dos seguintes serviços:

| Componente | Serviço | Finalidade |
|---|---|---|
| Frontend | Vercel | Hospedagem da aplicação Next.js. |
| Backend | Render | Hospedagem da API desenvolvida com FastAPI. |
| Banco de dados | Supabase | Hospedagem do PostgreSQL. |
| Inteligência artificial | Google Gemini API | Processamento das solicitações do assistente. |

O frontend publicado na Vercel realizará requisições ao backend hospedado no Render.

O FastAPI será responsável pela comunicação com o PostgreSQL disponibilizado pelo Supabase e pelas chamadas à API do Gemini.

Serão utilizados projetos Supabase distintos para os ambientes de desenvolvimento/staging e produção, garantindo que as alterações realizadas durante o desenvolvimento não afetem diretamente o banco de dados da aplicação publicada.

A estrutura do banco de produção deverá ser mantida consistente com as alterações aprovadas e validadas no ambiente de desenvolvimento/staging.

A configuração dos serviços deverá permitir que a aplicação seja acessada publicamente por meio de conexões HTTPS.

A comunicação entre frontend e backend deverá considerar as políticas de segurança aplicáveis, incluindo a configuração das origens autorizadas e o mecanismo de autenticação escolhido.

A forma de conexão com o PostgreSQL hospedado será definida considerando as opções disponibilizadas pelo Supabase e a compatibilidade com o ambiente de execução do backend.

### 4.4. Configurações e Variáveis de Ambiente

As configurações específicas dos ambientes serão gerenciadas por meio de variáveis de ambiente.

Essas configurações poderão incluir endereços de serviços, credenciais de conexão, chaves de API e parâmetros relacionados à autenticação e ao controle de utilização do assistente.

Informações sensíveis não deverão ser armazenadas diretamente no código-fonte nem disponibilizadas publicamente no repositório.

O projeto deverá disponibilizar arquivos de exemplo contendo os nomes das variáveis necessárias, sem incluir seus valores sensíveis.

As variáveis utilizadas pelo frontend deverão conter apenas informações que possam ser expostas ao navegador. Credenciais de acesso ao PostgreSQL e à API do Gemini permanecerão restritas ao backend.

Cada ambiente deverá utilizar as configurações e credenciais correspondentes aos seus respectivos serviços.

### 4.5. Integração Contínua e Implantação

O projeto utilizará GitHub Actions para automatizar verificações relacionadas à qualidade e ao funcionamento da aplicação.

Inicialmente, os workflows deverão contemplar a execução dos principais testes automatizados do backend e outras verificações definidas pela equipe.

Essas verificações poderão ser executadas durante a abertura ou atualização de Pull Requests, permitindo identificar problemas antes da integração das alterações à branch principal.

Os testes automatizados que realizarem modificações nos dados deverão utilizar recursos isolados, evitando interferências no banco compartilhado de desenvolvimento/staging.

A publicação dos serviços poderá ser integrada ao repositório GitHub, permitindo atualizar as aplicações hospedadas a partir das alterações aprovadas.

As configurações específicas de implantação serão definidas durante a preparação dos ambientes de hospedagem.

### 4.6. Validação do Ambiente Publicado

Antes da entrega do MVP, a equipe deverá verificar o funcionamento dos principais fluxos da aplicação no ambiente publicado.

Essa validação deverá contemplar a comunicação entre frontend e backend, o acesso ao banco de dados, a autenticação dos usuários e a integração com o assistente de inteligência artificial.

As alterações deverão ser verificadas no ambiente de desenvolvimento/staging antes de sua aplicação em produção.

Também deverão ser observadas possíveis limitações dos serviços de hospedagem utilizados, especialmente em relação à disponibilidade, ao consumo de recursos e aos limites de utilização.

O objetivo será garantir que a versão publicada permita demonstrar as funcionalidades essenciais do Next Turn de maneira integrada.