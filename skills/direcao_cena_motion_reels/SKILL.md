---
name: direcao_cena_motion_reels
description: Dirigir cena de motion e reel com ou sem personagem, com regra visual única, staging, câmera, zona segura, legenda, som antes do corte, escolha de stack e auditoria de motion. Use para dirigir reel animado, cena com mascote, motion sem personagem, enquadramento, câmera ou revisão de ritmo.
---

# Direção de cena e motion para reels

Skill de suporte da suíte motion_personagem_orquestrador. Ela cuida da
cena inteira: o que o olho vê primeiro, onde o personagem vive no
quadro, como a câmera se comporta, onde a legenda mora e como o som
amarra o corte. A matriz de escolha de stack e a auditoria de motion
foram adaptadas com palavras próprias de ideias do catálogo
frankxai/awesome-motion-design-agent-skills (CC0-1.0); o método de
direção e revisão conversa com a seção já incorporada do Cinetic Studio
na skill remotion_video, que continua mandando nos 23 motions e no
rodízio de modelos.

## 1. Antes da cena: promessa, prova e regra visual

1. Ensaio só das palavras: ler o roteiro em voz alta no ritmo do vídeo,
   sem imagem. Se só ouvindo não dá para explicar para um amigo, o
   roteiro volta. Cortar frase que só anuncia a próxima cena.
2. Gancho com prova, erro, resultado ou conflito nos 3 primeiros
   segundos, na imagem, no texto da tela e na narração ao mesmo tempo.
3. Uma regra visual única por vídeo, desenvolvida de 2–3 jeitos, em vez
   de trocar de efeito a cada cena. A regra serve à prova e nunca a
   substitui: cena de IA é metáfora ou transição; prova de ferramenta,
   sistema, documento ou LGPD continua em tela real, número real ou
   checklist.
4. Staging: uma ideia por cena, um gesto principal por frase, silhueta
   clara, nada importante atrás da cabeça do personagem. Se duas coisas
   se mexem chamando atenção, o olho não sabe onde olhar.
5. Mudança visual a cada 2–4s seguindo a ideia ou o clique, não por
   relógio. Nada de imagem fixa com zoom lento disfarçando cena parada.

## 2. Enquadramento e zona segura

Reel vertical 1080x1920, faixa principal de 28–45s:

1. Caixa útil aproximada de 950x979px a partir de ~269px do topo,
   mantendo livres topo, base e laterais para a interface. Rosto, boca,
   gesto principal e prova vivem dentro dela.
2. Personagem em plano médio, rosto no terço superior da caixa, patas
   ou mãos sem sair pelas laterais nem invadir a legenda. Olhar para a
   lente quando fala com o público.
3. Legenda baixa em blocos de 2–4 palavras, palavra-chave destacada,
   rodapé a ~280px da borda de baixo, dentro da área segura e sem cobrir
   boca nem prova. Grafia da legenda é a correta; texto fonético é só
   da voz.
4. Fundo com contraste para o personagem: pelagem branca não vive sobre
   fundo clarinho. Fundo simples quando o personagem atua; fundo rico
   só quando ele não compete com a fala.
5. Marcas separadas sempre: cada perfil ou empresa usa a própria identidade visual, sem misturar paletas, mascote ou assinatura entre marcas.

## 3. Câmera que ajuda, não que enfeita

1. Câmera parada é o padrão de fala para o público. Movimento de câmera
   precisa de motivo: aproximar da prova, seguir o gesto, revelar o
   antes e depois.
2. Zoom e pan seguem o ponto importante (clique, trecho do documento,
   boca no fechamento), com easing e assentamento. Zoom contínuo sem
   destino é o novo zoom lento de imagem fixa.
3. Corte seco marca virada; transição suave marca continuidade. Corte
   sem intenção e frame preto ou repetido são erro de revisão.
4. Personagem e câmera não se mexem forte ao mesmo tempo: um lidera, o
   outro acompanha pouco, senão o olho perde o rosto.
5. Fechamento parado de 1–1,5s com a marca original do perfil certo,
   tempo de registrar quem fez e, em checklist, tirar o print.

## 4. Som antes de travar o corte

1. Trilha e efeitos escolhidos antes do corte final. A virada do vídeo
   ganha marca sonora pensada e pelo menos um silêncio intencional
   entra de propósito, geralmente antes da prova ou do fechamento.
2. Só áudio com direito de uso conferido para o destino. Catálogo de
   música ou efeito de terceiro sem conferência por vídeo não entra, em
   perfil pessoal nem de empresa.
3. Voz sempre na frente da trilha; conferir em mono e na caixa pequena
   do celular. Se a palavra-chave não se entende sem fone, a mix volta.
4. Boca, legenda e som no mesmo relógio: um único tempo mestre manda
   nos três. Sincronia conferida no arquivo final, não no projeto.

## 5. Escolha de stack pelo trabalho

| Trabalho | Stack | Por quê |
|---|---|---|
| Reel publicado com personagem falante | arte em camadas + Remotion + GSAP seekado + trilha de bocas + FFmpeg | determinístico por quadro, roda em CPU, custo de licença zero no tamanho atual |
| Motion de texto, dados e interface em vídeo | Remotion ou GSAP seekado | texto e dado são código, não desenho |
| Mascote em site ou app reagindo a clique | Lottie para loop simples; Rive para estado e interação | tempo real é produto interativo, não vídeo |
| Cena 3D ou câmera 2.5D especial | Blender como clipe dentro do Remotion | especial, não motor diário; sem GPU exige teste |
| Avatar VTuber operado ao vivo | Live2D, manual, licença conferida | outro produto, fora do pipeline automatizado |
| Jogo ou app com personagem esquelético | Spine com licença, se houver animador | runtime e editor pagos só se pagam com produto |
| Edição simples de vídeo já gravado | FFmpeg | corte e legenda não precisam de motor de animação |

Regra: tempo real para produto interativo, determinístico quadro a
quadro para vídeo publicado. Licenças e limites de cada ferramenta
estão na referência de ferramentas do orquestrador. Conferir a licença do Remotion antes de uso para cliente.

## 6. Auditoria de motion antes de entregar

1. Assistir no mudo em largura de celular: promessa, prova e motivo de
   lembrar em uma frase cada.
2. Revisão de ritmo na folha de quadros: trecho parado acima de ~2s ou
   aperta ou tem justificativa escrita. Comparar a janela mais parada
   com a mais viva do próprio vídeo.
3. Teste determinístico: renderizar o mesmo trecho duas vezes e conferir
   que o quadro escolhido é idêntico. Se muda, há relógio ou
   aleatoriedade vazando na cena.
4. Movimento reduzido desenhado, não só desligado: quando a peça for
   para site ou app, a versão calma continua contando a mesma história.
5. Som, legenda e boca no mesmo relógio; fechamentos de boca conferidos
   em câmera lenta quando houver personagem falante.
6. ffprobe do arquivo final: resolução, duração, fps e áudio. Só depois
   vai para aprovação do usuário; conteúdo de IA agenda normalmente, com
   lembrete de marcar como IA no aplicativo depois de ir ao ar.
7. Estudo de referência com registro quando um formato funcionar:
   tempos de leitura e viradas anotados, sem copiar cena. Formato só
   vira modelo reutilizável depois de funcionar em 2 temas diferentes,
   medido contra a mediana da própria conta.

## 7. Checklist de cena

- [ ] Ensaio das palavras aprovado antes da voz
- [ ] Gancho com prova nos 3 primeiros segundos
- [ ] Regra visual única desenvolvida de 2–3 jeitos
- [ ] Um gesto principal por frase, staging limpo
- [ ] Rosto, boca, gesto e prova dentro da zona segura
- [ ] Legenda baixa legível sem cobrir boca nem prova
- [ ] Câmera com motivo, sem zoom lento disfarçado
- [ ] Som escolhido antes do corte, licença conferida, voz na frente
- [ ] Stack escolhida pelo trabalho, licença conferida
- [ ] Auditoria feita no arquivo final, não no projeto

Limite honesto: direção boa não salva roteiro fraco nem prova ausente.
Se a cena precisa de efeito para parecer interessante, o problema
costuma estar na promessa ou na prova, não no motion.
