# Fontes, ferramentas, licenças e skills encontradas

Pesquisa na ordem da descoberta_skills: catálogo interno, referências salvas pelo usuário, só então skills.sh e GitHub. Somente
leitura; nada instalado, nenhum script ou instalador de terceiro rodado.
Preços são referência de dezembro de 2026: conferir na página oficial
antes de qualquer compra. Nenhuma compra é necessária para a pilha KISS.

## 1. O que já tínhamos e onde estava a lacuna

Já cobertos: vídeo por código e 23 motions (remotion_video), motion web
e Lottie leve (web_motion_gsap_lottie), pronúncia pt-BR
(pronuncia_pt_br_tts), cena 3D (blender_3d_pipeline). Não havia nada de
lip sync, visema, rig de personagem, Rive ou Live2D nas skills internas.
A lacuna era o personagem: rig reutilizável, boca ligada à voz e QA do
personagem. Esta suíte nasce para fechar exatamente isso.

Nos salvos do Instagram não há item de lip sync, visema, Rive, Lottie,
Blender, After Effects, personagem ou mascote como ferramenta; só
vizinhos de vídeo/motion genérico já cobertos e uma promessa de "avatar
que fala" sem repositório nomeado, que não dá para avaliar nem
incorporar. Nenhuma incorporação veio dos salvos nesta missão.

## 2. Skills externas avaliadas

| Candidata | Licença | O que presta | Decisão |
|---|---|---|---|
| 2d-character-rig-animation (calesthio/generative-media-skills) https://github.com/calesthio/generative-media-skills | MIT | Método agnóstico de ferramenta: decompor por responsabilidade de movimento, pivôs, cutout × substituição × malha, biblioteca de poses/rosto, atuação por beat, handoff determinístico por quadro, QA de rig | **Incorporado adaptado** em rigging_animacao_2d, enxugado para mascote 2D simples, palavras próprias |
| awesome-motion-design-agent-skills (frankxai), skill motion-director https://www.skills.sh/frankxai/awesome-motion-design-agent-skills/motion-director | CC0-1.0 | Matriz de escolha de stack (GSAP/Rive/Lottie/Remotion/Three pelo trabalho) e auditoria de motion | **Incorporado adaptado** só as duas ideias, no orquestrador e em direcao_cena_motion_reels; pacote, scripts e funil comercial fora |
| Rhubarb Lip Sync (DanielSWolf), ferramenta https://github.com/DanielSWolf/rhubarb-lip-sync | MIT; dados gerados são do usuário | CLI offline que gera trilha de bocas A–H/X do áudio; reconhecedor fonético serve como primeira passagem em pt-BR | **Método e conjunto de bocas incorporados** em lip_sync_visemas_ptbr; binário só instala com sim do usuário e teste em pt-BR |
| motion-pack/motion-stack (ANVEAI) | código MIT, mídia CC0 declarada | Bake-off medido de ferramentas de vídeo quadro-exato, armadilhas de seek determinístico | Só referência; dependências e catálogo de peças/áudio fora |
| svg-character-animation (OpenMontage) | repo AGPL-3.0, frontmatter declara MIT: conflito | Conceito de timeline pausada dirigida pelo quadro | Só referência de conceito, já é prática conhecida; texto/código não copiados |
| character-rigging (PicsArt) | MIT segundo catálogo | Vocabulário de puppet cut-out, IK, visemas | Só referência; amarrada a ferramentas proprietárias que não temos |
| motion-design-studio (joeshwoa) | não confirmada | Personagem 2.5D em camadas, boca e legenda no mesmo relógio | Só conceito; MCP, scripts e fluxo de voz de terceiro fora |
| facial-and-lipsync (wisdomabeladah/summer) | MIT declarado | Ponte de mapeamento de cues para visemas 3D | Só referência; mira avatar 3D, não mascote 2D |
| live2d-agent-kit (Ariakage) | código MIT + partes GPL-3.0; Cubism Core proprietário | Mostra custo real do caminho Live2D por agente | Só referência; pesado, validado só em macOS, licença de publicação Live2D a conferir |
| ai-avatar-video (RunComfy via skills.sh) | skill MIT segundo catálogo; serviço pago | Mapa do que o mercado oferece em avatar falante | Não incorporar: custo por geração, identidade deriva, sem rig reutilizável |

Vizinhas de referência: OpenFaceFX (MIT, converte conjuntos de visemas)
e Papagayo-NG/OpenToonz (editor de lip sync Preston Blair; Papagayo
original é GPL). Úteis se um dia precisar converter trilha entre
formatos; não agora.

## 3. Ferramentas e licenças confirmadas

| Ferramenta | Papel | Licença/custo | Linux/VM sem GPU |
|---|---|---|---|
| Remotion | núcleo: composição, rig em código, legenda, render 1080x1920 30fps | grátis para indivíduo e equipe até 3 pessoas, comercial incluído; acima, licença Company paga. Não é open source | sim, CPU é o caminho normal |
| GSAP + MorphSVG/DrawSVG/SplitText | easing, morph de boca/forma, traço, texto; sempre seekado pelo quadro | desde a 3.13 (2025) tudo grátis inclusive plugins Club, uso comercial incluído; licença proprietária sem custo, não open source; restrição é não construir concorrente visual da Webflow | sim, no navegador headless |
| Lottie/dotLottie | site/app, ícone animado, mascote interativo simples | formato aberto, players MIT/Apache; arquivo de terceiro tem licença própria | sim para tocar/renderizar por seek |
| Rive | mascote interativo com state machine em produto | editor Free limitado com splash na exportação, planos pagos removem; runtimes MIT sem royalty | editor no navegador; render de vídeo em lote não é o caminho |
| Spine | rig esquelético profissional para jogo/app | pago perpétuo por pessoa; runtime só distribui quem tem licença; Essential sem malha/IK | editor tem Linux, automação limitada |
| Live2D Cubism | avatar 2.5D/VTuber a partir de ilustração | FREE comercial para vendas anuais abaixo de ¥10 milhões, com limites de modelo e exportação de vídeo 720p; PRO indie ~US$ 13/mês; SDK de publicação é licença separada | não, oficial Windows/macOS |
| After Effects + Duik Bassel | referência de método de rig (IK, controladores, overlap) | AE assinatura ~US$ 22,99/mês; Duik GPLv3 grátis comercial | não; só referência ou uso manual no Windows |
| Blender Grease Pencil/3D | cena 2.5D/3D especial, câmera, storyboard | GPL; arte produzida não vira GPL | Linux sim; sem GPU é arriscado, testar antes |
| FFmpeg | MP4 final, loudness, folha de contato, ffprobe | LGPL na base; partes como x264 podem tornar o conjunto GPL; como ferramenta externa é tranquilo | sim, ideal em CPU |
| Inkscape/Krita | arte-fonte SVG em camadas; pintura e poses | GPL | Linux sim; SVG é texto e o agente edita por código |
| OpenToonz/Synfig | autoria manual quadro a quadro, cut-out, ponte Lottie | OpenToonz BSD modificada; Synfig GPLv3 | Linux sim, GUI; não ideal para agente |
| Rhubarb Lip Sync | trilha de bocas A–H/X do áudio final | MIT | sim, CPU leve; pt-BR só no modo fonético, testar |
| Montreal Forced Aligner | tempo de palavra e fonema, modelo português | código MIT; modelo português CC BY 4.0 | sim, instalação pesada |
| Whisper | transcrição e tempo de palavra para legenda/conferência | código e pesos MIT | sim em CPU com modelo pequeno |
| MediaPipe | captura de rosto/pose/mãos, 52 blendshapes | Apache 2.0 | sim em CPU; fora do padrão porque ele não quer aparecer/gravar e biometria pede cuidado |
| three.js + VRM | avatar humanoide 3D interativo futuro | three.js e three-vrm MIT; modelo VRM tem licença própria embutida | WebGL sem GPU é frágil; não para o mascote 2D atual |

Fontes oficiais principais: Remotion licença
https://www.remotion.dev/docs/license/pricing e
https://www.remotion.dev/docs/license/faq ; GSAP 3.13 grátis
https://gsap.com/blog/3-13/ ; Rive https://rive.app/pricing ; Spine
https://esotericsoftware.com/spine-purchase ; Live2D uso comercial
https://help.live2d.com/en/other/other_14/ ; Duik
https://duik.org/guide/Bassel/license.html ; FFmpeg
https://ffmpeg.org/legal.html ; Rhubarb licença
https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/LICENSE.md

## 4. Formatos de entrega

MP4 H.264 + AAC é a entrega final de reel/Shorts/TikTok. WebM VP9 com
alfa serve overlay transparente para site/editor, não publicação.
ProRes 4444 com alfa é troca com editor humano, arquivo enorme.
Sequência PNG transparente é revisão e depuração. Lottie JSON/.lottie é
site/app. Arquivo .riv é produto interativo. GIF é prévia rápida, nunca
reel. Regra: tempo real para produto interativo, determinístico quadro
a quadro para vídeo publicado.
