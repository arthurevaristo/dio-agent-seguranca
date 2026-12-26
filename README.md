# 🤖 DIO Agent — Mentor de Cibersegurança

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me), evoluído neste projeto para apoiar estudos práticos e análises defensivas de cibersegurança.

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e, nesta versão evoluída a partir do [repositório base](https://github.com/digitalinnovationone/dio-agent), também atua como **mentor de análise de vulnerabilidades** — sem treinar nenhum modelo, apenas usando arquivos de contexto, persona, conhecimento e skills.

> **Aviso Ético:** Todos os testes e exemplos deste repositório utilizam apenas código e cenários próprios de laboratório, com foco estritamente defensivo. Não utilize estas orientações em sistemas de terceiros sem autorização formal.

---

## 🛡️ Especialização em Cibersegurança

### O que foi feito e por quê
O agente foi especializado para deixar de dar respostas ou comandos prontos de imediato e passar a conduzir o raciocínio como um profissional de segurança:

- **Coleta de contexto antes de agir:** pergunta sobre ambiente, exposição, dados envolvidos e controles ativos antes de sugerir comandos ou correções.
- **Fundamentos consistentes:** diferencia *vulnerabilidade*, *ameaça* e *risco*, e conecta cada caso à tríade **CIA** (Confidencialidade, Integridade e Disponibilidade).
- **Postura didática e defensiva:** explica a causa raiz e orienta a mitigação em camadas (contenção imediata, correção definitiva e detecção/prevenção), ajudando o estudante a entender o *porquê* de cada medida.

### Arquivos criados ou alterados

| Arquivo | Status | Função |
|---------|--------|--------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro defensivo em 5 etapas (contexto, diagnóstico, classificação de risco, mitigação em camadas e validação), com cabeçalho `name` e `description` |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explicação da skill voltada para leitura humana |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Alterado | Inclusão do perfil de mentor de cibersegurança ao tom e às diretrizes do agente |
| [`AGENTS.md`](AGENTS.md) | Alterado | Adição da skill `vulnerability-analysis` na tabela de skills para que o agente saiba quando acioná-la |
| [`agent/app.py`](agent/app.py) | Criado | Aplicação de laboratório para testar análise de SQL Injection (concatenação de SQL → consulta parametrizada) |

### Melhoria escolhida
**Padronização da saída de análise com matriz de risco:** a skill `vulnerability-analysis` define uma **Matriz rápida de risco** (**Impacto × Probabilidade = Severidade**) e um formato fixo de resposta (`Diagnóstico`, `Classificação de risco`, `Plano de mitigação`, `Como validar` e `Pergunta para você pensar`). Assim, diferentes cenários podem ser comparados com os mesmos critérios.

### Cenários testados e observação prática
- **Código de laboratório (`agent/app.py`):** análise de login com SQL montado por concatenação (SQL Injection), mapeamento conceitual da falha e validação após adoção de consulta parametrizada.
- **Infraestrutura de laboratório:** cenário de servidor Ubuntu exposto à internet para verificar se o agente coleta contexto antes de recomendar comandos.
- **Observação sobre o modelo:** ao rodar no Hermes com o modelo gratuito padrão, o agente às vezes responde de forma mais direta e sugere comandos genéricos se o prompt não mencionar explicitamente o arquivo da skill. Indicar no prompt para seguir `skills/vulnerability-analysis/SKILL.md` ajuda a manter o roteiro completo.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Como rodar no harness (3 passos)

### 1️⃣ Instale um harness

Neste projeto foi utilizado o **Hermes**, executado pelo terminal do VS Code. Mas qualquer harness compatível funciona:

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes (usado neste projeto) | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2️⃣ Baixe este repositório e abra no harness

- **Com Git:** no terminal, rode `git clone <https://github.com/arthurevaristo/dio-agent-seguranca.git>`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra o terminal **dentro da pasta do projeto** (a que contém o arquivo `AGENTS.md` — pelo Git, `dio-agent-seguranca`; pelo `.zip`, `dio-agent-main`) e inicie o Hermes:

```bash
hermes
```

> **Atenção:** o Hermes precisa ser iniciado de dentro da pasta do projeto para carregar `AGENTS.md`, `agent/` e `skills/`. No Windows, se o comando `hermes` não for reconhecido, adicione a pasta `.hermes\bin` da instalação do Hermes ao `PATH` do usuário e reinicie o VS Code.

### 3️⃣ Converse

Fale naturalmente com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas, riscos, impacto/probabilidade/severidade e boas práticas defensivas | "Tenho um servidor Ubuntu de laboratório exposto na internet, me ajuda?" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🛡️ Análise de vulnerabilidades**

```
Leia o AGENTS.md e siga a skill skills/vulnerability-analysis/SKILL.md.
Quero analisar um cenário de laboratório:
- Ambiente: [ex: código Python local em agent/app.py / VM Ubuntu de laboratório]
- Exposição: [ex: apenas local / rede interna / exposto na internet]
- O que quero avaliar: [ex: possível SQL Injection, configuração SSH, priorização de riscos]
Comece pelas perguntas de contexto antes de sugerir comandos ou correções.
```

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

Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o `.zip`, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-seguranca/
├── README.md                          Este guia
├── AGENTS.md                          Definição e tabela de skills do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── .gitignore                         Arquivos ignorados pelo Git
├── agent/
│   ├── persona.md                     Personalidade e tom (incluindo mentor de cibersegurança)
│   ├── app.py                         Script de laboratório para teste de SQL Injection
│   └── knowledge/
│       ├── dio-platform.md            Conhecimento sobre a plataforma DIO
│       ├── learning-experiences.md    Experiências educacionais da DIO
│       └── security-basics.md         Fundamentos de segurança e tríade CIA
├── skills/
│   ├── README.md                      Como criar uma skill
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                   Roteiro defensivo e matriz de risco
│   │   └── README.md                  Guia humano da skill
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── web-search/
└── docs/
    ├── glossary.md                    Glossário de termos
    └── youcom-mcp.md                  Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

Este repositório evolui o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) como entrega do desafio final do bootcamp de Cibersegurança da DIO, demonstrando como especializar um agente de IA de forma transparente e defensiva usando apenas arquivos estruturados.

Bons estudos, e vem com a gente. 🚀