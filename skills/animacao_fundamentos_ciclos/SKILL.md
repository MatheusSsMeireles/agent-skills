---
name: animacao_fundamentos_ciclos
description: Fundamentos de animação de personagem e ciclos de vida, respiração, piscar, idle, gestos, fala e andar, com timing, spacing, easing, antecipação e follow-through em números práticos para reel vertical. Use para personagem parado demais, boneco duro, ciclo idle, piscada, gesto ou atuação.
---

# Fundamentos de animação e ciclos

Skill de suporte da suíte motion_personagem_orquestrador. Ela responde
"por que esse personagem parece boneco?" e "quais tempos fazem ele
parecer vivo?", antes de qualquer ferramenta.

Ideia central: personagem vivo não é personagem se mexendo o tempo todo.
É pose clara, tempo certo e partes chegando atrasadas umas em relação às
outras.

## 1. Timing, spacing e easing

- **Timing:** quanto tempo a ação dura e onde caem os acentos. A mesma
  virada de cabeça em 6 quadros é susto; em 24 é hesitação. Timing é
  atuação, não só velocidade.
- **Spacing:** distância entre desenhos vizinhos. Apertado = lento,
  aberto = rápido.
- **Easing:** o spacing planejado no software. Linear parece elevador.
  Gesto vivo usa ease-in-out; entrada rápida com assentamento usa
  ease-out. Mover 100 em 8 intervalos com ease-in-out: cerca de 0, 4,
  16, 32, 50, 68, 84, 96, 100.
- Ordem de trabalho: poses, timing, spacing/easing, detalhe. Nunca o
  contrário.
- Pensar em segundos e exportar a 30 fps no reel. Gesto de 0,4s ≈ 12
  quadros a 30 fps. Desenho a cada 2 quadros ("on twos") lê bem em fala;
  ação rápida e câmera mexendo pedem desenho a cada quadro.

## 2. Os 12 princípios no mascote falante

1. **Squash e stretch:** deformar mantendo volume. Pouco: 3–8% em fala
   normal, até ~10–15% em acento cômico curto. Acima vira geleia e
   quebra a marca.
2. **Antecipação:** recuar antes de apontar a pata; inspirar e baixar a
   cabeça antes do "não!" enfático. Sem ela, gesto é teleporte.
3. **Staging:** uma coisa de cada vez, silhueta clara, nada importante
   atrás da cabeça. Um gesto por frase.
4. **Pose a pose:** definir poses extremas e intervalos; quadro a quadro
   só para efeito solto (orelha, bandana, pelo).
5. **Follow-through e overlapping:** cabeça para, orelhas e bandana
   continuam 2–4 quadros e assentam. É o que mais separa boneco de vivo.
6. **Slow in/slow out:** easing em tudo que é vivo; linear só para
   máquina.
7. **Arcos:** cabeça inclina em arco, pata gesticula em arco. Interpolação
   reta corta caminho e achata; corrigir com pose intermediária.
8. **Ação secundária:** piscar, inclinação leve e orelha reagindo
   enquanto fala. Secundária que chama mais atenção que a fala está
   errada.
9. **Timing:** ver seção 1.
10. **Exagero calibrado:** em tela pequena, expressão realista some.
    Sobrancelha, boca e inclinação maiores que o natural, sem deformar
    a identidade.
11. **Desenho sólido:** focinho com frente, lado e baixo coerentes;
    headset assenta sobre a cabeça, não flutua.
12. **Appeal:** clareza + personalidade consistente. Mascote que muda de
    proporção a cada cena perde appeal mesmo sendo fofo.

## 3. Ciclos com números de partida

Animação comprime a realidade. Testar e ajustar pelo peso do personagem.

| Ciclo | Ponto de partida |
|---|---|
| Respiração/idle simples | ciclo de 2–4s, assimétrico, pausa curta |
| Idle com troca de peso | 8–12s, alternando com respirações simples |
| Piscar, frequência | a cada 2–5s, relógio separado da respiração, intervalo variado, preferindo fim de frase |
| Piscar, duração | total ~0,25s: fechar rápido, segurar um instante, abrir um pouco mais devagar |
| Gesto enfático | antecipação 0,1–0,2s, gesto 0,3–0,5s, segurar 0,3–0,8s, retorno mais lento |
| Inclinação de cabeça | 0,4–0,7s até a pose, segurar, voltar em tempo diferente |
| Sim/não | 2 movimentos, segundo menor que o primeiro, orelhas atrasadas |
| Andar | a 24 fps, ~12 quadros por passo, ciclo de 1s; contato, baixo, passagem, alto |

Regras de idle:

1. Parado por mais de ~1–2s lê imagem congelada; idle exagerado lê
   boneco de posto. O meio é micro-movimento contínuo em camadas.
2. Peito move pouco, ombros menos, cabeça quase nada ou com atraso,
   extremidades viajam mais que o centro. Base plantada.
3. Respiração abaixo de ~1,5s por ciclo lê ofegante ou ansioso.
4. Loop sem emenda: último quadro predecessor plausível do primeiro;
   respiração e piscar em períodos diferentes para nunca repetir igual.
5. Assimetria sempre: duas patas espelhadas ao mesmo tempo lê robô. Uma
   lidera, a outra acompanha menos ou fica apoiada.

## 4. Atuação de fala, além da boca

Boca sozinha parece boneco; boca com atuação parece personagem. A trilha
de bocas é da skill lip_sync_visemas_ptbr; aqui entra o resto:

1. Acento da frase pede inclinação de cabeça, sobrancelha ou gesto
   junto, com o ponto mais baixo da cabeça na vogal tônica da palavra
   importante. Aceno pequeno, 2–5 graus; nada de balanço contínuo.
2. Olhar para a câmera a maior parte do tempo; desvio curto antes de
   ideia nova, olho chega antes da cabeça.
3. Orelhas seguem a cabeça com atraso de ~80–150ms; levantam em ênfase
   ou pergunta, relaxam na pausa. Orelha pequena e ereta de cachorro:
   rotação de poucos graus.
4. Antes de frase longa, inspiração visível de ~300–600ms. Vírgula pede
   respiro visual de ~150–300ms; ponto final, ~350–700ms com piscada e
   relaxamento. Boca aberta congelada entre frases é sinal de boneco.
5. Headset é peça rígida presa à cabeça, atraso zero em relação ao
   crânio, microfone nunca cobrindo a boca. Bandana é tecido: nó e
   pontas com follow-through próprio.

## 5. Diagnóstico rápido de boneco

| Sintoma | Causa provável | Correção |
|---|---|---|
| Parece imagem parada com zoom | sem idle, sem piscar, câmera disfarçando | camadas de idle + piscar em relógio próprio; tirar zoom lento |
| Movimento de robô | easing linear, tudo sincronizado | ease-in-out, atrasos entre partes, assimetria |
| Gesto some na tela | staging fraco, exagero de menos | um gesto por frase, pose maior, silhueta clara |
| Parece geleia | squash demais ou sem volume | voltar para 3–8% e compensar no outro eixo |
| Loop denuncia GIF | ciclos iguais e sincronizados | períodos diferentes, intervalo de piscar variado |
| Fala sem vida | só a boca mexe | cabeça, sobrancelha, orelha e respiração na frase |
| Ofegante/ansioso | respiração rápida ou simétrica | ciclo de 2–4s assimétrico com pausa |

## 6. Checklist

- [ ] Poses-chave primeiro, detalhe depois
- [ ] Um gesto principal por frase; secundárias não competem
- [ ] Antecipação antes do gesto; follow-through em orelha, bandana e pata
- [ ] Easing em tudo que é vivo; arcos em cabeça e pata
- [ ] Piscar em relógio próprio, intervalo variado, fora da palavra forte
- [ ] Respiração presente, assimétrica, sem ofegar
- [ ] Nenhum trecho parado acima de ~2s sem justificativa
- [ ] Loop sem emenda e sem sincronia de metrônomo
- [ ] Assistido em tamanho de celular e sem som: a emoção se entende?

Limite honesto: número de ciclo é ponto de partida de produção, não lei
da física. Personagem pesado e calmo pede tempos mais longos; personagem
esperto pede tempos curtos. Quem decide é o teste em tela pequena.
