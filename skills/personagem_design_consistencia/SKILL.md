---
name: personagem_design_consistencia
description: Criar personagem ou mascote legível em tela pequena e manter o mesmo personagem em todas as cenas, com folha de personagem, turnaround, expressões, bocas, patas, proporções, cores e imagem-âncora. Use para criar mascote, redesenhar personagem, folha de personagem ou corrigir personagem que muda a cada vídeo.
---

# Criação de personagem e consistência

Skill de suporte da suíte motion_personagem_orquestrador. Ela responde
"quem é esse personagem e como ele continua sendo ele em toda cena?".
Sem isso, rig e lip sync só animam um estranho diferente a cada vídeo.

Regra da casa: marca e mascote oficiais nunca se redesenham por conta
própria. Personagem novo ou mudança de personagem existente passa pela
aprovação do usuário na folha e na imagem-âncora antes de animar.

## 1. Legível em tela pequena

O reel é assistido em celular, muitas vezes sem som e com o dedo pronto
para rolar. Design bom aqui é design que sobrevive pequeno:

1. **Teste da silhueta:** preencher de preto. Se reconhece quem é e onde
   estão braços, pernas e orelhas, funciona. Se vira mancha, detalhe
   interno não salva.
2. **Teste do thumbnail:** reduzir a tamanho de ícone. O que sobrevive —
   forma da cabeça, massa geral, traço-assinatura — é o personagem.
3. **Formas simples e contrastadas:** cabeça grande e corpo pequeno,
   focinho curto, orelha grande. Redondo lê amigável, quadrado lê firme,
   triangular lê dinâmico ou perigoso.
4. **Um traço-assinatura forte** vale mais que cinco detalhes. No
   Exemplo: mascote com headset, bandana e pelagem branca. Proteger esses três
   em toda cena, pose e ferramenta.
5. Poucas cores, uma dominante e um acento perto do rosto. Testar em
   escala de cinza: contraste não pode depender só de cor. Pelagem
   branca pede fundo com contraste e contorno ou sombra que separe.
6. Contorno e detalhe com parcimônia: cada linha é remexida em todo
   quadro e vira ruído em tela pequena.

## 2. Folha de personagem (model sheet)

Documento de produção que qualquer pessoa ou ferramenta consulta para o
personagem sair igual sempre. Mínimo viável antes de animar:

1. **Turnaround:** frente, 3/4 e perfil no mínimo; padrão 5 vistas com
   3/4 costas e costas. Mesma escala, guias horizontais alinhando topo
   da cabeça, olhos, focinho/boca, queixo, ombros, cintura e patas. Sem
   perspectiva: mesma altura em todas as vistas.
2. **Construção:** o personagem reduzido a formas básicas (esferas,
   caixas, cilindros), mostrando como monta e como gira.
3. **Expressões:** mínimo 5 (neutra, alegre, triste, brava, surpresa);
   ideal 6–8 com dúvida, determinado e "explicando". Mesmo tamanho de
   cabeça, volume do crânio travado mesmo de boca aberta.
4. **Bocas/visemas:** o conjunto de 9 da skill lip_sync_visemas_ptbr, na
   mesma escala e posição.
5. **Mãos/patas:** aberta, apontando, segurando, joinha, apoiada. Pata é
   onde mascote antropomórfico mais denuncia improviso.
6. **Poses características:** 2–3 poses de ação típicas (explicando,
   comemorando, pensando) mostrando como o corpo dobra.
7. **Proporções medidas:** altura em "cabeças" registrada em número.
   Mascote fofo costuma viver entre 2,5 e 4 cabeças; herói humano, 7–8.
8. **Cores com código hex:** pelagem, focinho, interior da boca, bandana,
   headset, olhos. Evita deriva de cor entre cenas e ferramentas.
9. **Traços fixos × flexíveis:** lista escrita do que nunca muda (formato
   da orelha, posição da bandana, cor, assinatura) e do que pode variar
   (pose, expressão, ângulo). É a parte mais útil da folha para geração
   por IA e para conferir cena nova.

## 3. Imagem-âncora e consistência entre cenas

1. Aprovar **uma imagem-âncora**: frente ou 3/4, pose neutra, fundo
   limpo, luz neutra. Tudo deriva dela.
2. Gerar cada cena do zero com descrição solta é receita de personagem
   diferente a cada vídeo. Cena nova nasce da âncora e da folha, com os
   traços fixos repetidos na instrução.
3. Conferir contra a folha **antes** de animar, não depois: proporção,
   assinatura, cores, posição de acessórios.
4. Pose ou expressão aprovada vira biblioteca reutilizável. Não
   redesenhar o que já foi aprovado.
5. Guardar arquivo-fonte editável em camadas, não só imagem achatada.
   Imagem achatada não vira rig bom depois.

## 4. Mascote em reel vertical

1. Caixa útil aproximada de 950x979px a partir de ~269px do topo em
   1080x1920, mantendo livres topo, base e laterais para a interface.
   Rosto, boca e gesto principal dentro dela.
2. Plano médio: cabeça e tronco, rosto no terço superior da caixa,
   patas gesticulando sem sair pelas laterais nem invadir a legenda.
3. Olhar para a lente, não para o centro da tela. Desvio de poucos
   graus já lê "olhando para o lado".
4. Headset acompanha a cabeça como peça rígida; microfone nunca cobre a
   boca. Bandana é tecido com atraso próprio.
5. Marcas separadas: mascote da empresa vive nas cores da empresa;
   no perfil pessoal, só dentro de moldura da empresa, como já é regra
   da casa. Nunca misturar kit pessoal com kit da empresa.

## 5. Erros que denunciam improviso

| Erro | Correção |
|---|---|
| Proporção muda a cada cena | folha com medida em cabeças + conferência antes de animar |
| Acessório flutua ou some | assinatura na lista de traços fixos; headset filho da cabeça no rig |
| Cor deriva entre vídeos | hex registrado na folha, conferido na exportação |
| Expressão some no celular | exagero calibrado e teste em thumbnail |
| Pata deformada segurando objeto | biblioteca de patas desenhada, não improviso por cena |
| Personagem bonito parado, estranho falando | folha inclui bocas e expressões de fala, não só pose de capa |

## 6. Checklist de aprovação da folha

- [ ] Silhueta e thumbnail reconhecíveis
- [ ] Turnaround alinhado por guias, mesma escala
- [ ] Expressões e bocas completas, crânio com volume travado
- [ ] Patas desenhadas nas poses de uso real
- [ ] Proporção em número e cores em hex registrados
- [ ] Traços fixos × flexíveis escritos
- [ ] Imagem-âncora aprovada pelo usuário
- [ ] Arquivo-fonte em camadas guardado

Limite honesto: folha boa não garante animação boa; ela garante que a
animação, boa ou ruim, seja do mesmo personagem. Atuação é da skill de
fundamentos; movimento das peças é da skill de rigging.
