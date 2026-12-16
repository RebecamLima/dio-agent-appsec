# DIO Agent: Especialização em Análise de Vulnerabilidades (AppSec)

Este repositório é a entrega do desafio da DIO: transformar o **DIO Agent** em um mentor de cibersegurança, capaz de analisar vulnerabilidades como um profissional de AppSec.

O grande diferencial deste projeto é a criação de uma nova *skill* que obriga o agente a **entender o contexto antes de agir**. Em vez de cuspir comandos e correções de imediato, o agente agora investiga o ambiente, classifica o risco (impacto, probabilidade e severidade) e só então orienta a correção segura.

---

## 🎯 A Especialização

**Por que essa especialização?**
No dia a dia da segurança da informação, o pior erro é aplicar uma correção sem entender o contexto. Um comando seguro em um servidor de laboratório pode ser catastrófico em um ambiente de produção exposto à internet. A skill desenvolvida visa criar o hábito de "Perguntar antes de Agir", simulando o comportamento de um analista de segurança experiente.

### A Skill: `vulnerability-analysis`
A skill está registrada em `skills/vulnerability-analysis/` e define um processo obrigatório de 5 etapas:
1. **Perguntar antes de agir:** Coletar contexto (ambiente, exposição, acessos).
2. **Classificar:** Entender a causa raiz e citar o CWE (ex: CWE-89).
3. **Avaliar Risco:** Medir impacto e probabilidade.
4. **Orientar:** Explicar a correção conceitual antes de mostrar código.
5. **Validar:** Confirmar se a falha foi realmente mitigada.

---

## 📁 Arquivos Criados ou Alterados

- **`skills/vulnerability-analysis/SKILL.md`**: O roteiro passo a passo que o agente segue.
- **`skills/vulnerability-analysis/README.md`**: Explicação humana sobre a skill.
- **`agent/knowledge/security-basics.md`**: Conceitos base (Tríade CIA, Vulnerabilidade, Ameaça).
- **`agent/persona.md`**: Adicionado o "Modo Mentor de AppSec" (pergunta contexto, não dá exploits).
- **`AGENTS.md`**: Inclusão da skill na tabela de regras do agente.
- **`security-lab/`**: Pasta contendo o código de estudo (veja abaixo).


---

## 🧪 Laboratório de Testes (Security Lab)

Na pasta `security-lab/` estão as evidências do funcionamento da skill:
- **`vulnerable_login.py`**: Um código Python **intencionalmente vulnerável** a SQL Injection (CWE-89). Usado apenas para o agente identificar a falha.
- **`fixed_login.py`**: O código reescrito pelo agente, utilizando consultas parametrizadas e hash seguro de senha (scrypt).
- **`test_fixed_login.py`**: Testes automatizados provando que a correção funciona (bloqueia injeções e permite logins válidos).

> ⚠️ **Aviso de Segurança:** O arquivo `vulnerable_login.py` é malicioso de propósito e serve apenas para estudo local. Nunca exponha esse arquivo à internet ou use senhas reais nele.

---

## ⚙️ Como Rodar o Agente

Para reproduzir este ambiente, é necessário ter o Hermes Agent instalado.

1. Clone o repositório e entre na pasta:
   ```bash
   git clone https://github.com/SEU_USUARIO/dio-agent-appsec.git
   cd dio-agent-appsec
   

   Aprendizados e dificuldades
Durante o desenvolvimento, enfrentei alguns obstáculos que ajudaram a entender como o harness funciona na prática:

Descoberta do diretório de skills: a skill vulnerability-analysis estava na pasta skills/ do projeto, mas o Hermes não a reconhecia. Descobri que o harness lê skills de %LOCALAPPDATA%\hermes\skills\. Copiei a pasta para o local correto e validei com hermes skills list, que passou a exibir a skill com status enabled.
Estrutura de pastas no Windows: o projeto veio com uma pasta dio-agent-main dentro de outra, o que causou confusão nos caminhos do terminal. Organizei a estrutura antes de publicar.
PATH do Hermes: após a instalação, o comando hermes não era reconhecido de imediato. Foi necessário abrir uma nova janela do terminal para que o PATH atualizado fosse carregado.
Validação do comportamento: antes da skill, o agente respondia diretamente com comandos. Depois de carregar a skill, ele passou a interromper a resposta para perguntar o contexto — o que confirmou que o processo estava funcionando.
Esses ajustes não estavam no roteiro inicial, mas foram essenciais para que o agente se comportasse como esperado.


****
---

## 📸 Evidências de Funcionamento

### 1. O Agente Perguntando Contexto Antes de Agir
A imagem abaixo prova que o agente carregou a skill e interrompeu a resposta para investigar o ambiente antes de sugerir comandos de correção.
![Agente pedindo contexto](evidencias/print1-contexto.png)

### 2. Skill Instalada e Ativa
A imagem mostra a interface do Hermes carregando a skill na categoria `security` e o terminal posicionado na pasta do projeto.
![Skills](evidencias/print2-skills.png)


