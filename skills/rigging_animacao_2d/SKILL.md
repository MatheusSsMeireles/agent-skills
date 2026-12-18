---
name: rigging_animacao_2d
description: Montar rig 2D reutilizável de personagem ou mascote a partir da arte aprovada, com peças separadas, pivôs, hierarquia, ossos, malha, pesos, biblioteca de poses e rosto, e entrega determinística por quadro para Remotion. Use para rig de personagem, mascote articulado, puppet 2D, partes do corpo, pivô ou personagem que dobra errado.
---

# Rigging e animação 2D de personagem

Skill de suporte da suíte motion_personagem_orquestrador. Método
adaptado com palavras próprias de github.com/calesthio/generative-media-skills
(skill 2d-character-rig-animation, licença MIT), enxugado para mascote
2D simples, e conferido contra a documentação oficial de Toon Boom,
Spine e Live2D citada na base de conhecimento do orquestrador. Nenhum
script de terceiro foi executado.

Rig é marionete com pinos: a arte é cortada em peças, cada peça sabe
onde gira e quem é seu pai, e a animação vira decisão de pose por
quadro, não redesenho. Rig bom é dado revisável: parte, pai, pivô,
limites. Arquivo fechado de editor visual não combina com automação por
agente; rig em código ou em dado simples combina, porque tem diff,
revisão e volta atrás.

Pré-requisito: folha de personagem e imagem-âncora aprovadas (skill
personagem_design_consistencia). Rig não conserta personagem mal
desenhado; só articula o problema.

## 1. Escolher a técnica por responsabilidade de movimento

| Técnica | Como funciona | Forte em | Fraco em |
|---|---|---|---|
| Cut-out (trocar peças) | peças separadas giram nos pivôs; bocas, olhos e patas trocados por biblioteca | série, fala para câmera, reutilização | giro limitado, junta pode abrir, movimento duro |
| Malha/deformador | vértices com pesos dobram a arte de forma contínua | braço, orelha, focinho, respiração, virada parcial com volume | exige arte preparada e pesos bem pintados |
| Quadro a quadro | redesenhar cada quadro | giro completo, ação extrema | caro, lento, difícil corrigir timing |

Produção real mistura: cut-out como base, deformador onde dobra,
redesenho pontual onde o rig não alcança. Decidir peça a peça: peça
rígida gira, peça que dobra deforma, peça que muda de forma é trocada
por biblioteca. Não deformar o que só gira; não trocar o que dobra bem.

## 2. Preparar a arte em peças

Separar já na pose de repouso, com **sobra escondida**: a parte que fica
atrás de outra existe desenhada além da borda, senão abre buraco ao
mover.

Peças do mascote falante:

1. Corpo/tronco; barriga separada se respirar sozinha.
2. Cabeça com focinho superior e nariz juntos. Nariz que desliza quando
   a mandíbula abre é defeito número um.
3. Mandíbula separada, com interior da boca, língua e dentes inferiores;
   dentes superiores ficam no crânio.
4. Olhos com pálpebras separadas: piscar é pálpebra descendo, não olho
   encolhendo. Sobrancelhas separadas.
5. Orelhas separadas, com interior.
6. Headset como grupo rígido filho da cabeça: arco, conchas e
   microfone. Decidir o que aparece por cima da orelha e manter sempre.
7. Bandana: pescoço, nó e pontas separadas para follow-through.
8. Braços em segmentos (ombro-cotovelo, cotovelo-pata) ou peça única com
   deformador; patas com biblioteca de poses.
9. Pernas, pés e cauda separados se entrarem em quadro.

Checklist da arte antes de riggar:

- [ ] Resolução maior que a de saída; arte no tamanho final borra ao deformar
- [ ] Peças separadas com sobra escondida e fundo transparente
- [ ] Nada de sombra ou fundo grudado no personagem
- [ ] Cores e linhas conforme a folha, hex registrado
- [ ] Biblioteca de bocas, pálpebras, sobrancelhas e patas no mesmo estilo
- [ ] Pose de repouso neutra e simétrica, boca fechada, olhos abertos
- [ ] Nomes de camada consistentes desde o início
- [ ] Arquivo-fonte editável guardado, não só imagem achatada

## 3. Pivôs, hierarquia e limites

1. **Pivô no ponto anatômico da junta:** mandíbula perto da articulação
   junto à orelha; orelha na base; cabeça no pescoço, não no centro da
   cabeça; braço no ombro; antebraço no cotovelo; pata no pulso. Pivô
   errado faz a peça orbitar em vez de girar.
2. **Hierarquia pai-filho:** tronco → cabeça → orelhas, headset,
   mandíbula, olhos; tronco → braço → antebraço → pata; pescoço →
   bandana → pontas. Filho acompanha o pai e soma o próprio movimento.
3. **Limites escritos por peça:** rotação e escala permitidas, para a
   animação nunca pedir pose que quebra o desenho. Exemplo de contrato:
   cabeça inclina poucos graus para cada lado, mandíbula abre até a
   forma D e não além, orelha gira pouco e sempre atrasada.
4. **Ordem de desenho fixa:** o que fica na frente de quê em cada pose.
   Junta que abre ou peça que atravessa a outra é erro de ordem ou de
   sobra escondida, não de animação.

## 4. Ossos, malha e pesos, quando deformar

1. Osso é segmento rígido com articulação; cadeia de ossos forma o
   esqueleto. Serve para articulação previsível: braço, mandíbula.
2. Malha é polígono de vértices sobre a arte: mais vértices onde dobra
   (cotovelo, orelha, focinho), poucos onde é rígido. Fina demais
   dificulta ajustar; grossa demais só deforma grosseiro.
3. Pesos somam 100% por vértice: rígido é 100% de um osso, zona de dobra
   é gradiente entre dois. Peso mal pintado rasga, pinça ou arrasta a
   parte errada.
4. Deformador de curva serve para flexão fluida (orelha, bandana,
   cauda). Pontos de curva tendem a andar em reta entre chaves e
   encolher a forma no meio; corrigir com chave intermediária.
5. FK move a cadeia da raiz para a ponta; IK resolve a cadeia a partir
   da ponta (pata plantada, mão segurando objeto). Para mascote falando
   para a câmera, FK simples resolve quase tudo; IK entra quando a pata
   precisa ficar fixa enquanto o corpo mexe.

## 5. Biblioteca de poses e rosto

Rig reutilizável guarda biblioteca, não improvisa por cena:

1. Poses corporais: neutra, explicando, apontando, comemorando,
   pensando, apoiada.
2. Expressões da folha, com sobrancelha e pálpebra combinando.
3. Bocas A–H/X da skill de lip sync, na mesma escala e posição.
4. Patas: aberta, apontando, segurando, joinha, apoiada.
5. Cada item da biblioteca testado no tamanho final do reel: o que não
   se distingue do vizinho em tela de celular não merece existir.

## 6. Entrega determinística por quadro

Para vídeo publicado, a pose é função do número do quadro:

1. Mesmo quadro, mesma pose, em qualquer máquina e em qualquer render.
2. Nada de relógio, intervalo de tempo real, animação CSS solta ou
   aleatoriedade sem semente dentro da cena.
3. Timeline externa (GSAP e afins) entra pausada e posicionada pelo
   quadro, nunca tocando sozinha.
4. Ciclos idle, piscar e respiração têm período e fase registrados,
   para o loop ser reproduzível e revisável.
5. Render de trecho isolado para corrigir um gesto sem refazer o vídeo
   inteiro.

## 7. QA do rig antes de animar cena

- [ ] Extremos testados: boca aberta máxima, cabeça virada máxima,
      braço levantado, orelha no limite
- [ ] Nenhuma junta abre, nenhuma peça atravessa a outra, ordem de
      desenho se mantém
- [ ] Pivô gira no lugar, sem orbitar nem deslizar
- [ ] Deformação sem rasgar, pinçar ou esticar textura e pelo
- [ ] Headset firme na cabeça, microfone fora da boca em toda pose
- [ ] Loop idle sem emenda e sem sincronia de metrônomo
- [ ] Folha de contato de quadros conferida em tamanho de celular
- [ ] Personagem continua igual à folha em todas as poses

Limite honesto: rig de cut-out não vira de perfil nem faz ação extrema
sem redesenho. Prometer giro completo de rig simples é o caminho para o
boneco de papel. Onde o rig não alcança, redesenha-se a pose ou muda-se
o enquadramento.
