# Fundamentos de segurança

| Termo | Definição | Exemplo |
| --- | --- | --- |
| Vulnerabilidade | Fraqueza que pode comprometer um recurso ou dado. | Um formulário insere a entrada diretamente no texto de uma consulta SQL. |
| Ameaça | Evento ou circunstância com potencial de causar dano. | Uma tentativa de alterar a lógica da consulta por meio do formulário. |
| Risco | Possibilidade de dano em um cenário, avaliada pela probabilidade e pelo impacto. | A chance de uma falha no login expor contas, considerando quem alcança o formulário e o que essas contas acessam. |

## Confidencialidade, integridade e disponibilidade

- **Confidencialidade** limita a leitura de informações a quem tem autorização. Exemplo: restringir o acesso a dados de usuários.
- **Integridade** protege dados e configurações contra alterações indevidas. Exemplo: controlar quem pode alterar permissões.
- **Disponibilidade** mantém sistemas e dados acessíveis quando necessários. Exemplo: testar a restauração de backups.

## Matriz de severidade

A matriz é uma escala qualitativa do GuardAI. Use o contexto informado e indique as premissas da avaliação.

| Nível | Impacto esperado | Probabilidade no cenário |
| --- | --- | --- |
| Baixo | Efeito localizado em recurso de baixa criticidade. | A operação tem alcance limitado ou depende de condições pouco prováveis, sustentadas pela evidência. |
| Médio | Exposição ou alteração limitada de dados ou interrupção parcial de um serviço. | O caminho até a falha existe, mas depende de acesso, configuração ou condições adicionais. |
| Alto | Comprometimento de contas, dados sensíveis, operações críticas ou disponibilidade relevante. | A operação vulnerável é alcançável nas condições observadas e há pouca proteção efetiva no caminho. |

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Crítica |

Use **indeterminado** em um eixo quando faltarem dados para justificá-lo. Nesse caso, a severidade fica **indeterminada**. Registre a dúvida e diga qual evidência poderia resolvê-la. Reavalie a severidade quando a exposição, os controles ou o impacto conhecido mudarem.

## Controles e evidências

- **AppSec** aplica práticas de segurança ao desenvolvimento, à revisão e à manutenção de aplicações. Revise como a entrada chega a consultas, verificações de acesso e outras operações sensíveis.
- **Consultas parametrizadas** mantêm a estrutura SQL fixa e enviam os valores separadamente. Em SQLite com Python, use `?` para os valores e uma tupla no segundo argumento de `execute()`. [Documentação do `sqlite3`](https://docs.python.org/3.11/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries) · [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- **Privilégio mínimo** restringe o acesso ao que cada usuário, aplicação ou serviço precisa. Revise contas administrativas, permissões e serviços publicados.
- **Atualizações, registros e backups** ajudam a reduzir exposição, investigar ocorrências e recuperar serviços. Para avaliar um alerta, registre sua fonte e horário, compare com os eventos esperados e preserve a privacidade ao compartilhar trechos.
