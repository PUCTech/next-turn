# Next Turn - Especificação de Requisitos

## 1. Requisitos Funcionais

Os requisitos funcionais descrevem os comportamentos que o Next Turn deverá oferecer aos usuários.

Cada requisito será identificado pelo prefixo `RF`, seguido de um número sequencial, e acompanhado de critérios de aceitação que permitirão verificar seu cumprimento.

### 1.1. Catálogo de Jogos

#### RF-01 - Visualização do Catálogo

**Descrição:** O sistema deverá permitir que usuários autenticados e não autenticados visualizem os jogos disponíveis no catálogo.

**Critérios de aceitação:**

- Os jogos cadastrados deverão ser apresentados por meio de cards.
- As informações exibidas deverão corresponder aos registros disponíveis no banco de dados.
- O catálogo deverá ser acessível sem a necessidade de autenticação.
- Caso não existam jogos cadastrados, a aplicação deverá apresentar uma mensagem informando que o catálogo está vazio.
- Caso ocorra uma falha no carregamento dos jogos, a aplicação deverá apresentar uma mensagem de erro, distinguindo essa situação de um catálogo vazio.

#### RF-02 - Apresentação das Informações Resumidas

**Descrição:** Cada card do catálogo deverá apresentar as principais características de um jogo, permitindo que o usuário identifique rapidamente seu título e suas informações básicas.

**Critérios de aceitação:**

- Cada card deverá apresentar o nome e o tipo do jogo.
- Deverão ser exibidas a quantidade de jogadores e a duração estimada da partida, conforme as informações disponíveis.
- A quantidade de jogadores e a duração deverão ser apresentadas de maneira compreensível, respeitando os valores e intervalos registrados.
- Informações desconhecidas deverão ser identificadas de maneira apropriada, sem a utilização de valores presumidos.
- Quando uma duração for informada como estimativa única, ela não deverá ser apresentada artificialmente como um intervalo.
- A ausência de atributos opcionais não deverá impedir a apresentação do jogo ou comprometer a exibição das demais informações disponíveis.
- Quando houver uma imagem disponível e autorizada para utilização, ela deverá ser exibida no card.
- Na ausência de uma imagem, o sistema deverá apresentar uma alternativa visual que preserve a organização do catálogo.

### 1.2. Busca e Filtragem

As funcionalidades de busca e filtragem estarão disponíveis para usuários autenticados e não autenticados, permitindo localizar jogos conforme os critérios informados.

#### RF-03 - Busca de Jogos pelo Nome

**Descrição:** O sistema deverá permitir que os usuários localizem jogos disponíveis no catálogo por meio de uma busca textual pelo nome.

**Critérios de aceitação:**

- O usuário deverá conseguir pesquisar jogos informando seus nomes completos ou parciais.
- A busca não deverá diferenciar letras maiúsculas de minúsculas.
- Os resultados deverão apresentar apenas jogos cujos nomes correspondam ao texto pesquisado.
- Quando o campo de busca estiver vazio, nenhum critério de pesquisa textual deverá ser aplicado.

#### RF-04 - Filtragem por Quantidade de Jogadores

**Descrição:** O sistema deverá permitir que os usuários encontrem jogos compatíveis com a quantidade de participantes informada.

**Critérios de aceitação:**

- O usuário deverá conseguir informar uma quantidade positiva de jogadores.
- Quando os valores mínimo e máximo de participantes de um jogo forem conhecidos, ele será considerado compatível se a quantidade informada estiver dentro desse intervalo, incluindo seus limites.
- Quando apenas a quantidade mínima de participantes de um jogo for conhecida, não será aplicado um limite superior durante a filtragem.
- Quando apenas a quantidade máxima de participantes de um jogo for conhecida, não será aplicado um limite inferior além da exigência de pelo menos um participante.
- Jogos que não possuam nenhum dos limites de participantes conhecidos deverão ser excluídos dos resultados enquanto esse filtro estiver ativo.
- A remoção do filtro deverá permitir que esses jogos voltem a aparecer, respeitando os demais critérios selecionados.

#### RF-05 - Filtragem por Duração

**Descrição:** O sistema deverá permitir que os usuários encontrem jogos conforme os limites mínimo e máximo de duração desejados.

**Critérios de aceitação:**

- O usuário deverá conseguir informar uma duração mínima e/ou máxima desejada, em minutos.
- Quando uma duração mínima for informada, o jogo deverá apresentar uma duração mínima estimada igual ou superior ao valor solicitado.
- Quando uma duração máxima for informada, o jogo deverá apresentar uma duração máxima estimada menor ou igual ao limite solicitado.
- Quando ambos os limites forem informados, o jogo deverá atender simultaneamente às duas condições.
- Quando um jogo possuir apenas uma estimativa única de duração, esse valor será utilizado como referência para verificar sua compatibilidade com os critérios informados.
- Jogos que não possuam informações suficientes para verificar os limites solicitados deverão ser excluídos dos resultados enquanto o filtro correspondente estiver ativo.
- Os valores informados pelo usuário deverão ser positivos e, quando ambos estiverem preenchidos, a duração mínima não poderá ser superior à máxima.
- A remoção dos critérios de duração deverá permitir que os jogos excluídos por esse filtro voltem a aparecer, respeitando os demais critérios selecionados.

#### RF-06 - Combinação de Critérios e Apresentação dos Resultados

**Descrição:** O sistema deverá permitir que os usuários combinem a busca textual e os filtros disponíveis, apresentando apenas os jogos que atendam a todos os critérios selecionados.

**Critérios de aceitação:**

- A busca pelo nome e os filtros de quantidade de jogadores, duração mínima e duração máxima deverão poder ser utilizados simultaneamente.
- Quando múltiplos critérios estiverem ativos, somente os jogos que atenderem a todos eles deverão ser apresentados.
- O usuário deverá conseguir modificar ou remover individualmente os critérios aplicados.
- A remoção de todos os critérios deverá restaurar a visualização do catálogo completo.
- Quando nenhum jogo atender aos critérios selecionados, a aplicação deverá apresentar uma mensagem informando a ausência de resultados.
- A ausência de resultados deverá ser distinguida de falhas no carregamento do catálogo.

### 1.3. Detalhes dos Jogos

#### RF-07 - Visualização dos Detalhes

**Descrição:** O sistema deverá permitir que os usuários consultem informações detalhadas sobre um jogo por meio de um modal, acessível a partir de seu card no catálogo.

**Critérios de aceitação:**

- O usuário deverá conseguir abrir o modal ao selecionar um jogo no catálogo.
- O modal deverá apresentar as informações correspondentes ao jogo selecionado.
- O usuário deverá conseguir fechar o modal e retornar à visualização do catálogo.
- O fechamento do modal não deverá remover os critérios de busca e filtragem anteriormente selecionados.
- A consulta aos detalhes dos jogos deverá estar disponível sem a necessidade de autenticação.
- Caso ocorra uma falha no carregamento dos detalhes, a aplicação deverá informar o problema e permitir que o usuário retorne ao catálogo.

#### RF-08 - Apresentação das Informações Detalhadas

**Descrição:** O modal deverá apresentar informações que permitam ao usuário compreender as principais características e o funcionamento básico do jogo selecionado.

**Critérios de aceitação:**

- O modal deverá apresentar o nome e o tipo do jogo.
- Deverão ser apresentadas a quantidade de jogadores e a duração estimada da partida, conforme as informações disponíveis.
- O modal deverá apresentar uma descrição resumida do jogo.
- O modal deverá apresentar uma explicação básica de como jogar, utilizando linguagem compreensível para jogadores iniciantes.
- Quando disponível, a editora responsável pela publicação do jogo deverá ser identificada.
- Informações desconhecidas não deverão ser apresentadas como valores confirmados.
- Quando houver uma imagem disponível e autorizada para utilização, ela poderá ser apresentada no modal.
- Quando houver um link para o manual oficial do jogo, ele poderá ser disponibilizado para consulta.

### 1.4. Autenticação de Usuários

O Next Turn deverá disponibilizar mecanismos de cadastro, login e logout, permitindo que os usuários acessem funcionalidades que exigem autenticação.

A navegação pelo catálogo, a busca, a filtragem e a consulta aos detalhes dos jogos permanecerão públicas. A autenticação será necessária para utilizar o assistente de inteligência artificial.

#### RF-09 - Cadastro de Usuários

**Descrição:** O sistema deverá permitir que novos usuários criem uma conta utilizando um endereço de e-mail e uma senha.

**Critérios de aceitação:**

- O usuário deverá conseguir realizar seu cadastro informando um endereço de e-mail e uma senha.
- O sistema deverá verificar se os dados informados atendem aos critérios de validação estabelecidos.
- O sistema não deverá permitir o cadastro de duas contas com o mesmo endereço de e-mail.
- Quando os dados informados forem inválidos, o sistema deverá apresentar uma mensagem apropriada.
- Quando o cadastro for concluído com sucesso, o usuário deverá receber uma confirmação.
- As senhas não deverão ser armazenadas em texto simples.

#### RF-10 - Login de Usuários

**Descrição:** O sistema deverá permitir que usuários cadastrados realizem login utilizando suas credenciais.

**Critérios de aceitação:**

- O usuário deverá conseguir realizar login informando seu endereço de e-mail e sua senha.
- O sistema deverá verificar as credenciais informadas antes de permitir o acesso às funcionalidades protegidas.
- Quando as credenciais forem válidas, o usuário deverá ser autenticado.
- Quando as credenciais forem inválidas, o sistema deverá apresentar uma mensagem de erro sem revelar informações sensíveis sobre a conta.
- A autenticação deverá permanecer válida durante a navegação enquanto a sessão estiver ativa.
- O usuário autenticado deverá conseguir acessar o assistente de inteligência artificial.

#### RF-11 - Logout de Usuários

**Descrição:** O sistema deverá permitir que usuários autenticados encerrem sua sessão.

**Critérios de aceitação:**

- O usuário autenticado deverá conseguir realizar logout.
- Após o logout, a aplicação deverá encerrar o estado de autenticação do usuário.
- O usuário que realizar logout não deverá conseguir acessar funcionalidades protegidas sem se autenticar novamente.
- O logout não deverá impedir a utilização das funcionalidades públicas da aplicação.

#### RF-12 - Controle de Acesso às Funcionalidades Protegidas

**Descrição:** O sistema deverá restringir o acesso ao assistente de inteligência artificial aos usuários autenticados.

**Critérios de aceitação:**

- Usuários não autenticados não deverão conseguir utilizar o assistente de inteligência artificial.
- Quando um usuário não autenticado tentar acessar o assistente, a aplicação deverá informar que é necessário realizar login.
- O backend deverá verificar a autenticação antes de processar requisições destinadas às funcionalidades protegidas do assistente.
- Requisições não autenticadas aos recursos protegidos deverão ser recusadas.
- As funcionalidades públicas do catálogo deverão permanecer acessíveis independentemente do estado de autenticação do usuário.

### 1.5. Assistente de Recomendação com Inteligência Artificial

O Next Turn deverá disponibilizar um assistente conversacional integrado ao catálogo, utilizando inteligência artificial para auxiliar os usuários na descoberta, recomendação e comparação de jogos.

O assistente utilizará a API do Google Gemini e deverá fundamentar suas respostas nas informações recuperadas do catálogo, seguindo a abordagem de *Retrieval-Augmented Generation* (RAG) definida para o MVP.

#### RF-13 - Acesso e Interação com o Assistente

**Descrição:** O sistema deverá permitir que usuários autenticados acessem o assistente de inteligência artificial diretamente pelo catálogo e interajam por meio de uma conversa em linguagem natural.

**Critérios de aceitação:**

- O assistente deverá estar acessível a partir do catálogo, sem exigir a navegação para uma página exclusiva.
- O usuário autenticado deverá conseguir abrir e fechar a interface do assistente.
- O usuário deverá conseguir enviar perguntas e receber respostas em linguagem natural.
- O assistente deverá considerar o contexto das mensagens anteriores durante a conversa ativa, permitindo perguntas de acompanhamento.
- O histórico das conversas não precisará ser armazenado permanentemente.
- A utilização do assistente deverá respeitar as regras de autenticação estabelecidas no RF-12.

#### RF-14 - Recomendações Contextualizadas

**Descrição:** O sistema deverá permitir que os usuários solicitem recomendações de jogos por meio de perguntas em linguagem natural, considerando suas preferências, os filtros selecionados e o contexto da conversa.

**Critérios de aceitação:**

- O usuário deverá conseguir solicitar recomendações descrevendo suas preferências ou a situação em que pretende jogar.
- O assistente deverá utilizar informações recuperadas do catálogo para fundamentar suas recomendações.
- Os filtros selecionados no catálogo deverão ser considerados por padrão na elaboração das recomendações.
- Quando o usuário solicitar explicitamente uma alteração nos critérios durante a conversa, o assistente deverá considerar os novos valores até que sejam novamente alterados, preservando os demais critérios aplicáveis.
- Alterações interpretadas durante a conversa não deverão modificar automaticamente os filtros selecionados na interface do catálogo.
- Quando não for possível identificar com clareza os critérios desejados, o assistente deverá solicitar esclarecimentos quando necessário.
- O assistente deverá recomendar apenas jogos cadastrados no catálogo.
- As recomendações deverão apresentar justificativas relacionadas às características dos jogos e às preferências informadas pelo usuário.
- Informações desconhecidas não deverão ser apresentadas como fatos confirmados.

#### RF-15 - Comparação de Jogos

**Descrição:** O sistema deverá permitir que os usuários solicitem comparações entre jogos disponíveis no catálogo por meio do assistente conversacional.

**Critérios de aceitação:**

- O usuário deverá conseguir solicitar a comparação entre dois ou mais jogos cadastrados.
- O assistente deverá utilizar as informações disponíveis no catálogo para identificar diferenças e semelhanças relevantes entre os títulos.
- As comparações poderão considerar características como quantidade de jogadores, duração e funcionamento dos jogos.
- Quando o usuário informar preferências ou necessidades específicas, o assistente deverá considerá-las na comparação.
- O assistente deverá permitir perguntas de acompanhamento relacionadas aos jogos comparados durante a conversa ativa.
- Quando determinada informação não estiver disponível, o assistente deverá evitar apresentar conclusões que dependam de dados desconhecidos.
- As comparações serão apresentadas por meio da conversa, sem a necessidade de uma interface específica de comparação.

#### RF-16 - Tratamento de Limitações e Falhas

**Descrição:** O sistema deverá informar adequadamente os usuários quando não for possível atender a uma solicitação de recomendação ou comparação.

**Critérios de aceitação:**

- Quando não existirem jogos compatíveis com os critérios informados, o assistente deverá comunicar a ausência de resultados.
- Quando o usuário solicitar informações sobre jogos não cadastrados, o assistente deverá informar que esses títulos não estão disponíveis no catálogo.
- Quando as informações disponíveis forem insuficientes para responder adequadamente, o assistente deverá comunicar essa limitação.
- Caso ocorra uma falha na comunicação com o serviço de inteligência artificial, a aplicação deverá apresentar uma mensagem apropriada.
- Falhas no processamento das solicitações não deverão comprometer a utilização das funcionalidades públicas do catálogo.

## 2. Requisitos Não Funcionais

Os requisitos não funcionais estabelecem as características de qualidade e as condições técnicas que deverão ser atendidas durante o desenvolvimento e a utilização do Next Turn.

Cada requisito será identificado pelo prefixo `RNF`, seguido de um número sequencial, e acompanhado de critérios que permitirão verificar seu cumprimento.

### RNF-01 - Usabilidade e Responsividade

**Descrição:** A aplicação deverá oferecer uma interface organizada, intuitiva e adaptável a diferentes tamanhos de tela, considerando principalmente as necessidades de jogadores iniciantes.

**Critérios de aceitação:**

- As principais funcionalidades deverão estar acessíveis em dispositivos móveis e computadores.
- A interface deverá se adaptar aos diferentes tamanhos de tela, sem prejudicar a visualização das informações ou a utilização dos recursos.
- Os elementos de navegação e interação deverão apresentar identificação clara.
- Mensagens de erro, ausência de resultados e informações desconhecidas deverão ser apresentadas de maneira compreensível.

### RNF-02 - Segurança e Proteção de Dados

**Descrição:** A aplicação deverá adotar mecanismos de segurança para proteger as credenciais dos usuários, os dados armazenados e o acesso às funcionalidades restritas.

**Critérios de aceitação:**

- As senhas deverão ser armazenadas utilizando algoritmos adequados de hash, sem armazenamento em texto simples.
- Credenciais e chaves de API não deverão ser expostas no frontend ou armazenadas diretamente no código-fonte.
- Os endpoints protegidos deverão verificar a autenticação das requisições.
- A comunicação com os serviços publicados deverá utilizar HTTPS.
- Mensagens de erro não deverão expor senhas, tokens ou outras informações sensíveis.

### RNF-03 - Confiabilidade e Tratamento de Falhas

**Descrição:** A aplicação deverá tratar falhas de maneira adequada, evitando que problemas em determinados serviços comprometam desnecessariamente as demais funcionalidades.

**Critérios de aceitação:**

- Falhas de comunicação com o backend deverão ser informadas ao usuário por meio de mensagens apropriadas.
- Falhas na integração com o Gemini não deverão impedir a utilização das funcionalidades públicas do catálogo.
- Requisições inválidas deverão receber respostas de erro apropriadas.
- A aplicação deverá distinguir situações de ausência de resultados de falhas no processamento das solicitações.

### RNF-04 - Controle de Utilização da Inteligência Artificial

**Descrição:** A integração com o Gemini deverá possuir mecanismos básicos de controle de utilização, buscando evitar o consumo excessivo dos recursos disponíveis.

**Critérios de aceitação:**

- As solicitações ao Gemini deverão ser realizadas exclusivamente pelo backend.
- A aplicação deverá limitar a quantidade de solicitações ao assistente por usuário autenticado durante um determinado período.
- Os limites de utilização deverão ser configuráveis.
- Quando o limite estabelecido for atingido, o sistema deverá impedir temporariamente novas solicitações ao assistente e informar o usuário.
- Quando o Gemini recusar uma solicitação por limitações de utilização ou indisponibilidade, a aplicação deverá apresentar uma mensagem apropriada.
- As limitações do assistente não deverão impedir a utilização das demais funcionalidades públicas.

### RNF-05 - Organização e Manutenibilidade do Código

**Descrição:** O projeto deverá possuir uma organização que facilite a compreensão, manutenção e evolução da aplicação.

**Critérios de aceitação:**

- O código deverá apresentar separação clara entre frontend, backend, regras de negócio e acesso aos dados.
- A organização do projeto deverá permitir identificar as responsabilidades dos principais componentes.
- O repositório deverá conter documentação sobre a arquitetura e as instruções necessárias para executar a aplicação.
- O desenvolvimento deverá utilizar Git e GitHub, seguindo as convenções de versionamento estabelecidas pela equipe.

### RNF-06 - Testabilidade e Integração Contínua

**Descrição:** A aplicação deverá possuir mecanismos que permitam verificar automaticamente os principais comportamentos implementados.

**Critérios de aceitação:**

- O backend deverá possuir testes automatizados para suas principais funcionalidades.
- Os testes deverão contemplar cenários válidos e inválidos, incluindo situações de erro.
- O projeto deverá utilizar GitHub Actions para executar automaticamente as verificações e os testes definidos pela equipe.
- Falhas nas verificações automatizadas deverão ser identificadas durante a execução do workflow.

### RNF-07 - Execução e Publicação

**Descrição:** O projeto deverá disponibilizar configurações e instruções que permitam executar a aplicação em ambiente de desenvolvimento e disponibilizar uma versão funcional para demonstração.

**Critérios de aceitação:**

- O projeto deverá utilizar Docker e Docker Compose para facilitar a execução dos serviços necessários ao desenvolvimento.
- As configurações específicas de ambiente e as credenciais deverão ser gerenciadas sem exposição de informações sensíveis no repositório.
- O repositório deverá conter instruções para configurar e executar a aplicação localmente.
- A aplicação deverá possuir uma versão publicada e acessível para demonstração até a data de entrega do projeto.

## 3. Regras de Negócio

As regras de negócio estabelecem as condições que deverão orientar o funcionamento do Next Turn, especialmente na interpretação das características dos jogos, na aplicação dos filtros e na elaboração de recomendações e comparações pelo assistente de inteligência artificial.

Cada regra será identificada pelo prefixo `RN`, seguido de um número sequencial.

### 3.1. Compatibilidade por Quantidade de Jogadores

#### RN-01 - Verificação da Quantidade de Jogadores

Um jogo será considerado compatível com a quantidade de participantes informada pelo usuário quando esse valor estiver dentro do intervalo de jogadores permitido, incluindo os limites mínimo e máximo.

#### RN-02 - Tratamento de Limites Desconhecidos

Quando apenas um dos limites de jogadores estiver disponível, o sistema deverá considerar o outro limite como aberto exclusivamente para fins de filtragem.

Dessa forma:

- Quando apenas a quantidade mínima for conhecida, serão aceitas quantidades iguais ou superiores a esse valor.
- Quando apenas a quantidade máxima for conhecida, serão aceitas quantidades positivas iguais ou inferiores a esse valor.
- Quando ambos os limites forem desconhecidos, o jogo não será incluído nos resultados enquanto o filtro de jogadores estiver ativo.

A ausência de um limite não deverá ser apresentada como confirmação de que o jogo aceita uma quantidade ilimitada de participantes.

### 3.2. Compatibilidade por Duração

#### RN-03 - Verificação dos Limites de Duração

A compatibilidade de um jogo com os filtros de duração será determinada pelos seguintes critérios:

- Quando o usuário informar uma duração mínima desejada, a duração mínima estimada do jogo deverá ser igual ou superior ao valor informado.
- Quando o usuário informar uma duração máxima desejada, a duração máxima estimada do jogo deverá ser menor ou igual ao valor informado.
- Quando ambos os filtros estiverem ativos, as duas condições deverão ser atendidas simultaneamente.

#### RN-04 - Tratamento de Durações Incompletas

Quando a fonte disponibilizar apenas uma estimativa única de duração, esse valor será utilizado como referência para verificar a compatibilidade com os limites informados pelo usuário.

Uma estimativa única deverá permanecer identificada como tal, sem a criação artificial de um intervalo.

Quando as informações disponíveis não forem suficientes para avaliar um dos limites solicitados, o jogo não deverá ser incluído nos resultados desse filtro.

### 3.3. Aplicação dos Critérios de Busca e Filtragem

#### RN-05 - Combinação dos Critérios

Os critérios de busca e filtragem serão combinados por meio de uma relação lógica **E (AND)**.

Assim, quando múltiplos critérios estiverem ativos, um jogo deverá atender simultaneamente a todos eles para aparecer nos resultados.

Critérios não informados pelo usuário não deverão restringir os resultados.

#### RN-06 - Validação dos Critérios Informados

Os valores utilizados nos filtros deverão respeitar as seguintes condições:

- A quantidade de jogadores deverá ser um número inteiro positivo.
- As durações mínima e máxima deverão ser números inteiros positivos, expressos em minutos.
- Quando os filtros de duração mínima e máxima forem utilizados simultaneamente, o valor mínimo não poderá ser superior ao máximo.

Valores inválidos deverão ser rejeitados, permitindo que o usuário corrija as informações.

#### RN-07 - Consistência das Informações dos Jogos

Os dados cadastrados deverão respeitar as seguintes condições:

- Quando conhecidos, os limites mínimo e máximo de jogadores deverão ser números inteiros positivos, e o mínimo não poderá ser superior ao máximo.
- Quando conhecidos, os valores de duração deverão ser números inteiros positivos, expressos em minutos. Quando ambos os limites forem informados, o mínimo não poderá ser superior ao máximo.
- Informações desconhecidas não deverão ser substituídas por valores presumidos.
- As características cadastradas deverão corresponder à edição do jogo utilizada como referência, sem incorporar automaticamente informações de expansões.

### 3.4. Recomendações e Comparações com Inteligência Artificial

#### RN-08 - Utilização dos Dados do Catálogo

O assistente deverá utilizar informações recuperadas do catálogo para fundamentar suas recomendações e comparações.

As recomendações deverão se limitar aos títulos cadastrados, respeitando as restrições objetivas aplicáveis à solicitação.

Informações desconhecidas não deverão ser apresentadas como fatos confirmados.

#### RN-09 - Interpretação dos Critérios da Conversa

Os filtros selecionados no catálogo deverão ser considerados inicialmente pelo assistente.

Quando o usuário solicitar uma alteração nos critérios durante a conversa, os novos valores deverão prevalecer sobre os anteriores e permanecer válidos durante a conversa ativa, até que sejam novamente alterados. Os demais critérios aplicáveis deverão ser preservados.

As alterações realizadas no contexto da conversa não deverão modificar automaticamente os filtros exibidos na interface do catálogo.

Quando a solicitação for ambígua e não houver informações suficientes para interpretá-la adequadamente, o assistente poderá solicitar esclarecimentos.

#### RN-10 - Contexto e Comparação de Jogos

O assistente deverá considerar o contexto da conversa ativa para interpretar perguntas de acompanhamento e referências a jogos mencionados anteriormente.

Comparações explícitas entre títulos cadastrados poderão ser realizadas mesmo quando algum deles não atender aos filtros ativos, desde que essa incompatibilidade seja esclarecida quando relevante.

O contexto da conversa não precisará ser armazenado permanentemente.

#### RN-11 - Ausência de Informações ou Resultados

Quando não existirem jogos compatíveis com os critérios solicitados, o assistente deverá informar essa limitação ao usuário.

Quando uma solicitação depender de informações ausentes ou não verificadas, o assistente deverá reconhecer essa condição, evitando apresentar respostas que dependam de dados presumidos.