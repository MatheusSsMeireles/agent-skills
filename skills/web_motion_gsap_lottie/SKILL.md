---
name: web_motion_gsap_lottie
description: Animar interfaces web com GSAP, ScrollTrigger e Lottie, com easing, timeline e respeito a movimento reduzido. Use para animacao web, gsap, scrolltrigger, lottie, microinteracao, transicao de tela, motion design.
---

# Web Motion GSAP e Lottie

Adaptado de github.com/greensock/gsap-skills e github.com/LottieFiles/motion-design-skill, ambos MIT. Metodologia resumida com palavras próprias. GSAP é gratuito para uso comum, inclusive comercial, nos termos atuais da GreenSock. Confira antes de redistribuir a biblioteca.

## Quando usar

- Use GSAP para animação encadeada, entrada de elementos, parallax leve, animação ligada à rolagem e microinteração que CSS puro não resolve bem.

- Use Lottie para ilustração animada leve, ícone animado, mascote em loop e animação vinda de After Effects em JSON.

- Não use animação só por enfeite em tela de trabalho densa, como o um sistema de atendimento multicanal. Movimento em sistema de atendimento precisa ser rápido, discreto e nunca atrasar a tarefa.

## Fluxo

- Defina a personalidade do movimento antes do código. Interface profissional pede duração curta, easing suave e deslocamento pequeno. Peça de rede social aceita movimento mais expressivo.

- Escolha duração por tamanho do elemento. Microinteração fica entre 120 e 250ms. Entrada de card fica entre 250 e 450ms. Transição de tela fica abaixo de 600ms.

- Monte uma timeline única por cena, com stagger pequeno entre itens irmãos. Anime transform e opacity, que são baratos, e evite animar largura, altura e sombra em muitos elementos.

- Em ScrollTrigger, registre o plugin, use marcadores só em desenvolvimento e teste em tela estreita. Pin e scrub só quando a rolagem realmente conta a história.

- Em Lottie, prefira arquivo pequeno, loop só quando fizer sentido e pausa fora da tela. Mascote o mascote da empresa em página pode usar Lottie ou vídeo curto, o que pesar menos.

- Respeite prefers-reduced-motion em tudo. Quem pediu menos movimento recebe a tela parada e completa.

## Qualidade e limites

- Teste com CPU limitada e celular. Se a animação trava, corte elementos animados antes de aumentar duração.

- Confira que nenhum conteúdo depende da animação para aparecer. Sem JavaScript, a página continua legível.

- Combine com frontend_ui_design para montar a tela e com webapp_testing_playwright para conferir movimento, foco e responsividade.

## Ferramentas relacionadas

- Combine com as skills relacionadas deste repositório quando a tarefa cruzar áreas.

- Se nenhuma ferramenta disponível atender, procure uma API ou servidor MCP mantido e configure com aprovação do usuário.
