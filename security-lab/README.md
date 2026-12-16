# Laboratório de segurança: SQL injection no login

Este diretório é um exemplo didático de autenticação vulnerável a SQL injection e de como corrigir a causa raiz. Ele usa um usuário fictício, um banco em memória e nenhum dado real.

## O que demonstra

O `vulnerable_login.py` monta a consulta SQL concatenando `username` e `password`. Nesse formato, a entrada deixa de ser apenas um valor: se contiver caracteres que mudem a estrutura da consulta, ela pode alterar a lógica do `WHERE`. Isso é SQL injection (CWE-89).

O `fixed_login.py` corrige a causa raiz:

- usa uma consulta parametrizada (o `?` e os parâmetros separam o código SQL dos dados);
- armazena a senha como hash scrypt, e não como texto puro;
- compara o hash em tempo constante com `hmac.compare_digest`;
- usa um hash fictício quando o usuário não existe, para reduzir uma pista de enumeração por tempo de resposta.

A validação de entrada não é a correção principal: blocklists de caracteres falham com variações de codificação e sintaxe. A separação entre consulta e dados é o controle adequado.

## Aviso de segurança

- `vulnerable_login.py` é intencionalmente inseguro. Rode apenas na sua máquina, sem dados reais e sem expor à internet.
- Não use senhas reais, credenciais de produção ou dados de clientes.
- Este não é um sistema de autenticação completo: não tem limite de tentativas, bloqueio, TLS, gerenciamento de sessão, recuperação de senha ou auditoria.
- O `fixed_login.py` também é um exemplo simplificado, não uma referência de produção pronta para uso.

## Arquivos

- `vulnerable_login.py`: demo vulnerável, para estudo local.
- `fixed_login.py`: versão corrigida.
- `test_fixed_login.py`: testes que verificam a correção, incluindo tentativas de injeção e senhas com caracteres especiais.

## Como executar

Do dentro desta pasta:

```bash
python vulnerable_login.py
```

O `fixed_login.py` precisa de uma senha de administrador de laboratório:

```bash
LAB_ADMIN_PASSWORD="***" python fixed_login.py
```

No PowerShell:

```powershell
$env:LAB_ADMIN_PASSWORD="***"
python fixed_login.py
```
