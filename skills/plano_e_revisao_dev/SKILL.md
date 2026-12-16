---
name: plano_e_revisao_dev
description: 'Antes de construir ou corrigir sistema próprio ou de cliente: clareza do pedido com caminhos e trade-off, plano em tarefas pequenas com como conferir, teste que prova, depuração por causa raiz e revisão antes de declarar pronto. Pedaços adaptados do Superpowers, sem fluxo obrigatório.'
---

# Plano, depuração e revisão de desenvolvimento

Use antes de construir ou corrigir algo no um sistema de atendimento multicanal, no um produto de biolinks, em sistema de
cliente ou em ferramenta própria, quando a tarefa é maior que um ajuste óbvio.

Fonte da metodologia: Superpowers (obra/superpowers, MIT), incorporada
adaptada só nos pedaços que faltavam aqui: clareza antes de
codar, plano em tarefas pequenas, depuração por causa raiz e revisão antes
de declarar pronto. Não entrou o fluxo obrigatório inteiro: nada de apagar
código por falta de teste, worktree forçado ou subagente para cada tarefa.
A verificação no navegador continua sendo a prototype_verification.

## 1. Clareza antes de codar

- Entender o que ele quer e por quê antes de propor solução. Perguntar só o
  que muda a decisão, uma pergunta por vez quando der.
- Devolver o entendimento em poucas linhas para ele corrigir, com 2 ou 3
  caminhos quando houver escolha real e a recomendação com o trade-off.
- Preferência dele não é proibição: opção superior entra na mesa com o
  custo dela, quem decide é ele.
- Tarefa pequena e clara não precisa de cerimônia: fazer e mostrar.

## 2. Plano em tarefas pequenas

- Quebrar o trabalho aprovado em tarefas de poucos minutos, cada uma com
  arquivo ou tela exata, o que muda e como conferir que funcionou.
- Uma tela ou fatia por vez no um sistema de atendimento multicanal, validar no ambiente real do usuário antes de
  avançar. Regra "nem vê" para quem não tem acesso vale em toda tarefa.
- Plano é para executar, não documento bonito. Só gerar arquivo de plano
  quando ele pedir.

## 3. Teste que prova

- Correção de bug começa reproduzindo o erro. Se der, teste automatizado
  que falha antes e passa depois; se não der, roteiro manual curto com o
  passo exato e o resultado esperado.
- Regra de negócio, permissão, dinheiro e recorrência pedem teste sempre.
  Ajuste visual pede olho no navegador, não teste forçado.

## 4. Depuração por causa raiz

1. Reproduzir e anotar o sintoma exato, sem chutar correção.
2. Isolar onde quebra: dado, regra, tela, permissão ou ambiente.
3. Formar uma hipótese por vez e testar a hipótese, não a torcida.
4. Corrigir a causa, conferir o sintoma sumiu e olhar o vizinho que a
   correção pode ter quebrado.

## 5. Revisão antes de declarar pronto

- Reler o próprio trabalho com olho de revisor: o pedido foi atendido,
  permissão e visibilidade estão certas, número bate entre telas, erro
  tem saída clara e nada de segredo em texto claro.
- Conferir no ambiente real quando existir (navegador, Docker do usuário,
  aparelho), seguindo a prototype_verification.
- Reportar o que foi testado e o que ficou sem teste, sem inflar estágio:
  protótipo não é sistema pronto, ideia em validação não é produto.
