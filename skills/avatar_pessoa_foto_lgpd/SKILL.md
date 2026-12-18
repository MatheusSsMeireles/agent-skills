---
name: avatar_pessoa_foto_lgpd
description: Criar avatar de pessoa real ou animar foto de pessoa com abordagem honesta, vale da estranheza, consentimento específico e cuidados de LGPD com imagem, voz e biometria. Use para avatar que fala, foto animada, clone digital, personagem inspirado em pessoa ou voz clonada.
---

# Avatar de pessoa e foto animada, com consentimento e LGPD

Skill de suporte da suíte motion_personagem_orquestrador. Ela entra
**primeiro** sempre que o personagem é uma pessoa real ou nasce da foto
ou da voz dela. Antes de desenhar qualquer coisa: abordagem honesta e
autorização registrada.

Isto é apoio operacional, não parecer jurídico. Caso concreto de cliente
passa pela referência lgpd_skills e por fonte oficial vigente.

## 1. Escolher a abordagem pelo limite honesto

| Abordagem | O que é | Limite honesto |
|---|---|---|
| Foto animada 2D | puppet sobre a própria foto: boca, olhos e cabeça balançam | só ângulo quase frontal e movimento pequeno; perfil, boca aberta de verdade, cabelo e dentes denunciam rápido |
| Avatar estilizado 2D/3D | personagem desenhado ou modelado inspirado na pessoa, com rig próprio | não é a pessoa, é interpretação; ganha em expressividade, consistência e simpatia |
| 3D realista | modelo detalhado com captura ou síntese de movimento | caro, lento e o mais propenso à estranheza sem orçamento de estúdio |
| Vídeo gerado por IA de foto | modelo gera movimento e fala de imagem e áudio | identidade, mãos, dentes e fundo derivam entre gerações; controle fino limitado; revisão quadro a quadro nos trechos críticos |

Vale da estranheza: quase-humano com imperfeição pequena incomoda mais
que claramente estilizado, e movimento aprofunda o vale — parado
convence, falando denuncia. Regra prática: ou claramente estilizado, ou
perfeitamente humano. O meio do caminho é o pior lugar.

Para conteúdo recorrente de uma pessoa, avatar estilizado com rig
próprio costuma entregar mais simpatia, mais controle e menos risco que
foto animada quase-realista. Nenhuma abordagem atual entrega "a pessoa
falando qualquer coisa, perfeita, sem revisão". Quem promete isso está
vendendo a revisão que você vai fazer depois.

## 2. Consentimento e LGPD em princípios

Imagem e voz de pessoa identificável são dados pessoais (LGPD, Lei
13.709/2018, art. 5º, I). Dado biométrico vinculado a pessoa natural é
dado pessoal sensível (art. 5º, II), com hipóteses de tratamento mais
restritas no art. 11. A nuance: o enquadramento biométrico se liga ao
processamento técnico das características para identificar a pessoa ou
gerar modelo dela. Na dúvida operacional, tratar avatar de pessoa real
com o cuidado de dado sensível.

Checklist antes de coletar foto ou voz:

1. **Autorização específica e destacada da pessoa**, registrada, dizendo:
   finalidade, onde publica, por quanto tempo, se o avatar pode falar
   textos que ela não gravou, e se pode ser usado em peça comercial.
   Consentimento genérico escondido em termos não serve para dado
   sensível.
2. **Finalidade e minimização:** só as fotos e áudios necessários;
   material bruto não se guarda além do preciso; prazo e descarte
   registrados.
3. **Compartilhamento informado:** enviar foto ou voz para ferramenta de
   IA externa é compartilhar dado pessoal com terceiro. A pessoa sabe
   antes; a ferramenta entra na conta de risco: onde guarda, por quanto
   tempo, treina modelo com isso?
4. **Revogação e eliminação:** a pessoa pode revogar e pedir eliminação.
   O fluxo precisa saber apagar avatar, modelo, voz clonada e material
   bruto, e parar de publicar peça nova.
5. **Transparência com o público:** identificar conteúdo gerado ou
   animado por IA conforme regras da plataforma e boas práticas. Avatar
   falando como se fosse a pessoa, sem aviso, é problema de confiança
   antes de ser problema jurídico.
6. **Terceiros e menores:** avatar de cliente, funcionário, criança ou
   pessoa pública sem autorização expressa é linha vermelha operacional.
   Direito de imagem é frente separada da LGPD e também se aplica.
7. **Segurança:** foto, voz e modelo guardados com acesso restrito.
   Vazamento de "clone" da pessoa é dano difícil de desfazer. Nunca
   mandar material bruto para serviço sem necessidade, nunca guardar em
   pasta pública ou repositório aberto.

Voz clonada segue a mesma régua: autorização específica para clonar,
finalidade e prazo, ferramenta informada, revogação possível. Voz de
terceiro sem autorização não entra, nem "só para teste" que vai ao ar.

## 3. Fluxo de produção depois da autorização

1. Registrar autorização, finalidade, prazo, ferramentas que receberão
   material e plano de descarte.
2. Escolher abordagem pela tabela da seção 1, com a pessoa ciente do
   limite: estilizado não é foto, foto animada não vira de perfil.
3. Folha do avatar e imagem-âncora aprovadas pela pessoa ou por quem
   responde pela peça (skill personagem_design_consistencia).
4. Rig e atuação pelas skills de rigging e fundamentos; boca pela skill
   de lip sync; voz pela pronuncia_pt_br_tts quando for TTS.
5. Revisão de identidade em tamanho de celular: parece a pessoa na
   medida prometida, sem cair no vale da estranheza? Dentes, olhos,
   mãos e fundo conferidos nos trechos críticos.
6. Publicação identificada como IA/avatar conforme a plataforma, com
   lembrete de marcar no aplicativo depois de ir ao ar.
7. Ao fim do prazo ou na revogação: apagar modelo e material bruto,
   registrar a eliminação e parar o uso.

## 4. Casos práticos

1. Quem não gosta de aparecer nem de gravar não deve ser cobrado por isso: avatar dessa pessoa só existe se ela pedir, estilizado e aprovado por ela; nada nesta skill cobra foto, vídeo ou bastidor real.
2. Cliente pedindo avatar próprio: autorização dele registrada, escopo e
   prazo na proposta, ferramenta externa informada. Sem autorização por
   escrito, a peça não começa.
3. Pessoa pública ou terceiro em conteúdo: sem autorização expressa,
   não fazer avatar nem voz clonada. Comentar, citar e analisar é outra
   coisa; fazer a pessoa "falar" é linha vermelha.
4. Criança: não criar avatar falante de menor nesta operação. Sem
   exceção por "é só brincadeira".

## 5. Checklist final

- [ ] Abordagem escolhida pelo limite honesto, não pela promessa
- [ ] Autorização específica registrada com finalidade, prazo e publicação
- [ ] Compartilhamento com ferramenta externa informado e avaliado
- [ ] Guarda, descarte, revogação e eliminação definidos e possíveis
- [ ] Folha e imagem-âncora aprovadas
- [ ] Revisão de identidade e estranheza em tamanho de celular
- [ ] Conteúdo identificado como IA/avatar na publicação
- [ ] Material bruto fora de pasta pública e de repositório aberto
