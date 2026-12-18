---
name: motion_personagem_orquestrador
description: Orquestrar motion design e animação de personagem, mascote, avatar de pessoa ou foto animada, escolhendo quais skills de suporte entram em cada caso e em que ordem, do roteiro ao arquivo final revisado. Use para animar personagem, mascote falante, avatar, foto que fala, lip sync, ciclo idle ou motion com personagem.
---

# Motion e personagem — orquestrador

Skill regente da suíte de animação de personagem.
Ela não anima sozinha: ela decide **o que a peça é**, **quais skills de
suporte entram** e **em que ordem**, para não usar o canhão inteiro quando
o problema é só uma boca mexendo, nem improvisar quando o problema é um
personagem inteiro falando.

Explicar sempre com a Técnica Feynman (simples, exemplo concreto) e
desenvolver com o Princípio KISS (solução mais simples que resolve).
Segurança, LGPD, consentimento, backup e permissão nunca se cortam.

Base de conhecimento da suíte, com fontes:
`references/base-conhecimento.md`, `references/fontes-e-ferramentas.md` e
`references/locais-aprender.md`, nesta pasta.

## 1. A ideia em uma frase

Personagem vivo não é personagem se mexendo o tempo todo. É pose clara,
tempo certo e partes do corpo chegando atrasadas umas em relação às
outras — como um cachorro de verdade: primeiro vira a cabeça, depois a
orelha balança e por último a bandana assenta.

Pense na peça como teatro filmado quadro a quadro: arte em partes, rig
que diz onde cada parte gira, animação que decide a pose de cada quadro,
boca que segue a voz, render que vira MP4 e revisão que confere o arquivo
final, não o projeto.

## 2. Primeiro passo: classificar o caso

Antes de qualquer ferramenta, responder por escrito, em uma linha cada:

1. **Quem aparece?** Mascote/personagem desenhado, avatar de pessoa real,
   foto de pessoa, ou ninguém (motion de texto/objeto/cena).
2. **Ele fala?** Fala com lip sync, só reage (idle, piscar, gesto), ou
   nem aparece falando.
3. **Destino e formato:** reel vertical 1080x1920 28–45s, site/app
   interativo, vinheta, sticker/loop, vídeo longo.
4. **Arte que já existe:** imagem-âncora aprovada, folha de personagem,
   peças separadas, ou nada ainda.
5. **Direitos:** arte e voz são nossas ou têm licença conferida? Se é
   pessoa real, há autorização específica registrada?

Se a resposta do item 5 for "não sei", parar e resolver isso antes de
animar. Animação bonita com direito errado continua errada.

## 3. Mapa da suíte — quando cada suporte entra

| Caso | Skills que entram, nesta ordem |
|---|---|
| Mascote/personagem falando em reel (ex.: mascote de marca) | personagem_design_consistencia (se não houver folha aprovada) → rigging_animacao_2d → lip_sync_visemas_ptbr + pronuncia_pt_br_tts → animacao_fundamentos_ciclos → direcao_cena_motion_reels → remotion_video |
| Personagem só reagindo, sem falar (idle, vinheta, loop) | personagem_design_consistencia → rigging_animacao_2d → animacao_fundamentos_ciclos → direcao_cena_motion_reels ou web_motion_gsap_lottie |
| Só a boca/fala de um personagem que já existe | lip_sync_visemas_ptbr + pronuncia_pt_br_tts → animacao_fundamentos_ciclos (atuação mínima) |
| Avatar de pessoa real | avatar_pessoa_foto_lgpd **primeiro** (consentimento e abordagem) → personagem_design_consistencia → rigging_animacao_2d → lip_sync_visemas_ptbr |
| Foto de pessoa animada | avatar_pessoa_foto_lgpd **primeiro** → rigging_animacao_2d (puppet simples) → lip_sync_visemas_ptbr se falar |
| Motion sem personagem (texto, objeto, interface, dados) | direcao_cena_motion_reels → remotion_video ou web_motion_gsap_lottie; fundamentos só se houver atuação |
| Criar personagem novo do zero | personagem_design_consistencia → rigging_animacao_2d → animacao_fundamentos_ciclos |
| Mascote interativo em site/app | personagem_design_consistencia → rigging_animacao_2d → web_motion_gsap_lottie (Lottie/Rive conforme a matriz da referência de ferramentas) |

Regra KISS: suporte que não muda o resultado não entra. Reel de texto
cinético não precisa de rig; vinheta muda não precisa de lip sync.

## 4. Ordem de produção que não volta atrás

1. **Roteiro e ensaio das palavras** (direcao_cena_motion_reels +
   remotion_video): ler em voz alta no ritmo; frase que só anuncia a
   próxima cena sai.
2. **Folha e imagem-âncora aprovadas** (personagem_design_consistencia):
   proporção, assinatura, cores com código, traços fixos × flexíveis.
   Animar antes de aprovar a folha é retrabalho garantido.
3. **Arte em peças + rig testado nos extremos** (rigging_animacao_2d):
   boca aberta máxima, cabeça virada máxima, braço levantado. Rig
   aprovado só na pose neutra não está aprovado.
4. **Voz final** (pronuncia_pt_br_tts + dicionário de pronúncia do projeto): texto
   da legenda, texto falado fonético e texto de alinhamento são três
   textos diferentes; áudio aprovado não se regenera depois da sincronia.
5. **Trilha de bocas** (lip_sync_visemas_ptbr): tempos a partir do áudio
   final, nunca do roteiro cru.
6. **Atuação e ciclos** (animacao_fundamentos_ciclos): poses primeiro,
   timing depois, easing depois, detalhe por último.
7. **Cena, câmera, legenda e som** (direcao_cena_motion_reels): regra
   visual única, zona segura, som escolhido antes de travar o corte.
8. **Render determinístico** (remotion_video): tudo função do número do
   quadro; nada de relógio, aleatoriedade sem semente ou animação CSS
   solta. Tempo real é para produto interativo; vídeo publicado é
   determinístico.
9. **Revisão do arquivo final** (checklist da seção 6) e só então
   aprovação do usuário.

## 5. Pilha mínima recomendada (KISS)

Para reel com personagem falante, a pilha que resolve sem custo de
licença e roda em Linux CPU:

1. Arte em SVG em camadas ou PNGs transparentes por parte, com pivôs e
   biblioteca de bocas.
2. Remotion como relógio oficial e render 1080x1920 a 30 fps. Grátis
   para indivíduo e equipe de até 3 pessoas; acima disso é licença paga
   — conferir antes de uso para cliente. Conferir a licença do Remotion antes de uso para cliente.
3. GSAP para easing e morph de forma, sempre posicionado pelo quadro
   (timeline pausada + seek), nunca pelo relógio. Desde a versão 3.13 o
   GSAP inteiro é gratuito, inclusive MorphSVG; continua não sendo
   open source.
4. Trilha de bocas pela rota da skill de lip sync (Rhubarb em modo
   fonético como primeira passagem é MIT, mas instalar qualquer binário
   de terceiro só com o sim do usuário e teste em pt-BR).
5. FFmpeg para MP4 final, loudness, folha de contato e validação.

Ferramentas de referência, não de pipeline diário: Rive e Lottie para
site/app interativo; Spine e Live2D para produto com animador humano ou
avatar VTuber de verdade; After Effects + Duik como referência de método
de rig; Blender para cena 3D especial. Detalhe e licenças em
`references/fontes-e-ferramentas.md`.

O ponto fraco honesto: a qualidade depende da arte em partes e do rig.
Nenhuma ferramenta inventa personagem bom a partir de uma imagem única
achatada. Imagem só = boneco recortado, em qualquer ferramenta.

## 6. Checklist de revisão do arquivo final

1. Assistir no mudo em largura de celular: promessa da abertura, prova
   do meio e motivo de lembrar no fim, em uma frase cada.
2. Personagem igual à folha: proporção, assinatura, cores. Exemplo de mascote com acessório: headset firme na cabeça, microfone fora da boca, bandana
   com atraso próprio, pelagem branca com contraste do fundo.
3. Boca: fechamentos P/B/M de verdade, F/V com dentes, O/U arredondado,
   nenhum M final de sílaba fechando a boca, nenhuma forma durando
   menos de 2 quadros, boca chegando ~1 quadro antes do som.
4. Vida: piscar em relógio próprio, respiração presente sem ofegar,
   nenhum trecho parado acima de ~2s sem justificativa, loop sem emenda.
5. Som: voz na frente da trilha, entendível em mono/caixa do celular,
   silêncio intencional no lugar certo.
6. Legenda baixa em blocos de 2–4 palavras, dentro da zona segura, sem
   cobrir a boca; grafia fonética nunca vira legenda.
7. ffprobe: 1080x1920, duração, fps e áudio conferidos. Fechamento
   parado de 1–1,5s com a marca original do perfil certo, sem misturar
   pessoal com empresa.
8. Conteúdo de IA agenda normalmente; lembrar de marcar como IA no
   aplicativo depois de ir ao ar.

## 7. Limites honestos

1. Se já existe um padrão aprovado de personagem falante, esta suíte existe para fechar o gap com método, em teste pequeno e revisado — não para improvisar animação abaixo do padrão e apresentar como pronta. Peça abaixo do padrão se diz abaixo do padrão.
2. Avatar fotorrealista de pessoa falando qualquer texto, perfeito e sem
   revisão, não existe hoje em pipeline simples. Ou claramente
   estilizado, ou perfeitamente humano; o meio do caminho é o vale da
   estranheza.
3. Lip sync automático em pt-BR acerta ritmo e aberturas, mas
   fechamentos e arredondamentos pedem revisão. Prometer sincronia
   perfeita sem conferir é mentira.
4. Ele não gosta de aparecer nem de gravar: nada nesta suíte cobra
   bastidor real, foto ou vídeo gravado dele. Captura facial de atuação
   é opcional e fora do caminho padrão.
5. Sem promessa de ganho, retenção ou venda. Animação boa ajuda a prova
   a ser vista; não substitui prova.

## 8. Como registrar aprendizado

Toda peça nova que funcionar ou falhar vira anotação curta: o que foi
testado, tempos que funcionaram, onde a boca errou, qual ciclo denunciou
loop. Repertório se guarda como tempo e função, nunca copiando cena, texto
ou arte de outro. Formato só vira modelo reutilizável depois de funcionar em
2 temas diferentes, medido contra a mediana da própria conta.
