---
name: historia_60s
description: Criar história animada curta de cerca de 60 segundos em vídeo vertical, com roteiro em cenas, folha de personagem, prompts por cena, narração em português e montagem com ffmpeg. Use para historia em 60 segundos, video curto de historia, lenda animada, fato curioso narrado, golpe famoso em video, conto animado curto.
---

# História em 60s

Método para transformar uma história curta — lenda, fato curioso, caso
real com virada — em vídeo vertical de cerca de um minuto, com cenas
geradas por IA e narração contínua. A peça vive de três coisas: gancho
rápido, personagem reconhecível do início ao fim e sincronia entre
fala, legenda e troca de cena.

## Quando usar

- Vídeo curto narrado para redes sociais, em que a história é o produto.
- Não use para anúncio de serviço, tutorial passo a passo ou checklist
  salvável; esses formatos pedem outra estrutura.

## Formato

- 8 a 12 cenas, total perto de 60 segundos (teto prático de 75).
- Roteiro de 140 a 160 palavras, frases curtas, uma ideia por frase.
- Vertical 9:16 como padrão; o plano de cenas aceita outros formatos.

## Estrutura do roteiro

1. **Gancho:** a primeira frase é o momento mais forte da história, sem
   apresentação e sem "neste vídeo". Precisa caber em até 4 segundos.
2. **Quem é:** nome ou papel, época e o que a pessoa quer ou perdeu.
3. **Subida:** cada frase empurra a próxima; nada de cena decorativa.
4. **Virada no meio:** o fato que ninguém espera.
5. **Desfecho concreto:** data, lugar ou número que fecha a história.
6. **Pergunta final de dois lados**, terminando com "?", fácil de
   responder nos comentários.

## Fato e dramatização

- Datas, nomes e números só entram conferidos em fonte confiável.
  Estimativa se apresenta como estimativa.
- Fala de personagem e detalhe de cena podem ser dramatizados, desde
  que isso fique registrado no plano de cenas.
- Violência só sugerida, nunca gráfica. Pessoa real identificável não
  vira personagem de perto: use um personagem genérico da época.

## Personagem consistente

- Quem aparece em duas ou mais cenas ganha uma **folha de personagem**
  antes das cenas: frente, perfil e costas, corpo inteiro, fundo liso,
  sem texto. A folha vai anexada em toda cena daquele personagem.
- Além da folha, a **descrição física fixa** (idade, rosto, cabelo,
  roupa, objeto marcante) é repetida inteira em cada prompt. As duas
  camadas juntas seguram a identidade; uma só costuma falhar.
- **Regra do rosto:** em cena com voz de narrador, nada de close de
  frente — o gerador tende a colocar a voz na boca do personagem.
  Prefira plano médio ou aberto, perfil ou 3/4, boca fechada, com o
  personagem fazendo alguma coisa. Costas e silhueta em no máximo um
  terço das cenas, senão o vídeo esfria.
- Fala de personagem: no máximo duas no vídeo, uma frase curta cada,
  e só quem fala aparece no quadro.
- Cada prompt é completo e independente: personagem, estilo, imagem
  limpa (sem texto nem marca em objetos) e áudio. Cena que sair errada
  se refaz sozinha, sem depender das outras.
- Varie o plano (aberto, médio, detalhe); nunca dois iguais seguidos.

## Narração em português

- Nunca mande o roteiro cru para a voz. Monte um texto falado separado
  da legenda: siglas soletradas ou escritas como se pronunciam,
  números por extenso quando a leitura tropeça, nomes estrangeiros com
  grafia fonética.
- Confira a pronúncia das palavras difíceis antes de gerar o áudio, e
  ouça o resultado inteiro antes de montar.
- Ritmo de referência: cerca de 2,5 palavras por segundo. Cena com
  mais de 24 palavras não cabe num clipe curto; divida.

## Produção com os scripts

Os scripts ficam em `scripts/` e usam só Python 3 e ffmpeg.

1. Escreva o plano em `cenas.json`: `titulo`, `formato`, `estilo`,
   `personagens` (nome curto em minúsculas e descrição fixa) e
   `cenas`, cada uma com `narracao`, `imagem`, `movimento` e `som`.
   Nos textos de imagem e movimento, cite personagens como `{nome}`.
   O campo `voz` é opcional: `narrador` (padrão) ou o nome de quem fala.
2. Rode `python3 scripts/pacote.py cenas.json --saida pacote/`. Ele
   valida o plano (fala longa demais, close de rosto em cena de
   narrador, gancho lento, pergunta final) e gera `prompts.md`,
   `roteiro.txt`, `tempos.md` e `legendas.srt`. Erro trava a geração:
   corrija o plano e rode de novo.
3. Gere as folhas de personagem e depois as cenas, salvando como
   `cena01.mp4`, `cena02.mp4`... numa pasta de mídia.
4. Grave ou gere a narração a partir de `roteiro.txt`, já com o texto
   falado ajustado.
5. Monte com `python3 scripts/montar.py cenas.json midia/ video.mp4
   --audio narracao.mp3`. Os tempos das cenas são reescalados para a
   duração real da voz. `--musica trilha.mp3` põe fundo baixo e
   `--legenda pacote/legendas.srt` grava a legenda na tela.

## Sincronia é a trava de qualidade

Antes de considerar o vídeo pronto, assista conferindo frase a frase:
a fala, a legenda, o texto da tela e a troca de cena precisam andar
juntos, sem fala adiantada nem atrasada, sem texto escapando da área
segura e com a narração presente do início ao fim. Se algo dessincronizar,
corrija a janela da cena e remonte; não entregue "quase pronto".

## Checklist final

- [ ] Gancho nos 3 primeiros segundos, sem enrolação
- [ ] 8 a 12 cenas, nenhuma com fala longa demais para o clipe
- [ ] Fatos conferidos; dramatização registrada
- [ ] Folha e descrição fixa em toda cena do personagem recorrente
- [ ] Nenhum close de frente em cena de narrador
- [ ] Pronúncia conferida no áudio final, não só no texto
- [ ] Sincronia fala/legenda/cena conferida assistindo ao vídeo
- [ ] Pergunta final de dois lados
