# Base de conhecimento — motion, personagem, avatar e lip sync

Pesquisa somente leitura. Nada foi instalado e nenhum
script de terceiro foi executado. Este arquivo resume o essencial com
palavras próprias e cita as fontes; as skills da suíte transformam isto
em procedimento.

## 1. Fundamentos que mandam em tudo

Os 12 princípios foram sistematizados por Frank Thomas e Ollie Johnston
em *The Illusion of Life* (1981). Richard Williams, em *The Animator's
Survival Kit* (em português, *Manual de Animação*, Senac), organiza a
prática em torno de timing e spacing. Harold Whitaker e John Halas, em
*Timing for Animation*, são a outra referência clássica de tempos.

- **Timing** é quanto tempo a ação dura e onde caem os acentos.
  **Spacing** é quão longe cada desenho está do anterior; espaçamento
  apertado = lento, aberto = rápido. **Easing** é o nome digital do
  spacing planejado. Mover 100 unidades em 8 intervalos com ease-in-out
  dá posições perto de 0, 4, 16, 32, 50, 68, 84, 96, 100: anda pouco
  no começo e no fim, muito no meio. É isso que o olho lê como peso.
- Ordem que não se inverte: poses (o que), timing (quando), spacing/
  easing (como chega), detalhe (orelha, bandana). Inverter é o erro
  clássico de quem mexe em tudo ao mesmo tempo no software.
- Princípios que mais separam boneco de vivo em mascote falante:
  antecipação (recuar antes de apontar), follow-through/overlapping
  (cabeça para, orelha e bandana continuam 2–4 quadros), arcos (cabeça
  e pata viajam em curva, não em reta), ação secundária que reforça sem
  competir, staging (um gesto por frase, silhueta clara), exagero
  calibrado para tela pequena, squash/stretch com moderação e volume
  preservado (3–8% em fala normal; até ~10–15% só em acento cômico).
- Pose a pose é o padrão em rig digital; quadro a quadro fica para
  efeito solto e ação que o rig não alcança.
- Taxas: cinema 24 fps, vídeo online 30 fps. "On twos" (desenho a cada
  2 quadros) continua legível; ação rápida e câmera mexendo pedem
  desenho a cada quadro. Animar pensando em segundos e exportar a 30 fps
  para reel. Gesto de 0,4s ≈ 10 quadros a 24 fps, 12 a 30 fps.

Fontes: livros acima; guia pt-BR dos 12 princípios em
https://www.brainstorm.academy/blog/12-principios-da-animacao ;
timing/spacing em
https://university2u.com/media-communication/character-animation/principles-timing-and-spacing/

## 2. Ciclos e números de partida

Animação comprime a realidade para ler na tela. Números são ponto de
partida para testar, não lei.

| Ciclo | Realidade | Animação prática |
|---|---|---|
| Respiração | adulto em repouso 12–20/min, ciclo de 3–5s | idle simples 2–4s; com troca de peso 8–12s; abaixo de ~1,5s lê ofegante |
| Piscar, frequência | ~15–20/min, a cada 3–4s irregular | a cada 2–5s, relógio separado da respiração, intervalo variado |
| Piscar, duração | ciclo real pode chegar a ~0,5s | total 0,10–0,40s; receita ~0,25s: fechar 2–3 quadros, segurar 1–2, abrir 3–4 (a 24 fps) |
| Andar | — | a 24 fps, ~12 quadros por passo, ciclo completo de 24 quadros = 1s |

- Idle em camadas: peito move pouco, ombros menos, cabeça quase nada ou
  com atraso, extremidades viajam mais que o centro. Base plantada;
  base deslizando parece flutuar.
- Respiração assimétrica, com pausa curta. Durações iguais = metrônomo.
- Loop sem emenda: último quadro predecessor plausível do primeiro;
  respiração e piscar em períodos diferentes para o conjunto nunca
  repetir igual. Loop curto idêntico denuncia GIF colado.
- Gestos: antecipação 0,1–0,2s, gesto principal 0,3–0,5s, segurar
  0,3–0,8s, retorno mais lento que a ida. "Sim" e "não" com 2
  movimentos de amplitude decrescente. Duas patas espelhadas ao mesmo
  tempo (twinning) lê robô: uma lidera, a outra acompanha menos.
- Andar, se um dia precisar: contato, baixo, passagem, alto por passo;
  braços contrários às pernas; pé plantado não desliza. Para mascote de
  reel falando, andar é referência, não prioridade.

Fontes: frequência respiratória
https://www.healthline.com/health/normal-respiratory-rate ; tempos de
idle/piscar https://pixeli.pebbly.space/knowledge/rules/41-idle-and-breathing ;
ciclo de andar https://vectorreel.pro/walk-cycle-animation/

## 3. Personagem que se reconhece em tela pequena

- Teste da silhueta: preenchido de preto, ainda se reconhece quem é e
  onde estão membros e orelhas. Teste do thumbnail: reduzido a ícone, o
  que sobrevive é o personagem de verdade.
- Formas simples e contrastadas, um traço-assinatura forte, poucas
  cores com acento perto do rosto, contraste testado em escala de cinza.
  Formas redondas leem amigáveis, quadradas firmes, triangulares
  dinâmicas.
- Folha de personagem: turnaround (mínimo frente, 3/4, perfil; padrão 5
  vistas com guias alinhando cabeça, olhos, boca, ombros, cintura),
  construção em formas básicas, expressões (mínimo 5, ideal 6–8), bocas/
  visemas, patas/mãos, poses características, proporção medida em
  "cabeças" (mascote fofo costuma viver entre 2,5 e 4), cores com código
  hex, e lista escrita de traços fixos × flexíveis — a parte mais útil
  da folha para geração por IA.
- Consistência: uma imagem-âncora aprovada (frente ou 3/4, pose neutra,
  fundo limpo, luz neutra) da qual tudo deriva; conferir contra a folha
  antes de animar; poses aprovadas viram biblioteca reutilizável.
- Reel vertical 1080x1920: manter livres ~14% do topo, 35% da base e
  6% de cada lado deixa caixa útil de ~950x979px a partir de ~269px do
  topo. Rosto, boca e gesto principal vivem dentro dela; legenda termina
  acima da faixa inferior. Mascote em plano médio, rosto no terço
  superior da caixa, olhar para a lente.

Fontes: folha de personagem
https://drawphics.com/how-to-make-a-character-design-sheet/ ; zona segura
a partir dos percentuais da Meta https://anglr.co/tools/instagram-reels-safe-zone

## 4. Rigging 2D em três técnicas

| Técnica | Forte em | Fraco em |
|---|---|---|
| Cut-out (trocar peças) | série, fala para câmera, reutilização | giro limitado, junta abre, movimento duro sem deformação |
| Malha/deformador | dobrar braço/orelha/focinho, respiração, virada parcial com volume | exige arte preparada e pesos bem pintados |
| Quadro a quadro | giro completo, ação extrema | caro, lento, difícil corrigir timing |

Produção real mistura as três. Peças do mascote separadas já na pose de
repouso, com sobra escondida desenhada além da borda: corpo, cabeça com
focinho superior, mandíbula com interior/língua/dentes inferiores,
olhos com pálpebras separadas, sobrancelhas, orelhas, headset como grupo
rígido filho da cabeça, bandana com nó e pontas separadas, braços em
segmentos, patas com biblioteca de poses, cauda se entrar em quadro.

Pivô no ponto anatômico da junta (mandíbula perto da orelha, cabeça no
pescoço, braço no ombro). Hierarquia pai-filho: tronco → cabeça →
orelhas/headset/mandíbula/olhos. Pose de repouso neutra e simétrica é
onde malha e pesos nascem; pose torta contamina todas as outras. Pesos
somam 100% por vértice: rígido 100% de um osso, dobra em gradiente.
Testar extremos antes de animar cena.

Fontes oficiais: Toon Boom deformadores
https://docs.toonboom.com/help/harmony-25/premium/getting-started/deformation.html ;
Spine malhas https://esotericsoftware.com/spine-meshes e pesos
https://it.esotericsoftware.com/spine-weights ; Live2D deformadores
https://docs.live2d.com/en/cubism-editor-manual/deformer/

## 5. Lip sync: fonema é o som, visema é a foto

Vários sons dividem a mesma foto de boca: P, B e M são "lábios
fechados". Por isso bastam poucas bocas bem escolhidas no tempo certo.

- Conjunto recomendado: 9 bocas no padrão Rhubarb A–H + X (A fechada
  P/B/M, B consoantes/I, C E aberto, D A aberto, E O arredondado, F
  U/biquinho, G F/V dentes no lábio, H L com língua, X repouso). Mínimo
  absoluto 6 (A–F). Mais que 10–12 em tela de celular vira tremedeira.
  Equivale ao conjunto clássico Preston Blair de 10 posições e fica
  abaixo das 14 formas do Adobe Character Animator (3 silêncios + 11
  visemas), que é o teto de referência.
- pt-BR tem armadilhas próprias: vogal nasal usa a boca da oral
  correspondente um pouco menos aberta, e **M/N final de sílaba não
  fecha a boca** ("bem", "falam", "também" não fecham no fim). L final
  de sílaba vocaliza para /w/ ("Brasil" termina em biquinho). T/D antes
  de som /i/ palataliza ("gente"). Reduções átonas finais: -a vira vogal
  fraca, -e vira /i/, -o vira /u/ curto. X tem quatro sons e nunca vira
  boca própria. Tabela completa na skill lip_sync_visemas_ptbr.
- Coarticulação: a boca antecipa o som seguinte e atrasa a saída do
  anterior. Vogal manda, consoante visita. Não trocar de boca para
  fonema menor que ~50–60ms, salvo fechamento e formas que o olho
  procura. Arredondar e fechar 1–2 quadros antes.
- Sincronia percebida (ITU-R BT.1359): som antes da imagem se percebe a
  partir de ~45ms e incomoda a ~90ms; som depois da imagem só se percebe
  a ~125ms. Tradução: boca atrasada denuncia rápido, boca adiantada é
  perdoada. Preset inicial: boca 30–50ms antes do som, fechamento
  P/B/M 40–80ms antes da explosão, transição 60–90ms, duração mínima de
  forma 2 quadros, pausa a partir de 250ms volta ao repouso, mirar
  6–10 trocas de boca por segundo.
- Focinho de cachorro articula a mandíbula como dobradiça; focinho
  superior e nariz parados, interior simples, dentes simplificados,
  língua baixa só nas aberturas grandes. Biquinho humano gigante e
  arcada humana completa viram estranheza.
- Rotas de tempo, em ordem: timestamps nativos do TTS, alinhamento
  forçado em português (Montreal Forced Aligner tem modelo português;
  UFPAlign é só pt-BR), Rhubarb em modo fonético como primeira passagem,
  tempo de palavra dividido por sílabas, amplitude só como último
  recurso e modulador de abertura, nunca escolha de forma. Gentle e
  Rhubarb PocketSphinx são só inglês: fora do pipeline pt-BR.

Fontes: Rhubarb https://github.com/DanielSWolf/rhubarb-lip-sync ;
Adobe visemas
https://helpx.adobe.com/adobe-character-animator/using/behaviors/body-directly-controlled.html ;
inventário fonético pt-BR, Barbosa & Albano, Illustrations of the IPA;
janelas ITU-R BT.1359 resumidas em
https://www.forasoft.com/learn/audio-for-video/articles-audio/lip-sync-itu-r-bt-1359-tolerance-windows ;
modelo MFA português https://huggingface.co/MontrealCorpusTools/portuguese_mfa

## 6. Avatar de pessoa e vale da estranheza

Abordagens: foto animada 2D (só ângulo frontal e movimento pequeno),
avatar estilizado com rig próprio (interpretação, ganha em simpatia e
controle), 3D realista (caro e o mais propenso à estranheza), vídeo
gerado por IA a partir de foto (identidade, mãos e dentes derivam,
controle fino limitado).

Vale da estranheza (Mori, 1970): quase-humano com imperfeição pequena
incomoda mais que claramente estilizado; movimento aprofunda o vale —
parado convence, falando denuncia. Conclusão prática: ou claramente
estilizado, ou perfeitamente humano.

Consentimento e LGPD em princípios, sem parecer jurídico: imagem e voz
de pessoa identificável são dados pessoais (LGPD art. 5º, I); dado
biométrico vinculado a pessoa natural é dado pessoal sensível (art. 5º,
II), com hipóteses mais restritas no art. 11. A nuance é que o
enquadramento biométrico se liga ao processamento técnico para
identificar ou gerar modelo da pessoa; na dúvida operacional, tratar
avatar de pessoa real com cuidado de dado sensível: autorização
específica e destacada, finalidade e minimização, compartilhamento com
ferramenta externa informado antes, prazo de guarda e descarte,
revogação e eliminação possíveis, transparência com o público sobre
conteúdo de IA, acesso restrito ao material. Avatar de terceiro ou menor
sem autorização expressa é linha vermelha. Direito de imagem é frente
separada e também se aplica.

Fontes: MacDorman et al. (2009) https://pmc.ncbi.nlm.nih.gov/articles/PMC4264966/ ;
LGPD oficial https://gov.br/governodigital/pt-br/identidade/cin/cefic/arquivos/L13709.pdf
