---
name: principio_kiss_desenvolver
description: Desenvolver do jeito mais simples que resolve, cortando o que o problema não pediu sem cortar segurança, LGPD, backup, rollback e permissão. Regra de trabalho adotada neste repositório.
---

# Princípio KISS para desenvolver

Use sempre que for desenvolver qualquer coisa: sistema, site, automação,
documento, processo, proposta ou rotina. É regra de trabalho adotada neste repositório. Ao explicar, a regra irmã é a skill
tecnica_feynman_explicar: construir simples, explicar simples. Para plano,
teste e revisão de código, ver também plano_e_revisao_dev.

## 1. Origem e ideia central

KISS vem de "Keep It Simple", mantenha simples. A frase nasceu na
engenharia, atribuída ao engenheiro Kelly Johnson, da Lockheed, nos anos
1960, projetando avião que precisava ser consertado por mecânico comum,
com ferramenta comum, no meio do nada. A ideia central: um sistema simples
quebra menos, conserta mais rápido e custa menos para manter do que um
sistema esperto. Complexidade não é sinal de qualidade. É conta que chega
depois, em manutenção, erro e tempo.

Exemplo da vida real: uma torneira que pinga se resolve trocando a
borrachinha. Trocar a caixa d'água, o encanamento e instalar sensor de
vazamento com aplicativo também resolve, mas cria dez problemas novos para
resolver um.

## 2. Como aplicar ao desenvolver

1. **Nomear o problema em uma frase.** Se o problema não cabe em uma
   frase simples, ainda não está entendido. Voltar e entender antes de
   construir, como manda a tecnica_feynman_explicar.
2. **Desenhar a menor solução que resolve.** A primeira versão é a que
   entrega o resultado pedido com o menor número de peças: menos tela,
   menos tabela, menos ferramenta, menos passo manual, menos dependência.
3. **Cortar antes de adicionar.** Cada recurso, camada ou ferramenta
   nova precisa responder: que problema real, de hoje, isso resolve?
   "Um dia pode precisar" não é resposta, é estoque de complexidade.
4. **Usar o que já existe.** Biblioteca pronta, recurso nativo da
   plataforma e ferramenta que o usuário já usa vêm antes de construir do
   zero ou assinar serviço novo. Não reinventar roda que já gira.
5. **Entregar em fatia validável.** Construir um pedaço, mostrar, ele
   valida no ambiente real do usuário, só então avançar. Fatia pequena errada
   custa minutos; sistema inteiro errado custa semanas.
6. **Deixar o caminho de volta.** Antes de mudar algo que funciona,
   garantir como desfazer: backup, cópia, versão anterior, rollback.
   Simplicidade sem volta é aposta, não engenharia.

## 3. As perguntas de corte

Passar cada peça do desenho por estas perguntas, nesta ordem:

1. O problema pediu isso, ou fui eu que inventei a necessidade?
2. Dá para remover sem perder o resultado? Se dá, remove.
3. É a forma mais simples que funciona, ou a forma que eu achei bonita?
4. Isso resolve dor de hoje ou dor imaginada de daqui a um ano?
5. Quem vai manter isso depois, e essa pessoa entende a peça em
   5 minutos?
6. Se isso quebrar às 22h, o conserto é simples ou vira madrugada?

Peça que não passa nas perguntas sai do desenho ou espera na lista de
ideias, fora do caminho da entrega.

## 4. Relação com YAGNI e com não reinventar

- **YAGNI** é "You Aren't Gonna Need It", você não vai precisar disso. É
  o primo do KISS: KISS corta a complexidade da solução de hoje; YAGNI
  corta o recurso guardado para um amanhã que talvez nunca chegue.
  Juntos: construir o que o problema de hoje pede, do jeito mais simples
  que funciona, e deixar a porta aberta para crescer quando a dor real
  aparecer.
- **Não reinventar** é o outro lado: simples não quer dizer feito à mão
  do zero. Usar o que já existe e já foi testado por muita gente costuma
  ser mais simples do que escrever a própria versão. A pergunta é sempre
  qual caminho tem menos peça para manter, não qual tem mais código
  próprio.
- Preferência do usuário não é proibição absoluta: se a opção mais
  completa for claramente melhor, ela entra na mesa com o custo dela
  dito em voz alta, e quem decide é ele. KISS é critério de escolha, não
  desculpa para entregar menos do que o problema pede.

## 5. Sinais de complexidade desnecessária

- Camada que só repassa o que recebeu, sem transformar nada.
- Configuração para caso que nunca aconteceu e ninguém pediu.
- Ferramenta nova para fazer o que a ferramenta atual já faz.
- Tela, relatório ou automação que ninguém abre depois da primeira
  semana.
- Abstração criada para um único uso. Generalizar só quando o segundo
  uso real aparecer.
- Documento, planilha ou processo com passo que existe "por garantia",
  sem dono e sem consequência se pular.
- Explicação do desenho que precisa de desenho para ser entendida. Se
  explicar o sistema exige a tecnica_feynman_explicar inteira, o sistema
  provavelmente está complexo demais.

## 6. Limites honestos

- **Simples não é malfeito.** Cortar enfeite é KISS; cortar o essencial é
  gambiarra. A diferença: o essencial protege gente, dado, dinheiro ou o
  caminho de volta.
- **Nunca se corta por simplicidade:** segurança e senha guardada do
  jeito certo, LGPD e consentimento, backup antes de mexer, rollback,
  permissão e visibilidade (a regra "nem vê" de um sistema de atendimento multicanal), registro de quem
  fez o quê quando há dinheiro ou dado de cliente no meio, e teste do
  que pode quebrar em silêncio.
- **Simplicidade para quem usa pode exigir cuidado por dentro.** O botão
  único que resolve a vida do cliente pode precisar de regra bem pensada
  atrás dele. KISS mede a complexidade total, não só a da tela: empurrar
  a bagunça para debaixo do tapete não é simplificar, é esconder.
- **Problema grande pede solução do tamanho dele.** Rede de empresa,
  sistema com permissão por usuário e loja com pagamento têm complexidade
  de verdade. KISS aí é não adicionar nada além da necessária, não fingir
  que o problema é pequeno.
- **Custo de manter entra na conta.** Solução simples de construir e
  cara de manter todo mês não é simples. Preço, mensalidade, tempo de
  suporte e dependência de terceiro fazem parte do desenho.

## 7. Exemplos de aplicação

### Sistema de atendimento multicanal

Uma tela já existente por vez: ajustar, conectar, testar, ele valida no
ambiente real do usuário, só então a próxima. Nada de recriar o protótipo do zero nem
abrir cinco frentes juntas. A regra "nem vê" é o limite honesto em ação:
a tela fica simples para cada usuário justamente porque a permissão por
dentro é levada a sério.

### Produto de biolinks

Biolink no domínio do próprio cliente e encurtador gratuito com teto de
72 horas: o gratuito é porta de entrada simples, sem virar plataforma
paralela para manter. Domínio próprio só com assinatura, para o custo não
nascer antes da receita.

### Loja de cliente

Preferência por entrega sem plugin desnecessário e sem mensalidade
escondida: cada plugin é uma peça a mais para atualizar, quebrar e
pagar. Mas base multi-loja superior não se rejeita por regra: se ela
resolve melhor com menos peça no total, ela entra na comparação com o
trade-off dito.

### Documento e processo

Um HTML único e completo em vez de cinco arquivos soltos quando o destino
é uma pessoa só. Checklist curto que ele realmente usa em vez de manual
de 40 páginas que ninguém abre. Só gerar documento quando ele pedir:
documento não pedido é complexidade com capa bonita.

## 8. Checklist antes de construir

1. Problema escrito em uma frase simples.
2. Menor solução que resolve desenhada, com as peças contadas.
3. Cada peça passou nas perguntas de corte.
4. O que já existe foi considerado antes de construir ou assinar algo.
5. Segurança, LGPD, backup, rollback e permissão estão no desenho desde
   o começo, não como remendo.
6. Primeira fatia validável definida, com como conferir que funcionou.
7. Custo de manter dito: mensalidade, tempo e dependência.

## 9. Checklist antes de declarar pronto

1. O resultado pedido está entregue, sem recurso órfão no caminho.
2. Nada que pode ser removido sem perder o resultado ficou para trás.
3. Testado no ambiente real quando ele existe, seguindo a
   prototype_verification, e o que ficou sem teste foi dito.
4. Caminho de volta existe e foi conferido.
5. Quem mantém entende a peça em 5 minutos, ou a explicação simples está
   escrita junto.
6. Estágio dito com honestidade: protótipo não é sistema pronto, ideia
   em validação não é produto.
