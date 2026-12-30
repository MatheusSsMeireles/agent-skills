# agent-skills

Coleção de skills para agentes de IA: métodos de trabalho adaptados para explicar com a Técnica Feynman, desenvolver com o Princípio KISS e atuar em marketing, conteúdo, LGPD, sistemas e finanças.

Por **Matheus Meireles** (Meireles Solution). São instruções de trabalho em pt-BR, feitas para serem lidas por um agente de IA antes de executar cada tipo de tarefa. Cada skill traz quando usar, método, limites e checklist.

## As duas regras da casa

1. **Explicar com a Técnica Feynman:** linguagem simples como se ensinasse a uma criança, exemplo concreto do dia a dia, identificar o ponto que ficou confuso e reexplicar esse ponto de outro jeito, sem jargão desnecessário. Simplificar não é distorcer.
2. **Desenvolver com o Princípio KISS:** a solução mais simples que resolve, sem complexidade, camada, ferramenta ou recurso que o problema não pediu. Se algo pode ser cortado sem perder o resultado, corta. Segurança, LGPD, backup, rollback e permissão nunca se cortam.

## Como usar com um agente

1. Copie a pasta da skill desejada para o diretório de skills do seu agente, ou aponte o agente para o `SKILL.md` correspondente.
2. Preencha os campos marcados com `[preencher]` com a sua identidade, produto, público e limites. Onde houver um modelo de contexto, crie o seu arquivo antes de pedir produção.
3. Combine skills quando a tarefa cruzar áreas: contexto de produto antes de marketing, medição antes de concluir que um teste funcionou, plano e revisão antes de declarar algo pronto.
4. Nenhuma skill autoriza instalar pacote ou rodar script de terceiro sozinha. Confira fonte, licença e conteúdo antes de incorporar qualquer coisa.

## Pegar só um conjunto

Não precisa baixar a coleção inteira. Do mais simples ao mais complexo:

### 1. Só advocacia ou só contabilidade, com o instalador de skills

Só as duas de advocacia:

```bash
npx skills add MatheusSsMeireles/agent-skills --skill tecnica-feynman-advocacia principio-kiss-advocacia
```

Só as duas de contabilidade:

```bash
npx skills add MatheusSsMeireles/agent-skills --skill tecnica-feynman-contabilidade principio-kiss-contabilidade
```

O instalador pergunta em qual agente quer instalar. Para pegar qualquer outra skill sozinha, troque os nomes depois de `--skill` pelo nome da pasta no índice abaixo.

### 2. Todas, menos advocacia e contabilidade

As outras 43 skills da coleção, sem as 4 setoriais de advocacia e contabilidade:

```bash
npx skills add MatheusSsMeireles/agent-skills --skill \
  ai_seo anatomy_explainer blender_3d_pipeline checkout_conversao \
  client_platform_evaluation comment_dm_lead_delivery contexto_produto_marketing \
  descoberta_skills financas_pessoal_empresa_br frontend_ui_design \
  funil_produtos_digitais_br generative_canvas_art isca_gratuita_ferramenta \
  lgpd_skills linkedin_posts live_page_checks_category_ranges marketing_growth \
  medicao_testes_ab metricas_funil_vendas oferta_copy_precificacao \
  onboarding_retencao_assinatura pesquisa_cliente_validacao plano_e_revisao_dev \
  pos_venda_retencao pptx_presentations principio_kiss_desenvolver \
  pronuncia_pt_br_tts prototype_verification remotion_video seo_tecnico_schema \
  social_publishing_brand_assets subscription_audit tecnica_feynman_explicar \
  universal_network_architect web_motion_gsap_lottie webapp_testing_playwright \
  motion_personagem_orquestrador animacao_fundamentos_ciclos \
  personagem_design_consistencia avatar_pessoa_foto_lgpd rigging_animacao_2d \
  lip_sync_visemas_ptbr direcao_cena_motion_reels historia_60s
```

### 3. Só a suíte de motion e personagem

Sete skills que trabalham juntas: uma regente que escolhe quais suportes entram e seis de suporte (fundamentos e ciclos, design de personagem, avatar de pessoa com LGPD, rigging 2D, lip sync pt-BR e direção de cena para reels):

```bash
npx skills add MatheusSsMeireles/agent-skills --skill \
  motion_personagem_orquestrador animacao_fundamentos_ciclos \
  personagem_design_consistencia avatar_pessoa_foto_lgpd rigging_animacao_2d \
  lip_sync_visemas_ptbr direcao_cena_motion_reels
```

### 4. Só as pastas, sem instalar ferramenta

Baixar só as duas pastas de advocacia, com o Git:

```bash
git clone --filter=blob:none --sparse https://github.com/MatheusSsMeireles/agent-skills.git
cd agent-skills
git sparse-checkout set skills/tecnica-feynman-advocacia skills/principio-kiss-advocacia
```

Só as duas de contabilidade:

```bash
git clone --filter=blob:none --sparse https://github.com/MatheusSsMeireles/agent-skills.git
cd agent-skills
git sparse-checkout set skills/tecnica-feynman-contabilidade skills/principio-kiss-contabilidade
```

Todas, menos advocacia e contabilidade: o jeito mais simples é clonar raso e apagar as 4 pastas setoriais. O primeiro comando baixa o repositório sem o histórico antigo, o segundo entra na pasta e o terceiro remove só as skills de advocacia e contabilidade, deixando as outras 36:

```bash
git clone --depth 1 https://github.com/MatheusSsMeireles/agent-skills.git
cd agent-skills
rm -rf skills/tecnica-feynman-advocacia skills/principio-kiss-advocacia skills/tecnica-feynman-contabilidade skills/principio-kiss-contabilidade
```

Depois, copie as pastas baixadas para o diretório de skills do seu agente.

### 5. A coleção inteira

```bash
npx skills add MatheusSsMeireles/agent-skills
```

Ou clone o repositório completo:

```bash
git clone https://github.com/MatheusSsMeireles/agent-skills.git
```

## Índice das 48 skills

### Método de trabalho

- [`tecnica_feynman_explicar`](skills/tecnica_feynman_explicar/SKILL.md) — **Técnica Feynman para explicar**. Explicar qualquer coisa com linguagem simples, exemplo concreto e analogia honesta: escolher o conceito, ensinar como para uma criança, achar as lacunas, simplificar sem distorcer e testar se a pessoa entendeu. Regra de trabalho adotada neste repositório, junto do Princípio KISS ao desenvolver.
- [`principio_kiss_desenvolver`](skills/principio_kiss_desenvolver/SKILL.md) — **Princípio KISS para desenvolver**. Desenvolver sistema, site, automação, documento e processo do jeito mais simples que resolve: cortar o que o problema não pediu, sem cortar segurança, LGPD, backup, rollback e permissão. Regra de trabalho adotada neste repositório, junto da Técnica Feynman ao explicar.
- [`descoberta_skills`](skills/descoberta_skills/SKILL.md) — **Descoberta de skills (Find Skills adaptada)**. Procurar skills prontas para uma tarefa: primeiro no catálogo interno e nas skills próprias, depois nas referências salvas pelo usuário e só então no skills.sh e repositórios conhecidos, avaliando fonte, licença e conteúdo antes de recomendar incorporar adaptada.
- [`contexto_produto_marketing`](skills/contexto_produto_marketing/SKILL.md) — **Contexto de produto e marketing**. Arquivo de contexto por frente (empresa, produto, serviço ou perfil) que toda skill de marketing lê antes de trabalhar: produto, público, dor, alternativas, voz do cliente, prova, oferta, preço aprovado e limites, sem misturar marcas.
- [`plano_e_revisao_dev`](skills/plano_e_revisao_dev/SKILL.md) — **Plano, depuração e revisão de desenvolvimento**. Antes de construir ou corrigir sistema próprio ou de cliente: clareza do pedido com caminhos e trade-off, plano em tarefas pequenas com como conferir, teste que prova, depuração por causa raiz e revisão antes de declarar pronto. Pedaços adaptados do Superpowers, sem fluxo obrigatório.
- [`prototype_verification`](skills/prototype_verification/SKILL.md) — **Prototype Verification**. Verify a prototype or build in the browser across personas, counts, interactions and period carryover before claiming it is complete.

### Marketing, oferta e vendas

- [`marketing_growth`](skills/marketing_growth/SKILL.md) — **Marketing e Crescimento**. Planejar marketing, copy, conteúdo social, conversão, oferta e experimentos com medição. Use para marketing, copywriting, pauta de posts, legenda, cro, conversao, oferta, lancamento, estrategia de conteudo.
- [`pesquisa_cliente_validacao`](skills/pesquisa_cliente_validacao/SKILL.md) — **Pesquisa de cliente e validação de produto**. Descobrir dor real, voz do cliente e disposição de pagar antes de criar ebook, produto digital, serviço ou oferta de afiliado, com Jobs to Be Done, Mom Test e smoke test.
- [`oferta_copy_precificacao`](skills/oferta_copy_precificacao/SKILL.md) — **Oferta, copy e precificação**. Criar oferta vendável, copy por nível de consciência, preço, order bump, upsell e downsell para produtos digitais, serviços e afiliados, sem promessa falsa.
- [`funil_produtos_digitais_br`](skills/funil_produtos_digitais_br/SKILL.md) — **Funil de produtos digitais e afiliados no Brasil**. Criar ebooks e produtos digitais de baixo valor com order bump, upsell, downsell e backend de serviço, além de ofertas de afiliado e grupos de WhatsApp com opt-in e publicidade identificada.
- [`checkout_conversao`](skills/checkout_conversao/SKILL.md) — **Checkout e conversão**. Reduzir atrito em página de vendas e checkout, recuperar abandono com consentimento e testar conversão, bump e upsell sem quebrar confiança.
- [`isca_gratuita_ferramenta`](skills/isca_gratuita_ferramenta/SKILL.md) — **Isca gratuita e ferramenta gratuita**. Criar isca ou ferramenta gratuita que gera contato com consentimento (LGPD, opt-in, publicidade identificada), ligando a fluxo de palavra-chave por DM e a ferramenta gratuita limitada, com entrega antes do pedido e medição isca, conversa e cliente.
- [`comment_dm_lead_delivery`](skills/comment_dm_lead_delivery/SKILL.md) — **Comment to DM Lead Delivery**. Design and test a keyword comment to direct message delivery flow by verifying the reachable channel, the executor and its real capabilities on each account before promising gates or file delivery.
- [`onboarding_retencao_assinatura`](skills/onboarding_retencao_assinatura/SKILL.md) — **Onboarding e retenção de assinatura**. Ativar assinante ou cliente novo com primeiro valor rápido e checklist de implantação, e prevenir cancelamento com sinais de risco, contato humano, pausa ou redução antes de cancelar, para sistemas por assinatura e serviço recorrente, sem dark pattern.
- [`pos_venda_retencao`](skills/pos_venda_retencao/SKILL.md) — **Pós-venda, retenção e recompra**. Entregar bem, ativar comprador, reduzir reembolso e criar recompra, indicação e próximo degrau de produto ou serviço.
- [`metricas_funil_vendas`](skills/metricas_funil_vendas/SKILL.md) — **Métricas e economia do funil de vendas**. Medir conversão, ticket médio, custo por cliente, valor do cliente, reembolso e lucro de produtos digitais, afiliados e serviços.
- [`medicao_testes_ab`](skills/medicao_testes_ab/SKILL.md) — **Medição e testes A/B**. Plano de medição com evento, métrica principal e de guarda, e experimento com hipótese escrita antes, amostra realista para conta pequena e decisão repetir, ajustar ou descartar contra a mediana da própria conta, sem inventar significância estatística.

### Conteúdo e presença

- [`linkedin_posts`](skills/linkedin_posts/SKILL.md) — **LinkedIn Posts**. Posts de LinkedIn de perfil pessoal e de empresa, com marcas e vozes separadas, prova visual sem bastidor real cobrado, gancho nas duas primeiras linhas e link no primeiro comentário.
- [`social_publishing_brand_assets`](skills/social_publishing_brand_assets/SKILL.md) — **Social Publishing Brand Assets and Media Checks**. Amendment to Social Publishing covering original brand files, per image verification, series video theme, voice, motion and caption checks, text box alignment, and exact profile surface confirmation before approval.
- [`pronuncia_pt_br_tts`](skills/pronuncia_pt_br_tts/SKILL.md) — **Pronúncia pt-BR para TTS e narração**. Calibrar pronúncia de narração em português brasileiro antes de gerar áudio: texto falado fonético separado da legenda, siglas soletradas, estrangeirismos abrasileirados, nomes estrangeiros, números por extenso e teste da frase de risco. Use para pronúncia, narração, voz, TTS, reels falado, podcast e áudio em pt-BR.
- [`historia_60s`](skills/historia_60s/SKILL.md) — **História em 60s**. História animada curta de cerca de 60 segundos em vídeo vertical: roteiro em cenas com gancho e virada, folha de personagem, regra do rosto, narração em português com pronúncia conferida, sincronia frase a frase e scripts próprios de pacote e montagem com ffmpeg.
- [`remotion_video`](skills/remotion_video/SKILL.md) — **Remotion Video**. Criar e renderizar vídeos programáticos com Remotion e React, como reels, vinhetas, legendas animadas e vídeos de dados. Use para video programatico, remotion, reels animado, motion graphics em codigo, renderizar video, captions animadas.
- [`seo_tecnico_schema`](skills/seo_tecnico_schema/SKILL.md) — **SEO técnico e dados estruturados**. Auditoria técnica de site (indexação, Search Console, velocidade, mobile, títulos, links internos, duplicidade e redirecionamentos) e schema de empresa, serviço, FAQ e produto, casando com a ai_seo e com o SEO tradicional no Google Search Console.
- [`ai_seo`](skills/ai_seo/SKILL.md) — **AI SEO — visibilidade nas respostas de IA**. Fazer site, empresa e conteúdo serem citados nas respostas de IA (AI Overviews, ChatGPT, Perplexity, Gemini): medir citação atual, acesso de crawlers, bloco de resposta extraível, estrutura e schema, autoridade fora do site e correção do que a IA diz errado, sem promessa de aparecer.

### Design, vídeo e apresentação

- [`frontend_ui_design`](skills/frontend_ui_design/SKILL.md) — **Frontend e UI Design**. Desenhar e construir interfaces web com direção visual própria, sistema de design, acessibilidade e responsividade. Use para frontend design, ui ux, tela nova, landing page, dashboard, design system, melhorar visual do site ou sistema.
- [`web_motion_gsap_lottie`](skills/web_motion_gsap_lottie/SKILL.md) — **Web Motion GSAP e Lottie**. Animar interfaces web com GSAP, ScrollTrigger e Lottie, com easing, timeline e respeito a movimento reduzido. Use para animacao web, gsap, scrolltrigger, lottie, microinteracao, transicao de tela, motion design.
- [`generative_canvas_art`](skills/generative_canvas_art/SKILL.md) — **Arte Generativa e Canvas Design**. Criar arte generativa com p5.js e peças visuais de canvas com direção de arte própria, para fundos, capas e posts. Use para arte generativa, algorithmic art, canvas design, fundo abstrato, capa, poster, arte em codigo.
- [`anatomy_explainer`](skills/anatomy_explainer/SKILL.md) — **Anatomy Explainer**. Explicar como algo funciona desenhando a máquina isométrica que faz aquilo, interativa e com números verdadeiros. Use para explicar como funciona, diagrama explicativo, ilustracao tecnica, figura interativa, anatomy, explainer.
- [`blender_3d_pipeline`](skills/blender_3d_pipeline/SKILL.md) — **Blender 3D Pipeline**. Planejar e executar cenas 3D no Blender por script Python, com modelagem, material, luz, câmera, render e exportação. Use para blender, 3d, render 3d, mascote 3d, cena tridimensional, modelagem.
- [`pptx_presentations`](skills/pptx_presentations/SKILL.md) — **Apresentações PPTX**. Criar, editar e analisar apresentações PowerPoint com estrutura, design e verificação visual dos slides. Use para pptx, apresentacao, slides, deck comercial, proposta em slides, powerpoint.

### Motion, personagem e avatar

Suíte de sete skills: a primeira é a regente, que classifica o caso e decide quais suportes entram e em que ordem. Pegar só a suíte: veja [Pegar só um conjunto](#pegar-só-um-conjunto).

- [`motion_personagem_orquestrador`](skills/motion_personagem_orquestrador/SKILL.md) — **Motion e personagem — orquestrador**. Orquestrar motion design e animação de personagem, mascote, avatar de pessoa ou foto animada, escolhendo quais skills de suporte entram em cada caso e em que ordem, do roteiro ao arquivo final revisado. Traz base de conhecimento, fontes/ferramentas e locais para aprender em `references/`.
- [`animacao_fundamentos_ciclos`](skills/animacao_fundamentos_ciclos/SKILL.md) — **Fundamentos de animação e ciclos**. Os 12 princípios aplicados a mascote falante, timing, spacing, easing e ciclos com números: respiração, piscar em relógio próprio, gestos e atuação de fala além da boca.
- [`personagem_design_consistencia`](skills/personagem_design_consistencia/SKILL.md) — **Design de personagem e consistência**. Silhueta legível, folha de personagem completa com turnaround, expressões, bocas e proporção, traços fixos × flexíveis, imagem-âncora e personagem na zona segura do vídeo vertical.
- [`avatar_pessoa_foto_lgpd`](skills/avatar_pessoa_foto_lgpd/SKILL.md) — **Avatar de pessoa e foto com LGPD**. Entra primeiro quando é pessoa real: foto animada × avatar estilizado × 3D × IA, vale da estranheza, autorização específica, minimização, revogação e linha vermelha para terceiro e menor. Apoio operacional, não parecer jurídico.
- [`rigging_animacao_2d`](skills/rigging_animacao_2d/SKILL.md) — **Rigging e animação 2D**. Cut-out × malha × quadro a quadro por responsabilidade de movimento, peças com sobra escondida, pivôs anatômicos, hierarquia, biblioteca de poses e entrega determinística por quadro.
- [`lip_sync_visemas_ptbr`](skills/lip_sync_visemas_ptbr/SKILL.md) — **Lip sync e visemas em pt-BR**. Folha de 9 bocas A–H/X, tabela fonema→visema do português brasileiro, coarticulação, timing com a boca chegando antes do som e pipeline de três textos: legenda, texto falado e alinhamento.
- [`direcao_cena_motion_reels`](skills/direcao_cena_motion_reels/SKILL.md) — **Direção de cena e motion para reels**. Regra visual única, staging, enquadramento e zona segura, câmera com motivo, legenda, som antes do corte, matriz de escolha de stack e auditoria de motion.

### Sistemas, infraestrutura e operação

- [`universal_network_architect`](skills/universal_network_architect/SKILL.md) — **Arquiteto Universal de Redes e Infraestrutura**. Diagnosticar, planejar e configurar roteadores, firewalls e redes residenciais e empresariais de todas as marcas, load balance/failover, CFTV e rede de computadores, com backup antes, rollback, zero lockout e aprovação explícita antes de alterar.
- [`webapp_testing_playwright`](skills/webapp_testing_playwright/SKILL.md) — **Teste de Web App com Playwright**. Testar aplicação web em navegador real com Playwright, capturas, fluxos e verificação responsiva. Use para testar site, webapp testing, playwright, teste de tela, conferir responsivo, captura de tela de sistema.
- [`client_platform_evaluation`](skills/client_platform_evaluation/SKILL.md) — **Client Platform Evaluation**. Evaluate platforms and open source bases for a client build by separating hard constraints from preferences, verifying native versus paid features, pricing the whole delivery, proving finalists with the same scenario and attributing every proposal problem claim to its source.
- [`live_page_checks_category_ranges`](skills/live_page_checks_category_ranges/SKILL.md) — **Category Price Ranges and Watches**. Amendment to Price and Stock Checks for category and upgrade-list watches, keeping several stores and models in scope and reporting a confirmed price range instead of one store price.

### LGPD e finanças

- [`lgpd_skills`](skills/lgpd_skills/SKILL.md) — **LGPD Skills**. Referência LGPD (Lei 13.709/2018) para pequenas empresas e profissionais: auditoria, mapeamento de dados, bases legais, ROPA, RIPD, DPO/encarregado, direitos do titular, incidentes, retenção, fornecedores e política de privacidade, conferindo norma vigente em fonte oficial. Apoio operacional, não parecer jurídico.
- [`financas_pessoal_empresa_br`](skills/financas_pessoal_empresa_br/SKILL.md) — **Finanças pessoais e da empresa no Brasil**. Orientar fluxo de caixa, dívidas, reserva, custos pessoais e da empresa e precificação de serviços no Brasil, com dicas práticas a partir dos números reais do usuário.
- [`subscription_audit`](skills/subscription_audit/SKILL.md) — **Subscription Audit and Cancellation**. Find recurring charges from email and statements, classify who pays and what to keep, and cancel only the services the user approves.

### Advocacia

Conjunto para escritórios de advocacia. Pegar só este conjunto: veja [Pegar só um conjunto](#pegar-só-um-conjunto).

- [`tecnica-feynman-advocacia`](skills/tecnica-feynman-advocacia/SKILL.md) — **Técnica Feynman para Advocacia**. Explicar assuntos jurídicos para clientes, equipe e público com linguagem simples, exemplo concreto e precisão jurídica, sem juridiquês e sem distorcer o Direito, respeitando o Provimento 205/2021 da OAB.
- [`principio-kiss-advocacia`](skills/principio-kiss-advocacia/SKILL.md) — **Princípio KISS para Advocacia**. Organizar o escritório do jeito mais simples que funciona, cortando passo, ferramenta e documento desnecessário sem cortar sigilo, prazo, prova, ética da OAB e qualidade jurídica.

### Contabilidade

Conjunto para escritórios de contabilidade. Pegar só este conjunto: veja [Pegar só um conjunto](#pegar-só-um-conjunto).

- [`tecnica-feynman-contabilidade`](skills/tecnica-feynman-contabilidade/SKILL.md) — **Técnica Feynman para Contabilidade**. Explicar assuntos contábeis e fiscais para clientes, equipe e público com linguagem simples, exemplo concreto e precisão técnica, sem contabilês e sem distorcer a regra.
- [`principio-kiss-contabilidade`](skills/principio-kiss-contabilidade/SKILL.md) — **Princípio KISS para Contabilidade**. Organizar o escritório do jeito mais simples que funciona, cortando passo, ferramenta e relatório desnecessário sem cortar prazo fiscal, conferência, sigilo, LGPD e responsabilidade técnica.

## Fontes e licenças

Parte das skills nasceu de metodologia de repositórios abertos, resumida com palavras próprias e adaptada; nenhum script de terceiro foi executado na incorporação. Fonte, licença e limitações de cada incorporação estão em [`INDICE-SKILLS-EXTERNAS.md`](INDICE-SKILLS-EXTERNAS.md). Atenção especial: o Remotion tem licença própria e o uso comercial pode exigir licença paga, conforme registrado no índice.

O material próprio deste repositório é distribuído sob a licença MIT, no arquivo [`LICENSE`](LICENSE), respeitando as licenças originais citadas no índice.

## Limites honestos

- Conteúdo de LGPD é apoio operacional, não parecer jurídico. Confira a norma vigente em fonte oficial.
- Marketing e finanças aqui não prometem ganho. Preço, oferta e decisão comercial são de quem usa, a partir dos próprios números.
- Exemplos são genéricos e reutilizáveis. Adapte identidade, produto e canal antes de usar.
