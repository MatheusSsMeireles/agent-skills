---
name: remotion_video
description: Criar e renderizar vídeos programáticos com Remotion e React, como reels, vinhetas, legendas animadas e vídeos de dados. Use para video programatico, remotion, reels animado, motion graphics em codigo, renderizar video, captions animadas.
---

# Remotion Video

Adaptado de github.com/remotion-dev/skills (metodologia resumida com palavras próprias). O Remotion em si tem licença própria, não é MIT: uso comercial pode exigir licença paga conforme tamanho da empresa e uso. Avise o usuário e confira os termos atuais em remotion.dev antes de uso comercial para clientes. Nunca compre licença nem abra checkout sem aprovação explícita.

## Quando usar

- Use para vídeo gerado por código com dados variáveis, como reels com texto animado, vinheta da empresa ou do perfil pessoal, vídeo de relatório, legenda palavra a palavra e série de vídeos com o mesmo molde.

- Não use para edição simples de corte e legenda de um vídeo já gravado. Nesse caso prefira ffmpeg, que já está instalado e é gratuito.

## Fluxo

- Defina formato, duração, fps e destino antes do código. Reels e stories usam 1080x1920. Feed usa 1080x1350. Vinheta curta usa 4 a 5 segundos.

- Separe roteiro, cenas e tempos num plano curto. Cada cena tem uma ideia, um gancho nos 3 primeiros segundos e texto grande legível no celular.

- Crie o projeto com Node. Instale dependências só dentro da pasta do projeto, nunca global, e mostre o custo de licença quando houver.

- Monte composições React pequenas e reutilizáveis. Passe textos, cores e logos por props para reaproveitar o molde nos dois perfis sem misturar as marcas.

- Use os arquivos originais de logo do kit da marca. Nunca redesenhe logo em código nem peça para gerador desenhar a marca.

- Renderize uma prévia curta ou frames de teste antes do vídeo inteiro. Confira visualmente as imagens geradas e ajuste tempo, contraste e área segura.

- Renderize o final e verifique com ffprobe duração, resolução e áudio. Entregue o arquivo e diga o que foi testado.

## Qualidade e limites

- Confira legenda embutida quando o vídeo for para rede social, porque muita gente assiste sem som.

- Respeite área segura do Instagram. Nada importante nos 130px de cima nem nos 270px de baixo em story e reels do perfil pessoal.

- Renderização longa consome CPU do ambiente de execução. Prefira vídeos curtos, resolução do destino e render em segundo plano quando passar de poucos minutos.

- Combine com canvas_design_art para fundos e capas, com marketing_growth para gancho e chamada, e com blender_3d_pipeline quando uma cena 3D renderizada entrar como clipe.

## Ferramentas relacionadas

- Combine com as skills relacionadas deste repositório quando a tarefa cruzar áreas.

- Se nenhuma ferramenta disponível atender, procure uma API ou servidor MCP mantido e configure com aprovação do usuário.

## Repertório de modelos de vídeo curto

Modelo-base: cenas em movimento com legenda baixa, variando o formato para não repetir sempre o mesmo. Regras: voz definida no contexto da marca, pronúncia calibrada pela skill pronuncia_pt_br_tts e pelo seu dicionário antes de gerar áudio, legenda dentro da área segura sem cobrir a cena, nada de imagem fixa com zoom lento, vinheta original no fim, marca sem redesenhar e identidades separadas. Confira a licença do Remotion antes de uso comercial ou para cliente.

Rodízio: não usar o mesmo modelo em dois vídeos seguidos do mesmo perfil; assunto quente fora da pauta publica rápido de manhã em todas as plataformas pessoais, marcado como extra fora da leitura de testes.

1. **Cenas em movimento (modelo ferramenta de IA em destaque, aprovado)** — fundo/cenas animadas por bloco de fala, manchete grande, legenda baixa. Para notícia e ferramenta nova.
2. **Screencast guiado** — tela real da ferramenta com zoom e pan seguindo o cursor/clique, narração por cima, destaque (círculo/seta) no ponto certo. Para tutorial e repositório/ferramenta gratuita. Esconder dado pessoal/cliente da tela antes.
3. **Antes × depois (tela dividida)** — metade problema, metade resolvido, virada no meio do vídeo. Para processo, organização, automação.
4. **Mito × fato** — afirmação errada riscada na tela, fato entra com prova curta. Para LGPD e tecnologia prática, enquadramento impessoal.
5. **Contagem / lista falada** — "3 erros", "5 passos", número grande animado a cada item, um item por cena. Para checklist e dica prática.
6. **Pergunta da audiência** — pergunta real de comentário/DM na tela (sem expor quem perguntou), resposta direta. Para dúvida repetida e sinal de dor concreta.
7. **Texto cinético** — só tipografia animada palavra a palavra no ritmo da voz, sem cena de fundo. Para frase forte, decisão e motivação (aí pode usar "eu").
8. **Linha do tempo / notícia quente** — o que mudou, quando, o que fazer agora, em 3 blocos com relógio/data na tela. Para lançamento e mudança de regra.
9. **Erro encenado** — mostrar o erro acontecendo (simulação segura, sem dado real), pausa, correção. Para backup, segurança e LGPD.
10. **Comparativo A × B** — duas opções lado a lado, critério por critério, veredito no fim sem promessa milagrosa. Para ferramenta contra ferramenta.

Escolha por objetivo: ensinar = 2, 5 ou 9; convencer = 3, 4 ou 10; notícia = 1 ou 8; conexão = 6 ou 7.

## Motions adicionais

Evidência que manda no desenho: tempo assistido, envios por alcance e saída antes de 3s são os sinais centrais do Reels; faixa principal 28–45s (7–15s só loop/frase/erro único, 45–60s com demonstração real); gancho com prova, erro, resultado ou conflito nos 3 primeiros segundos, na imagem + texto da tela + narração; legenda em blocos de 2–4 palavras, palavra-chave em dourado/esmeralda, baixa a ~280px, sem estilo guru (whoosh e zoom a cada palavra cansou); mudança visual a cada 2–4s seguindo a ideia/clique, não por relógio; cena de IA é metáfora/transição, nunca substitui prova em tela para ferramenta, sistema, documento ou LGPD. Medir retenção em 3s, tempo médio, envios/alcance, salvamentos/alcance, comentários com dor concreta e seguidores/alcance, comparando com a mediana dos últimos 10 vídeos de duração parecida; formato só vira modelo da casa depois de funcionar em 2 temas diferentes. Derivados por plataforma mudam gancho, duração, enquadramento, legenda, primeiro frame e CTA: Reels 32–45s checklist completo, TikTok 45–75s com exemplo extra e série, Shorts 18–30s uma ideia com título pesquisável, X clipe nativo 15–40s (texto do post é o gancho, vídeo é a prova), Stories em cards de pergunta/enquete, nunca repost igual nem com marca d'água de outra plataforma.

11. **Prova em 3 cliques** — abre pelo resultado final, volta e mostra 3 cliques numerados (1/3, 2/3, 3/3), resultado de novo no fim. Corte seco nos cliques, zoom 100→112% no ponto importante, círculo esmeralda no cursor. 25–32s. Ferramenta gratuita, IA prática, automação.
12. **Lupa de evidência** — documento/configuração/termo no centro, moldura dourada amplia o trecho, marcador esmeralda risca a frase, zoom contínuo entre destaques. 30–40s. LGPD, notícia, golpe.
13. **Fluxo que se desenha** — diagrama em fundo escuro da marca, caixas e setas surgem no ritmo da fala (entrada → processo → saída), ponto de falha pulsa na cor de destaque, fecha com fluxo corrigido. 30–42s. LGPD, automação, processo.
14. **Comentário em tela + prova embaixo** — cartão de pergunta real no terço superior (nunca comentário inventado), encolhe após 3s, tela real responde embaixo. 25–32s. Todos os pilares.
15. **Checklist com barra de progresso** — itens entram um a um, check desenhado na cor de destaque, barra avança, lista completa parada 2s no fim para print/salvamento. 28–38s. LGPD, backup, WhatsApp. Objetivo: salvamento.
16. **Loop de frase** — última frase completa a primeira, último frame combina com o primeiro, sem fade nem tela final. 8–15s. Motivação, erro comum, posicionamento.
17. **Série com recap-relâmpago** — selo fixo "Parte 2/5", recap de 1s, episódio completo sozinho, gancho específico da próxima parte só depois de entregar. 30–35s. WhatsApp organizado, LGPD sem juridiquês, ferramenta da semana.
18. **Print comentado à mão** — print real com setas/círculos/rabiscos animados como desenhados na hora, zoom no ponto crítico. 28–36s. Golpe, LGPD, configuração, notícia.
19. **Ranking em escada** — 3–4 opções sobem degraus com selo serve/depende/evita, vencedora para um cenário nomeado, ressalva honesta. 30–40s. Ferramenta, IA, backup.
20. **Cronômetro de tarefa real** — cronômetro no topo, tarefa em tela real com jump cuts só nos tempos mortos, tempo final grande, quando vale e quando não vale. 26–32s. Ferramenta, automação, manutenção.
21. **Diário de experimento** — bastidor real com selo Dia/Teste, resultado ou fracasso primeiro, erro, ajuste, aprendizado, próximo teste; aqui pode usar "eu". 30–40s. Motivação, decisão, projeto próprio.
22. **Stitch de análise** — trecho curto do outro (creditado, sem republicar inteiro) congela e encolhe, entra análise com prova em tela/documento. 28–35s. Notícia quente, IA, LGPD.
23. **Mapa de risco em semáforo** — cartões verde ok / amarelo atenção / vermelho pontual para e confere, regra simples de decisão no fim. 28–33s. LGPD, compartilhamento, WhatsApp, backup.

Teste de 2 semanas (10 vídeos, seg–sex, rodízio sem repetir modelo seguido): semana 1 descoberta (prova em 3 cliques, lupa de evidência, loop de frase, fluxo que se desenha, checklist com progresso); semana 2 confirmação (print comentado, ranking em escada, diário de experimento, repetir os 2 melhores da semana 1 em tema diferente, um deles com ±10s). Em 2 vídeos, testar gancho A erro/conflito × B resultado/prova mantendo o resto igual (Trial Reels se elegível).
