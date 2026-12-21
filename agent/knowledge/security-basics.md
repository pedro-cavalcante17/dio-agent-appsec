# Fundamentos de segurança

## Conceitos

- **Ativo:** o que tem valor e precisa de proteção (dados, sistema, servidor).
- **Vulnerabilidade:** uma fraqueza que pode ser explorada. Ex.: SQL montado por concatenação.
- **Ameaça:** quem ou o que pode explorá-la. Ex.: um atacante, um bot, um erro interno.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causa.

## Tríade CIA

- **Confidencialidade:** só quem deve ver, vê.
- **Integridade:** o dado não é alterado sem permissão.
- **Disponibilidade:** o sistema responde quando é preciso.

## Matriz de severidade

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|---|---|---|---|
| **Alta** | Média | Alta | Crítica |
| **Média** | Baixa | Média | Alta |
| **Baixa** | Baixa | Baixa | Média |

**Impacto:** alto se expõe ou altera dados sensíveis, dá controle do sistema ou derruba o serviço; médio se o dano é limitado; baixo se é mínimo.

**Probabilidade:** alta se é alcançável pela internet ou trivial de explorar; média se exige acesso à rede ou algum conhecimento; baixa se exige acesso local ou condições difíceis.

É uma matriz didática para comparar casos, não substitui o CVSS.

## Boas práticas

- Trate toda entrada como não confiável e use consultas parametrizadas.
- Guarde senhas com hash lento e salt (Argon2id, scrypt, bcrypt ou PBKDF2), nunca em texto puro.
- Dê a cada conta e serviço o menor privilégio necessário.
- Exponha o mínimo: portas e serviços que não são usados ficam fechados.
- Mantenha sistema e dependências atualizados.
- No SSH, prefira chave a senha e não permita login direto como root.
- Não grave segredos no código nem no repositório.
- Registre eventos (logs) sem dados sensíveis e mantenha backups testados.
- Use defesa em camadas: nenhuma proteção sozinha basta.

## Referências

- MITRE ATT&CK: https://attack.mitre.org
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- CWE: https://cwe.mitre.org
