---
name: lip_sync_visemas_ptbr
description: Sincronizar boca de personagem ou mascote com narração em português brasileiro, com folha de 9 visemas, tabela fonema para visema pt-BR, timing de fechamento e coarticulação, rotas de tempo a partir do áudio e checklist de revisão. Use para lip sync, boca falando, visema, mascote falante ou sincronizar fala.
---

# Lip sync e visemas em pt-BR

Skill de suporte da suíte motion_personagem_orquestrador. Conjunto de
bocas e método adaptados com palavras próprias do padrão Rhubarb Lip
Sync (github.com/DanielSWolf/rhubarb-lip-sync, licença MIT) e do
conjunto clássico Preston Blair, com tabela fonética do português
brasileiro. Nenhum binário foi instalado; instalar ferramenta de
terceiro só com o sim do usuário e teste em pt-BR.

Ideia central, do jeito Feynman: **fonema é o som que o ouvido escuta;
visema é a foto que o olho vê.** P, B e M são sons diferentes com a
mesma foto: lábios fechados. Por isso não precisamos de 40 bocas.
Precisamos de poucas bocas bem escolhidas, no tempo certo, com o resto
do rosto atuando junto.

Pré-requisitos: personagem com folha aprovada e mandíbula separada no
rig (skills personagem_design_consistencia e rigging_animacao_2d) e voz
final calibrada pela pronuncia_pt_br_tts com o dicionário de pronúncia do projeto.
Boca se sincroniza com o áudio final, nunca com o roteiro cru, e áudio
aprovado não se regenera depois da sincronia.

## 1. Folha de bocas: 9 formas bastam

Padrão A–H + X. Mínimo absoluto é A–F; o recomendado para o mascote é o
conjunto completo de 9. Mais que 10–12 em tela de celular vira
tremedeira, não qualidade.

| Código | Sons | Desenho |
|---|---|---|
| A | P, B, M | fechada, leve pressão entre os lábios |
| B | maioria das consoantes, I | levemente aberta, dentes juntos |
| C | É, E aberto | aberta média e larga |
| D | A aberto | bem aberta, mandíbula no máximo do rig |
| E | O, Ó | arredondada média |
| F | U, W, "ou" | biquinho pequeno e projetado |
| G | F, V | dentes superiores no lábio inferior ou na borda da mandíbula |
| H | L longo | aberta com ponta da língua atrás dos dentes |
| X | silêncio, pausa | fechada e relaxada |

Emoção é camada sobre a forma, não visema novo: a trilha escolhe a
forma, a emoção deforma levemente a forma escolhida. Regra de leitura:
boca que não se distingue da vizinha no tamanho final do reel não
merece existir.

## 2. Tabela fonema pt-BR para visema

### Vogais orais e reduções átonas

| Som | Exemplo | Visema |
|---|---|---|
| /a/ | amor, pato | D |
| /ɐ/ final fraco | casa, fala | C suave, nunca D cheio |
| /ɛ/ | pé, café | C |
| /e/ | vê, mesa | C fechando para B |
| /i/ | vida | B |
| /ɔ/ | ótimo, pó | E aberto |
| /o/ | ovo, bolo | E |
| /u/ | uva, tudo | F |

Reduções finais obrigatórias: -a vira vogal fraca (C suave), -e vira /i/
(B), -o vira /u/ curto (F). "Gato" termina em biquinho rápido, não em O
aberto; "gente" termina em /i/.

### Vogais nasais: a armadilha do português

Vogal nasal usa a boca da oral correspondente, um pouco menos aberta.
Quem faz a diferença é o nariz, e nariz não se desenha na boca.

| Som | Exemplos | Visema |
|---|---|---|
| /ɐ̃/ | maçã, campo, canto | C |
| /ẽ/ | tempo, cento | C para B |
| /ĩ/ | limpo, lindo | B |
| /õ/ | ombro, ponte | E |
| /ũ/ | mundo, algum | F curto |

**Regra de ouro: M/N final de sílaba não fecha a boca.** Em "bem",
"falam" e "também" não há fechamento de lábios no fim; o M só nasaliza
a vogal. Fechar a boca em todo M escrito é o erro número um de lip sync
em português feito por tabela de letras. Exceção: M/N antes de P/B vira
fechamento de verdade, com A rápido antes do P/B.

### Ditongos são viagem entre duas bocas

A segunda parte é curta: chegar nela no fim e não segurar. Exemplos:
pai D→B, peixe C→B, oi E→B, pau e mal D→F, eu C→F, viu B→F, muito
F→B, pão e falam C→F nasal com a primeira parte mais longa, mãe C→B
nasal, põe E→B nasal, bem C→B nasal sem fechar no M. "Ou" no Brasil
costuma virar só /o/: fica em E.

### Consoantes

| Som | Exemplos | Visema e observação |
|---|---|---|
| /p b m/ | pato, bola, mesa | A, fechamento obrigatório e visível |
| /f v/ | faca, vaca | G, dentes no lábio |
| /t d/ | teto, dedo | B |
| /tʃ dʒ/ | tia, dia, gente | B com leve projeção; T/D antes de som /i/ palataliza |
| /k g/ | casa, gato, queijo, guerra | B/C; garganta invisível, boca segue a vogal vizinha |
| /s z/ | sapo, casa, zebra, passo | B, dentes juntos |
| /ʃ ʒ/ | chave, xícara, jeito, gente | B arredondando para E |
| /n/, /ɲ/ nh | nervo, sonho | B |
| /l/ inicial | lua, bola | H se longo e tônico, senão B |
| /l/ fim de sílaba | sal, alto, Brasil | vocaliza para /w/: vai para F, nunca H |
| /ʎ/ lh | filho, olho | B/H leve, como "li" rápido |
| /ɾ/ r fraco | caro, para, prato | B; toque rápido, quase nunca merece boca própria |
| /ʁ/ r forte | rato, carro, honra | B/C; boca antecipa a vogal seguinte |
| r de fim de sílaba | porta, falar | B suave ou nada; varia por região |
| /j/, /w/ | iate, quando, água | B e F, semivogais curtas |

Dígrafos são duas letras e um som só, logo uma boca só: ch, lh, nh, rr,
ss, sc, sç e xc conforme a tabela. Qu/gu antes de e/i tem U mudo; antes
de a/o o U soa e entra F curto antes da vogal. A letra X tem quatro
sons (xícara, exame, texto, táxi) e todos caem em B: X nunca vira boca
própria, quem decide é o som.

## 3. Coarticulação simplificada

Boca de verdade antecipa o som seguinte e atrasa a saída do anterior:

1. Vogal manda, consoante visita: a boca passa a maior parte do tempo
   nas vogais.
2. Não trocar de boca para fonema menor que ~50–60ms, salvo fechamento
   A e formas G/F, que o olho procura.
3. Arredondar cedo: antes de O/U/W, começar a arredondar um quadro
   antes, ainda na consoante.
4. Fechar cedo: o A de P/B/M entra 1–2 quadros antes da explosão.
5. Sílaba tônica abre mais; sílaba fraca abre 0,6–0,8 da forma, sem
   trocar de desenho.
6. Consoante invisível entre vogais muitas vezes é só a viagem de uma
   vogal à outra.

## 4. Timing que o olho perdoa

Boca atrasada, com o som saindo antes de a boca mexer, é percebida
rápido; boca adiantada é perdoada por mais tempo. Preset inicial para
testar e ajustar, não lei:

| Parâmetro | Valor inicial |
|---|---|
| Boca antes do som | 30–50ms, cerca de 1 quadro a 30 fps |
| Fechamento P/B/M antes da explosão | 40–80ms |
| Transição entre formas | 60–90ms de mistura |
| Duração mínima de forma | 2 quadros |
| Fundir cues menores que | 50–60ms, salvo A, G e F |
| Pausa para repouso X | silêncio a partir de 250ms; entre 120–250ms só relaxar em direção a X |
| Trocas de boca | mirar 6–10 por segundo; mostrar todos os fonemas é tremedeira |

Cuidado com o significado do tempo: cue é o início da forma na tela, e
o adiantamento se aplica uma vez só, num lugar só do pipeline. Aplicar
duas vezes fecha a boca cedo demais.

Master em 30 fps para reel, com todas as cues quantizadas para a grade
final antes de renderizar. Misturar grade de tempo quebra a sincronia.

## 5. Rotas para obter os tempos, em ordem

1. Tempos nativos do TTS, se a voz usada entregar.
2. Alinhamento forçado em português: Montreal Forced Aligner tem modelo
   português e entrega tempo de palavra e fonema; instalação pesada.
   UFPAlign é alternativa só pt-BR.
3. Rhubarb em modo fonético como primeira passagem: rápido, MIT, acerta
   ritmo e aberturas; fechamentos e arredondamentos pedem correção.
   O reconhecedor PocketSphinx dele é só inglês: fora do pt-BR.
4. Tempo de palavra (Whisper e afins) dividido proporcionalmente por
   sílabas: serve para legenda e aproximação, não para fonema fino.
5. Amplitude/volume só como último recurso e modulador de abertura da
   mandíbula, nunca como escolha de forma: volume não sabe fechar para
   M nem arredondar para U.

Licença de código não é licença de modelo: conferir os dois antes de
embutir ferramenta em produto. Ferramenta GPL pede atenção redobrada se
um dia for distribuída junto.

MVP enxuto recomendado: 9 bocas + primeira passagem automática +
correção manual só de A, G e F. Se a precisão incomodar, trocar a fonte
de tempos mantendo tabela e preset: muda o relógio, não muda o desenho.

## 6. Boca em focinho de cachorro

Focinho não é boca humana pequena. Cachorro articula a mandíbula como
dobradiça:

1. Focinho superior, nariz e bigodes parados. Só mandíbula e bochecha
   articulam, girando no pivô perto da orelha.
2. Linha da boca visível de frente, escura e limpa; mancha do pelo longe
   da boca para só a boca mudar naquela região.
3. Interior simples e escuro; língua baixa e achatada, só nas aberturas
   grandes e no H. Língua pendurada é pose de calor, não de fala.
4. Dentes simplificados: faixinha superior e, se o estilo pedir, dois
   caninos pequenos. Nada de arcada humana completa.
5. G vira faixinha de dentes encostando na borda da mandíbula. F é
   abertura estreita com focinho levemente projetado, não biquinho
   humano gigante.
6. Headset firme na cabeça e microfone fora da boca em toda forma.

Atuação que acompanha, detalhada na skill de fundamentos: piscar nas
pausas sem metrônomo, cabeça acenando na ênfase, orelhas atrasadas,
respiração antes de frase longa e boca em X entre frases.

## 7. Pipeline com TTS: três textos, três empregos

| Texto | Conteúdo | Quem usa |
|---|---|---|
| Legenda | ortografia correta | tela |
| Falado | grafia fonética de pronúncia, tônica forçada, siglas e números por extenso | voz |
| Alinhamento | o que foi realmente falado, na forma que o alinhador entende | ferramenta de tempo |

A grafia inventada para a voz pode não existir no dicionário do
alinhador; alinhamento usa forma canônica ou fonemas. Manter um
identificador por palavra ligando os três textos, para a legenda acender
na palavra certa mesmo com grafias diferentes. Grafia fonética nunca
vira legenda.

Etapas: roteiro em frases curtas com pausa e ênfase marcadas; texto
falado conferido no dicionário de pronúncia do projeto; TTS frase por frase com
identificador guardado; tempos pela rota da seção 5; fonemas com
reduções, L vocalizado, palatalização e nasal sem fechamento; mapa para
visemas com coarticulação; quantização a 30 fps com mínimo de 2 quadros
e adiantamento de 1 quadro; camada de atuação; prévia e revisão;
render com legenda do texto de legenda.

Frase de teste para calibrar o conjunto:
"O papai comprou pão, café e ovo. A vovó viu o cachorro, chamou o filho
e falou: vem cá, meu bem, que hoje tem bolo, suco e queijo."
Ela cobre P/B/M, F/V, nasais, ditongo nasal, ch, lh, rr, L vocalizado,
T/D palatalizado e pausas.

## 8. Checklist de revisão

- [ ] Áudio final é o mesmo que foi sincronizado
- [ ] Todo P/B/M fecha de verdade, 1–2 quadros antes da explosão
- [ ] F/V mostra dentes (G), O/U/W arredonda (E/F) começando na consoante anterior
- [ ] Nenhum M/N final de sílaba fecha a boca; L final vira F
- [ ] Nenhuma boca dura menos de 2 quadros; sem tremedeira em fonema curto
- [ ] Boca chega ~1 quadro antes do som, nunca atrasada
- [ ] Pausa a partir de 250ms volta para X; frase longa começa com respiração
- [ ] Piscar nas pausas, olho vivo, orelha atrasada, cabeça só na ênfase
- [ ] Nariz e focinho superior parados; só mandíbula e bochecha articulam
- [ ] Legenda com ortografia correta; fonética só no texto falado
- [ ] Assistido com som, sem som e em câmera lenta nos fechamentos
- [ ] Em tamanho real de celular, as 9 bocas se distinguem

Limite honesto: sincronia automática em pt-BR é primeira passagem, não
entrega. Sem revisão de fechamentos, o resultado denuncia boneco em
poucos segundos, principalmente em close.
