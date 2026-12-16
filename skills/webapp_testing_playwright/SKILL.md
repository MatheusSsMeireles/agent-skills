---
name: webapp_testing_playwright
description: Testar aplicação web em navegador real com Playwright, capturas, fluxos e verificação responsiva. Use para testar site, webapp testing, playwright, teste de tela, conferir responsivo, captura de tela de sistema.
---

# Teste de Web App com Playwright

Adaptado de github.com/anthropics/skills, skill webapp-testing, Apache 2.0. Metodologia resumida com palavras próprias. O Playwright não está instalado no ambiente de execução, mas há Chromium do sistema. Instale Playwright só no projeto, com aviso de tamanho, ou use o Chromium headless para captura simples.

## Quando usar

- Use para provar que tela, fluxo, login, formulário e responsividade funcionam de verdade, como nas validações de um sistema de atendimento multicanal e em site de cliente.

- Não use teste automatizado para substituir a validação do usuário quando ele pediu para validar no ambiente real do usuário. Entregue os dois, cada um com seu papel.

## Fluxo

- Reconheça antes de agir. Abra a página, capture a tela e liste o que existe antes de clicar em qualquer coisa.

- Escreva o roteiro do teste a partir do comportamento esperado. Entrada, ação, resultado visível e o que não pode vazar para quem não tem acesso.

- Suba o servidor local do projeto e espere ele responder antes do primeiro acesso. Teste contra o ambiente local, nunca contra produção sem pedido explícito.

- Capture celular, 1366px e tela larga, nos temas claro e escuro quando existirem. Guarde as capturas como prova.

- Confira erros de console, requisições falhando e texto cortado. Erro esperado, como 401 antes do login, é registrado como esperado, não escondido.

- Relate o que passou, o que falhou e o que não foi testado. Nunca declare testado o que só foi lido no código.

## Qualidade e limites

- Teste de permissão importa tanto quanto teste de clique. Quem não pode ver algo não pode ver nome, contagem nem pista.

- Não use credencial real de cliente em teste. Conta de demonstração e dado fictício sempre.

- Combine com frontend_ui_design quando o teste revelar problema visual e com web_motion_gsap_lottie para conferir animação e movimento reduzido.

## Ferramentas relacionadas

- Combine com as skills relacionadas deste repositório quando a tarefa cruzar áreas.

- Se nenhuma ferramenta disponível atender, procure uma API ou servidor MCP mantido e configure com aprovação do usuário.
