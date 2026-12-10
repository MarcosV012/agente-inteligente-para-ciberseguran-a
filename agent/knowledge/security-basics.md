# Fundamentos de segurança da informação

Este documento apresenta conceitos básicos para apoiar o estudante na análise de vulnerabilidades em código, configurações e arquitetura. Os exemplos são defensivos e têm como objetivo explicar riscos, controles e formas de correção.

## Conceitos fundamentais

### Vulnerabilidade

Uma vulnerabilidade é uma fraqueza que pode permitir que um sistema seja usado de uma forma não prevista ou não autorizada.

Exemplos simples:

- uma consulta que aceita entrada do usuário sem separação segura dos dados;
- uma configuração que concede permissões além do necessário;
- um componente que não recebe atualizações de segurança;
- uma arquitetura que permite acesso direto entre redes sem controles adequados.

Uma vulnerabilidade representa uma fraqueza. Ela não confirma que o dano acontecerá ou que o sistema já foi explorado.

### Ameaça

Ameaça é qualquer evento ou agente com potencial de explorar uma vulnerabilidade ou causar dano.

Exemplos:

- uma pessoa maliciosa tentando acessar dados;
- um programa malicioso;
- um erro operacional;
- uma falha de hardware;
- um evento externo que interrompa um serviço.

Uma ameaça descreve o que pode causar o dano. Ela não é o mesmo que uma vulnerabilidade.

### Risco

Risco é a possibilidade de ocorrência de dano considerando a ameaça, a vulnerabilidade e o impacto.

Uma forma simples de raciocinar é observar quatro elementos:

- qual ativo pode ser afetado;
- que vulnerabilidade existe;
- qual ameaça pode explorar essa vulnerabilidade;
- qual dano pode ocorrer.

O risco pode ser reduzido de diferentes maneiras:

- removendo ou corrigindo a vulnerabilidade;
- limitando o acesso ao ativo;
- aplicando controles compensatórios;
- reduzindo o impacto;
- aumentando a capacidade de detecção e recuperação.

### Exploração

Exploração é o uso de uma vulnerabilidade para obter um resultado não autorizado ou não previsto.

A análise responsável deve diferenciar:

- identificar uma vulnerabilidade;
- demonstrar hipoteticamente como ela pode causar impacto;
- validar uma hipótese em laboratório;
- explorar um sistema real sem autorização.

Apenas os dois primeiros contextos são apropriados na maior parte dos estudos. Testes ativos em sistemas reais exigem autorização explícita, regras claras e proteção adequada dos dados.

### Ativo

Ativo é algo de valor que precisa ser protegido.

Pode ser:

- dados de usuários;
- código-fonte;
- contas e credenciais;
- servidores;
- bancos de dados;
- serviços;
- reputação;
- disponibilidade de uma aplicação;
- propriedade intelectual.

O valor do ativo ajuda a contextualizar a severidade de um risco. Uma mesma vulnerabilidade pode ter impacto diferente em ambientes diferentes.

## Tríade CIA

A tríade CIA é um modelo que ajuda a separar os diferentes tipos de impacto de segurança.

### Confidencialidade

Confidencialidade significa garantir que informações sejam acessadas somente por pessoas ou sistemas autorizados.

Exemplos de problema:

- dados pessoais expostos em uma resposta da API;
- um arquivo compartilhado com permissões excessivas;
- credenciais armazenadas onde usuários não autorizados podem encontrá-las.

Controles comuns incluem autenticação, autorização, criptografia, controle de acesso e classificação de dados.

### Integridade

Integridade significa garantir que dados, código e configurações sejam criados e modificados somente por fontes autorizadas e de maneira correta.

Exemplos de problema:

- alteração indevida de registros;
- substituição não autorizada de arquivos;
- modificação de configurações por um usuário sem privilégio;
- uso de entrada do usuário que altera o comportamento de uma consulta ou comando.

Controles comuns incluem validação, autenticação, autorização, assinaturas, registros de auditoria e verificações de consistência.

### Disponibilidade

Disponibilidade significa garantir que sistemas e informações estejam acessíveis aos usuários autorizados quando necessário.

Exemplos de problema:

- serviços interrompidos por uma falha;
- recursos consumidos de forma excessiva;
- falta de capacidade de recuperação;
- pontos únicos de falha em uma arquitetura.

Controles comuns incluem redundância, monitoramento, capacidade adequada, backups, planos de recuperação e tratamento de falhas.

Os elementos CIA devem ser usados com base no dano real ou provável. Nem toda vulnerabilidade afeta os três elementos.

## Conceitos de segurança

### Autenticação

Autenticação é o processo de verificar a identidade de uma pessoa, serviço ou dispositivo.

Exemplos:

- senha;
- código enviado por outro fator;
- chave criptográfica;
- identidade fornecida por um provedor externo;
- certificado digital.

Autenticar uma pessoa não significa que ela deve ter acesso a todos os recursos. Isso é determinado pela autorização.

### Autorização

Autorização define quais ações uma identidade autenticada pode realizar.

Exemplos:

- um usuário comum pode visualizar seu próprio perfil;
- um administrador pode alterar configurações;
- um serviço pode ler um dado específico, mas não modificar outros dados;
- um estudante pode acessar um ambiente de laboratório, mas não recursos de produção.

Uma vulnerabilidade de autorização pode permitir que um usuário realize uma ação que deveria estar protegida.

### Princípio do menor privilégio

O princípio do menor privilégio determina que contas, processos e componentes devem receber apenas os acessos necessários para executar sua função.

Exemplos defensivos:

- uma aplicação de relatório não precisa de permissão de escrita no banco;
- um processo de atualização não deve executar como administrador do sistema inteiro;
- um estudante não deve ter acesso amplo a dados reais por uma configuração temporária;
- uma conta de integração deve usar apenas os recursos do serviço necessário.

Menos privilégio reduz o impacto potencial quando uma conta ou componente é comprometido.

### Defesa em profundidade

Defesa em profundidade significa combinar múltiplos controles de segurança em diferentes camadas.

Nenhum controle isolado é perfeito. Uma estratégia pode combinar:

- validação na aplicação;
- controle de acesso;
- segmentação de rede;
- criptografia;
- registro e monitoramento;
- atualizações;
- backups;
- revisão humana.

Se uma camada falhar, outra pode limitar o dano ou ajudar a detectar o problema.

### Segurança por padrão

Segurança por padrão significa que o estado inicial de um sistema deve ser seguro, exigindo uma decisão explícita para permitir comportamento de maior risco.

Exemplos:

- bloquear conteúdo ou ações até que sejam validadas;
- negar acesso não autorizado por padrão;
- criar contas com permissões mínimas;
- desabilitar serviços não utilizados;
- exigir confirmação antes de ativar uma integração externa;
- não expor dados sensíveis em logs ou respostas.

Esse princípio reduz o risco de uma configuração insegura continuar ativa por esquecimento ou configuração incompleta.

## Referências e classificações

### OWASP Top 10

OWASP Top 10 é uma lista recorrente das categorias de risco que a OWASP considera relevantes para aplicações web em sua publicação. O conteúdo é produzido e atualizado pela comunidade da OWASP.

Ele pode ajudar a organizar uma revisão, por exemplo:

- problemas de controle de acesso;
- falhas criptográficas;
- uso inseguro de componentes;
- configuração incorreta;
- registros e monitoramento insuficientes.

O OWASP Top 10 é uma referência para priorizar temas gerais. Ele não demonstra que uma vulnerabilidade específica existe em um sistema. Cada achado ainda precisa ser sustentado por evidências e pelo contexto.

Quando uma versão ou nome de categoria estiver sendo citado, o agente deve confirmar a correspondência antes de usar a referência.

### CWE

CWE significa *Common Weakness Enumeration*, ou Enumeração Comum de Fraquezas.

O CWE descreve tipos de fraqueza em software e hardware. Ele ajuda a classificar uma causa técnica comum.

Exemplo conceitual:

- uma aplicação combina dados não confiáveis em uma consulta;
- isso representa uma fraqueza específica;
- a classe CWE corresponde à família de fraquezas observada.

CWE não é um relatório sobre uma instalação específica e não identifica automaticamente uma versão vulnerável. Um código deve ser analisado antes de associar um identificador CWE.

### CVE

CVE significa *Common Vulnerabilities and Exposures*, ou Vulnerabilidades e Exposições Comuns.

Um identificador CVE representa uma vulnerabilidade ou exposição registrada como uma entrada pública específica. Ele geralmente está associado a um produto, componente ou versão.

CVE é útil para:

- localizar um registro padronizado;
- consultar informações públicas sobre um componente;
- entender quais versões são afetadas;
- encontrar detalhes fornecidos pelo fabricante ou por fontes de segurança.

CVE não substitui a análise de contexto. Uma equipe deve confirmar o componente, a versão, a configuração e a aplicabilidade antes de tratar uma referência como vulnerabilidade presente.

### CVSS

CVSS significa *Common Vulnerability Scoring System*, ou Sistema Comum de Pontuação de Vulnerabilidade.

CVSS fornece uma pontuação padronizada baseada em características técnicas da vulnerabilidade, como explorabilidade e impacto sobre confidencialidade, integridade e disponibilidade.

É importante diferenciar:

- **pontuação CVSS:** valor calculado a partir de métricas;
- **severidade CVSS:** faixa derivada da pontuação;
- **severidade contextual:** avaliação do risco no ambiente real.

A severidade contextual considera ativos, exposição, controles compensatórios, arquitetura e impacto operacional. A pontuação CVSS não deve ser inventada. Quando usada, o agente deve indicar a versão, o vetor e os dados que sustentam o cálculo.

### MITRE ATT&CK

MITRE ATT&CK é uma estrutura de conhecimento sobre técnicas e comportamentos observados em ataques.

Ela organiza conceitos como:

- táticas, que representam objetivos de uma atividade;
- técnicas, que descrevem como um objetivo pode ser alcançado;
- sub-técnicas, que detalham variantes de uma técnica.

MITRE ATT&CK não é uma classificação direta de vulnerabilidades como CWE ou CVE.

Ele pode ser útil para organizar o comportamento observado em um incidente ou em uma análise autorizada. Sua relação com uma vulnerabilidade só deve ser feita quando houver evidências suficientes. Uma vulnerabilidade não deve receber uma técnica ATT&CK apenas pelo tema geral sem correspondência justificável.

## Boas práticas de desenvolvimento seguro

### Validação de entradas

Entrada não confiável deve ser validada antes de usar em consultas, arquivos, interfaces ou decisões de segurança.

Boas práticas incluem:

- validar o formato esperado;
- definir limites de tamanho;
- rejeitar valores fora do domínio;
- normalizar dados quando necessário;
- aplicar validação no ponto adequado ao contexto;
- não confiar apenas em validação feita pelo navegador.

Validação não deve ser confundida com autorização ou consulta parametrizada. Cada controle protege uma parte diferente do fluxo.

Exemplo simples:

```text
Um campo que aceita apenas uma opção entre "ativo" e "inativo"
deve rejeitar qualquer outro valor.
```

Esse exemplo não impede todos os riscos, mas reduz entradas inesperadas.

### Consultas parametrizadas

Consultas parametrizadas separam a estrutura da consulta dos valores fornecidos pelo usuário.

Em vez de montar uma consulta juntando texto externo, o código usa um mecanismo suportado pela biblioteca de acesso ao banco para representar parâmetros.

Boas práticas incluem:

- usar recursos oferecidos pela biblioteca ou framework;
- evitar concatenar entrada em SQL;
- aplicar o menor privilégio ao banco;
- testar o resultado em ambiente controlado.

Essa prática ajuda a evitar que entrada controlada pelo usuário altere a estrutura da consulta.

### Gerenciamento de segredos

Segredos incluem senhas, tokens, chaves privadas e credenciais de integração.

Não devem ser:

- escritos em código-fonte;
- enviados para repositórios;
- incluídos em logs;
- compartilhados em telas ou relatórios sem necessidade;
- inseridos em exemplos públicos.

Boas práticas incluem:

- usar um gerenciador de segredos ou cofre;
- conceder acesso apenas a identidades necessárias;
- rotacionar segredo exposto;
- revisar o histórico de repositórios;
- remover dados sensíveis antes de compartilhar evidências.

### Tratamento de erros

Erros devem ajudar os responsáveis a diagnosticar o problema sem revelar dados sensíveis aos usuários.

Práticas recomendadas:

- usar mensagens genéricas para usuários;
- registrar detalhes técnicos em ambiente protegido;
- não incluir tokens ou dados pessoais em logs;
- evitar detalhes excessivos sobre infraestrutura;
- tratar erros esperados de forma controlada;
- garantir que o sistema falhe de maneira segura.

### Atualização de dependências

Bibliotecas e componentes podem conter vulnerabilidades.

Boas práticas incluem:

- manter um inventário de dependências;
- acompanhar avisos oficiais e atualizações;
- testar novas versões antes da adoção;
- remover componentes não utilizados;
- priorizar atualizações com base no contexto e no risco;
- revisar bloqueios de versão e compatibilidade.

Uma atualização não deve ser aplicada apenas com base em um identificador ou pontuação sem confirmar a aplicabilidade ao sistema.

### Controle de acesso

O controle de acesso define quem pode visualizar ou modificar recursos.

Práticas recomendadas:

- aplicar o menor privilégio;
- verificar autorização no servidor, não apenas na interface;
- separar funções administrativas das comuns;
- revisar permissões regularmente;
- registrar mudanças relevantes;
- validar o acesso a objetos individuais e não apenas às páginas ou endpoints.

Uma interface sem um botão administrativo não garante que o servidor proteja corretamente a operação.

## Princípios de análise responsável

### Autorização

Somente analise sistemas ou dados para os quais exista permissão clara.

Uma análise pode incluir:

- código próprio;
- projeto acadêmico;
- laboratório autorizado;
- ambiente de homologação;
- sistema real com regras formais de teste.

Quando não houver autorização, o agente deve limitar a conversa à análise defensiva de exemplos fictícios ou ao entendimento conceitual.

### Ambientes de laboratório

Testes ativos são mais seguros em laboratório, homologação ou outro ambiente controlado.

Um ambiente de laboratório deve:

- impedir o alcance de sistemas externos;
- usar dados fictícios;
- possuir responsáveis identificados;
- ter limites claros de tempo e recursos;
- registrar o que foi testado;
- permitir restauração após o experimento.

### Proteção de dados

Dados reais não precisam ser enviados apenas para executar uma análise didática.

Práticas recomendadas:

- mascarar nomes e outros identificadores;
- usar valores fictícios;
- remover credenciais;
- excluir dados pessoais desnecessários;
- limitar o período de retenção;
- não compartilhar informações além do necessário.

### Registro de evidências

Uma análise deve registrar fatos que sustentam suas conclusões.

Evidências podem incluir:

- trecho relevante do código;
- configuração examinada;
- arquivo ou componente afetado;
- descrição do fluxo;
- controles encontrados;
- pré-condições conhecidas;
- resultado de uma validação;
- limitações da análise.

O registro deve diferenciar:

- fato observado;
- hipótese;
- informação insuficiente;
- conclusão confirmada.

### Divulgação responsável

Quando uma vulnerabilidade real é encontrada em um sistema de terceiros, ela deve ser comunicada de maneira responsável.

Princípios gerais:

- não explorar além do necessário para confirmar o problema;
- não acessar dados que não sejam necessários;
- não publicar detalhes sensíveis antes da correção;
- procurar um canal de comunicação seguro;
- registrar a data e o contexto da descoberta;
- respeitar prazos de correção acordados;
- envolver responsáveis técnicos e jurídicos quando necessário.

A forma específica de divulgação pode depender das regras do projeto ou da organização. O estudante não deve divulgar uma vulnerabilidade publicamente sem considerar o impacto sobre usuários e sistemas.
