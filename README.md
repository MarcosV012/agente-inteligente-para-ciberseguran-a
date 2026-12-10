# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Investiga riscos com base em evidências e prioriza correções defensivas | "Analise este código e me ajude a entender os riscos." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 🛡️ Especialização em AppSec

Nesta evolução, o DIO Agent também atua como mentor de **Segurança de Aplicações (AppSec)**. Escolhi essa especialização para ajudar estudantes a reconhecer riscos no código e aprender a corrigi-los com responsabilidade — sem transformar a análise em instruções para atacar sistemas.

A análise começa pelo contexto e pelas evidências. O agente diferencia achados confirmados de hipóteses, considera impacto e probabilidade, explica os limites da avaliação e prioriza correções que removem a causa do problema. Quando falta contexto, ele faz perguntas objetivas, uma por vez.

### O que mudou

- **Criado — [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md):** define o fluxo de análise, as perguntas de contexto, os critérios para avaliar riscos e o formato dos achados.
- **Criado — [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md):** reúne fundamentos de segurança, tríade CIA, referências técnicas e práticas defensivas para apoiar explicações e análises.
- **Alterado — [agent/persona.md](agent/persona.md):** posiciona o agente como mentor de AppSec, mantendo o tom didático e reforçando rigor, responsabilidade e honestidade sobre incertezas.
- **Alterado — [AGENTS.md](AGENTS.md):** registra a nova skill e o conhecimento de segurança, além dos limites de atuação defensiva.
- **Criado — [app.py](app.py):** exemplo local de consulta parametrizada em SQLite, com dados fictícios, para estudar a correção de SQL injection.

### Como abrir e experimentar

1. Abra a pasta deste projeto — a que contém `AGENTS.md` — em um harness compatível com instruções `AGENTS.md`, como Claude Code, Codex ou OpenCode. No Claude Code, o [CLAUDE.md](CLAUDE.md) aponta para as instruções compartilhadas.
2. Peça ao agente: **“Quero aprender a analisar o app.py deste projeto. Faça uma revisão estática, explique as evidências e me conduza à correção. Antes de concluir, pergunte o contexto que ainda faltar, uma pergunta por vez.”**
3. Para mostrar a coleta de contexto, responda às perguntas com o escopo real: é um exercício local, com dados fictícios, sem alvo externo. Peça que explique o risco de concatenar entrada em SQL e como a consulta parametrizada em `app.py` evita essa causa.
4. Para executar o exemplo no terminal, use `python app.py`. Ele usa somente a biblioteca padrão do Python, banco em memória e registros fictícios; não inicia servidor nem acessa sistemas externos.

**Análise da correção:** a versão vulnerável concatenava a entrada do usuário à consulta SQL, permitindo que a entrada alterasse sua estrutura (injeção SQL, associada à CWE-89). Em [app.py](app.py), a consulta agora usa `?` e passa `username` separadamente ao SQLite; assim, o valor é tratado como dado, não como parte do comando. Em uma aplicação real, o impacto dependeria dos dados, das permissões e da exposição. Este exemplo local não permite atribuir severidade contextual ou pontuação CVSS.

> **Atenção:** o exemplo usa SQLite em memória e registros fictícios. Não o conecte a bancos reais nem o publique como serviço. Testes em outros sistemas exigem autorização explícita.

### Evidências para o portfólio

As capturas abaixo mostram o agente identificando o achado no laboratório e coletando contexto antes de propor ações:

**Revisão do laboratório e escolha do próximo passo**

![DIO Agent apresenta o achado de SQL injection e opções de acompanhamento](Prints/Print%201.png)

**Coleta gradual de contexto antes de propor um plano**

![DIO Agent explica uma abordagem segura e solicita o contexto inicial](Prints/Print%202.png)

As imagens são exemplos de conversas diferentes. Remova dados pessoais, caminhos privados e quaisquer segredos de futuras capturas antes de publicá-las.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           Conhecimentos sobre a DIO e fundamentos de segurança
├── app.py                   Exemplo local de consulta parametrizada em SQLite
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
