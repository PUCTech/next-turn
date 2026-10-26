# Next Turn - Fontes e Tratamento de Dados

## 1. Objetivo

Este documento estabelece as diretrizes para a obtenção, verificação e utilização dos dados que serão apresentados no catálogo de jogos do Next Turn.

O objetivo é garantir que as informações disponibilizadas aos usuários sejam confiáveis, consistentes e provenientes de fontes identificáveis, além de respeitar as condições de utilização dos conteúdos de terceiros.

Essas diretrizes também orientarão a organização dos dados utilizados pelo assistente de inteligência artificial, contribuindo para que suas recomendações e comparações sejam fundamentadas nas informações disponíveis no catálogo.

## 2. Estratégia de Obtenção dos Dados

Para o MVP, será adotada uma estratégia de coleta manual, priorizando informações disponibilizadas nos sites oficiais das editoras e fabricantes dos jogos.

O catálogo inicial será composto por uma seleção de jogos comerciais de tabuleiro e cartas, buscando representar diferentes características e experiências de jogo.

A seleção buscará combinar títulos populares e menos conhecidos, considerando principalmente:

- Diferentes quantidades de jogadores;
- Diferentes durações de partida;
- Variedade de estilos e dinâmicas de jogo;
- Variedade de níveis de complexidade, incluindo jogos fáceis de aprender para iniciantes;
- Disponibilidade de informações confiáveis.

A primeira versão não dependerá de integrações automáticas com APIs externas de jogos.

Posteriormente, a utilização de fontes externas poderá ser reavaliada conforme a necessidade de expansão e manutenção do catálogo.

## 3. Fontes de Informação

As páginas oficiais das editoras e fabricantes serão utilizadas como fontes prioritárias para verificar as características dos jogos.

Outras fontes poderão ser consultadas quando necessário, desde que sua confiabilidade e suas condições de utilização sejam avaliadas.

Para cada jogo cadastrado, deverão ser registradas as fontes utilizadas, permitindo verificar a origem das informações e realizar atualizações posteriores.

Quando forem encontradas informações divergentes, a equipe deverá investigar as possíveis causas, considerando diferenças entre edições, versões ou expansões.

As informações não deverão ser preenchidas com valores presumidos apenas para completar os registros.

## 4. Informações do Catálogo

Inicialmente, pretende-se reunir os seguintes atributos para cada jogo:

| Atributo | Descrição |
|---|---|
| Nome | Nome do jogo. |
| Tipo | Classificação principal como jogo de tabuleiro ou cartas. |
| Editora | Empresa responsável pela publicação da edição consultada. |
| Jogadores mínimos | Quantidade mínima de participantes. |
| Jogadores máximos | Quantidade máxima de participantes. |
| Duração mínima | Menor duração estimada. |
| Duração máxima | Maior duração estimada. |
| Descrição | Apresentação resumida do jogo. |
| Como jogar | Explicação básica de seu funcionamento. |
| Imagem | Representação visual do jogo, quando houver material autorizado. |
| Fontes | Referências utilizadas para verificar as informações. |

Essa relação representa o conjunto inicial de informações consideradas relevantes para o MVP, não constituindo a definição definitiva dos atributos do banco de dados.

A obrigatoriedade, os tipos e as restrições de cada atributo serão estabelecidos durante a modelagem de dados.

### 4.1. Dados Desconhecidos ou Incompletos

O catálogo poderá conter atributos cujos valores não tenham sido confirmados.

Nesses casos, a ausência de informação deverá ser representada adequadamente, sem a utilização de valores fictícios.

No banco de dados, atributos que permitirem informações desconhecidas poderão utilizar `NULL`.

Para os intervalos de jogadores e duração, deverão ser respeitadas as seguintes condições:

- Valores mínimos não poderão ser superiores aos respectivos valores máximos, quando ambos forem conhecidos.
- Informações desconhecidas não deverão ser substituídas por zero.
- Quando uma fonte apresentar apenas uma duração estimada, essa informação deverá ser preservada sem a criação artificial de um intervalo.
- Informações relacionadas a expansões não deverão ser confundidas com as características da edição cadastrada.

A representação definitiva desses casos será estabelecida durante a modelagem do banco de dados.

## 5. Descrições e Resumos das Regras

As descrições e os resumos de como jogar serão elaborados pela própria equipe, com base nas características verificadas nas fontes consultadas.

Os textos deverão utilizar linguagem clara e acessível, considerando o público prioritário do Next Turn: jogadores casuais e iniciantes.

A elaboração desses conteúdos deverá priorizar a compreensão da dinâmica geral dos jogos, evitando descrições excessivamente técnicas.

Não serão reproduzidos integralmente textos promocionais ou manuais protegidos de terceiros sem autorização adequada.

Quando disponíveis, poderão ser incluídos links para os manuais oficiais, permitindo que os usuários consultem informações mais detalhadas diretamente nas fontes originais.

## 6. Obtenção e Utilização de Imagens

As imagens utilizadas no catálogo serão pesquisadas inicialmente por meio do Google Imagens, com atenção às informações de licenciamento e aos direitos de utilização.

A disponibilidade pública de uma imagem não será considerada, isoladamente, autorização para sua reprodução.

Antes de incorporar uma imagem ao Next Turn, deverão ser verificados:

- A página de origem do arquivo;
- A identificação do autor ou titular dos direitos, quando disponível;
- A licença ou autorização aplicável;
- As condições de atribuição e reutilização;
- Eventuais direitos de terceiros sobre elementos representados na imagem.

Imagens com licenças Creative Commons poderão ser consideradas, desde que suas condições sejam compatíveis com a utilização pretendida.

A presença de marcas-d'água não será considerada autorização para reutilização.

Caso não seja encontrada uma imagem cuja utilização possa ser justificada adequadamente, poderão ser utilizados elementos visuais temporários ou alternativas produzidas pela equipe.

As informações referentes às licenças e aos créditos necessários deverão ser preservadas.

## 7. Validação e Consistência dos Dados

Antes de serem incorporadas ao catálogo, as informações coletadas deverão passar por uma verificação básica.

Essa verificação incluirá:

- Conferência das características com as fontes consultadas;
- Identificação da edição utilizada como referência;
- Consistência dos valores numéricos;
- Revisão das descrições e dos resumos;
- Verificação das condições de utilização das imagens;
- Registro das fontes correspondentes.

No caso de atributos desconhecidos, a aplicação deverá evitar apresentar informações incompletas como se fossem confirmadas.

Jogos cuja duração máxima seja desconhecida, por exemplo, não deverão ser apresentados como comprovadamente compatíveis com um filtro de duração máxima.

As regras específicas de filtragem e validação serão detalhadas na documentação de requisitos.

## 8. Utilização dos Dados pela Inteligência Artificial

O assistente de inteligência artificial utilizará informações recuperadas do catálogo para fundamentar suas recomendações e comparações.

Para isso, o backend será responsável por recuperar os dados relevantes e fornecê-los ao Gemini como contexto, seguindo a abordagem inicial de *Retrieval-Augmented Generation* (RAG) definida para o MVP.

A integração deverá considerar os seguintes princípios:

- Priorizar informações verificadas e disponíveis no catálogo;
- Não apresentar informações desconhecidas como fatos confirmados;
- Respeitar as restrições objetivas informadas pelo usuário;
- Não recomendar títulos inexistentes no catálogo;
- Informar quando não houver jogos compatíveis com os critérios solicitados.

O mecanismo específico de recuperação e preparação dos dados será definido na documentação de arquitetura e nas especificações do assistente.

## 9. Manutenção e Evolução do Catálogo

Durante o desenvolvimento do MVP, os dados serão organizados de maneira a permitir sua inserção e atualização no banco de dados.

Poderá ser utilizado um processo de importação inicial (*database seeding*) para cadastrar os jogos selecionados.

As fontes deverão permanecer registradas para facilitar verificações e futuras atualizações.

Em versões posteriores, a equipe poderá avaliar a integração com bases externas e mecanismos automatizados de atualização, considerando a viabilidade técnica, os custos e as condições de utilização dos dados.

A estratégia inicial de coleta manual será mantida enquanto atender às necessidades do MVP.