<div align="center">

# 🛡️ DIO Agent AppSec

**Um mentor de cibersegurança que pergunta antes de agir.**

![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Harness: Hermes](https://img.shields.io/badge/Harness-Hermes-6f42c1)
![Foco: segurança defensiva](https://img.shields.io/badge/Foco-seguran%C3%A7a%20defensiva-2ea44f)

[A ideia](#-a-ideia) · [Como funciona](#-como-funciona) · [Como rodar](#-como-rodar) · [Laboratório](#-laboratório) · [Arquivos](#-o-que-mudou)

</div>

---

## 💡 A ideia

Este projeto evolui o [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me), como desafio prático. Ele ganha uma especialização em **análise de vulnerabilidades**: em vez de responder direto, entende o contexto, avalia o risco e orienta a correção.

**Por quê?** Um comando sugerido sem conhecer o ambiente pode derrubar um serviço ou trancar o acesso a um servidor. E corrigir sem entender o risco não ensina a evitar a próxima falha.

Nenhum modelo é treinado: o agente muda **só pelo que está escrito nos arquivos**.

## 🔎 Como funciona

```mermaid
flowchart LR
    A[Entende o contexto] --> B[Encontra e explica a falha]
    B --> C[Avalia o risco]
    C --> D[Orienta a correção]
    D --> E[Valida]
    E -.nova varredura.-> B
```

### Severidade sempre pela mesma régua

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|---|---|---|---|
| **Alta** | 🟡 Média | 🟠 Alta | 🔴 Crítica |
| **Média** | 🟢 Baixa | 🟡 Média | 🟠 Alta |
| **Baixa** | 🟢 Baixa | 🟢 Baixa | 🟡 Média |

**Melhoria escolhida:** todo relatório sai com os mesmos campos (onde, status, exploração, MITRE ATT&CK, CWE/OWASP, pilares CIA, impacto, probabilidade, severidade, correção e validação). Assim dá para comparar casos e o antes e depois de uma correção.

## 🚀 Como rodar

1. Instale o Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Baixe este repositório (**Code → Download ZIP** ou `git clone`).
3. Abra o terminal **dentro da pasta do projeto** e rode `hermes`. Aberto em outro lugar, ele não encontra os arquivos.
4. Experimente:

```text
Como especialista em AppSec, analise lab/app.py. É um código meu, de laboratório.
```

```text
Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele seguro?
```

Há mais cenários no [roteiro de testes](docs/roteiro-de-testes.md).

## 🧪 Laboratório

A falha, em [`lab/app.py`](lab/app.py):

```python
# ❌ a entrada vira parte do comando SQL
sql = f"SELECT nome FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
```

A correção, em [`lab/app_corrigido.py`](lab/app_corrigido.py):

```python
# ✅ a entrada vai separada do comando, e a senha é conferida por hash
db.execute("SELECT salt, hash FROM usuarios WHERE nome = ?", (nome,))
```

Os [testes](lab/test_login.py) mostram que a injeção funciona na primeira versão e é bloqueada na segunda:

```bash
python3 -m unittest discover -s lab -v
```

> ⚠️ `lab/app.py` é vulnerável de propósito. Use apenas em laboratório.

## 🧩 As skills do agente

| Skill | Para que serve |
|-------|----------------|
| 🆕 [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas em código e servidores seus, avalia o risco e orienta a correção |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar e em que ordem |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes ([configuração](docs/youcom-mcp.md)) |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na carreira |

## 📂 O que mudou

| Arquivo | Mudança |
|---|---|
| [`skills/vulnerability-analysis/`](skills/vulnerability-analysis/README.md) | Nova skill, com processo e regras defensivas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Novo: conceitos, tríade CIA, matriz e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Seção "Modo segurança" |
| [`AGENTS.md`](AGENTS.md) | Skill na tabela e conhecimento na base |
| [`lab/`](lab/) | Novo: login vulnerável, correção e testes |
| [`docs/roteiro-de-testes.md`](docs/roteiro-de-testes.md) | Novo: cenários de teste |

## 🤝 Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One. Termos usados no projeto estão no [glossário](docs/glossary.md).
