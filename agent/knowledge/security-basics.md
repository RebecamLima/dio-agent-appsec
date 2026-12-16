# Fundamentos de Segurança

## Vulnerabilidade
Uma fraqueza no sistema que pode ser explorada. Exemplo: validação de entrada ausente.

## Ameaça
Quem ou o que pode explorar a vulnerabilidade. Exemplo: atacante externo, insider, malware.

## Risco
A combinação de probabilidade e impacto. Uma vulnerabilidade só vira risco se houver ameaça viável.

## Tríade CIA
- **Confidencialidade:** apenas pessoas autorizadas acessam dados.
- **Integridade:** dados não são alterados indevidamente.
- **Disponibilidade:** o sistema está acessível quando necessário.

## Boas práticas
- Validar entrada no servidor, não apenas no cliente.
- Usar consultas parametrizadas em vez de concatenar SQL.
- Aplicar o princípio do menor privilégio.
- Não expor mensagens de erro detalhadas ao usuário final.
- Manter dependências atualizadas.