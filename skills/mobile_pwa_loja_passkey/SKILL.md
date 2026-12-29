---
name: mobile_pwa_loja_passkey
description: Decidir PWA instalável vs app de loja, publicar Expo/EAS, push no iPhone, cache offline e login Passkey/biometria. Use para app mobile, PWA, App Store, Google Play, push, passkey, login biométrico.
---

# Mobile, PWA, Loja e Passkey

Síntese de práticas de mercado, resumida com palavras próprias.
Ensinamento de referência leva a fonte; complemento marcado. Preço de loja e
regra de plataforma mudam: conferir na fonte oficial antes de prometer a
cliente.

## Quando usar

- Decidir PWA instalável vs app de loja; publicar app; push; login
  biométrico; cache/offline no celular; performance mobile.
- Combine com frontend_ui_design (tela), seguranca_app_autenticacao
  (sessão/auth) e lgpd_skills (dado pessoal, consentimento).

## Decisão PWA vs app de loja

Complemento montado só com custos/atritos citados nos referências:

1. Começar de PWA quando o uso é pelo navegador, orçamento curto e o
   atrito do iPhone é aceitável (instalar antes do push). Quem instala
   tende a ser mais fiel.
2. Ir para app de loja quando presença na App Store/Google Play é
   requisito do cliente/produto, aceitando custo recorrente da Apple.
3. Nos dois caminhos, login com Passkey em vez de biometria própria.

| Critério | PWA | App de loja |
|---|---|---|
| Custo de loja | nenhum citado | Apple US$ 99/ano; Google US$ 25 único |
| Push no iPhone | só após instalar na Tela de Início e abrir instalado | referências não cobrem (lacuna) |
| Offline | Cache Storage + IndexedDB via service worker | referências não cobrem (lacuna) |
| Publicação | instala pelo navegador | ícone, splash, descrições, capturas, build .aab/.ipa via EAS |

## Publicação em loja (Expo/EAS)

- Contas: Apple Developer Program US$ 99/ano; Google Play Console
  US$ 25 taxa única. Conferir valores vigentes antes de orçar.
- EAS Build gera .aab (Android) e .ipa (iOS) na nuvem, sem Xcode/Android
  Studio local.
- Identidade antes de publicar: ícone, splash, nome, informações do
  projeto; descrições e capturas nas duas lojas.
- App nascido de referência grande: clean-room — mapear telas/fluxos,
  nunca copiar código, logo, marca ou textos; varredura de rebranding
  (nome/domínio/cores do original) antes de publicar; ler avaliações
  reais do app de referência e virar reclamação em correção.
- Lacunas das referências, conferir fora antes de prometer prazo: revisão das
  lojas, política de privacidade exigida, conta de teste, rejeições,
  custo de build/servidor de push. Complemento.

## Push

- iPhone pelo Safari não cadastra push direto: instalar na Tela de
  Início primeiro (site precisa ser PWA instalável), abrir instalado,
  só então pedir permissão.
- Campanha/página passo a passo separada só para público iPhone.
- Push é crítico (ex.: atendente avisado de conversa nova) = onboarding
  precisa ensinar a instalação; não assumir que "ativou notificação"
  no navegador resolve. Aplicação prática.

## Login: Passkey, não senha própria

- Passkey: aparelho confirma rosto/digital, app recebe sim/não, sem
  guardar senha; usar solução pronta, aparelhos modernos suportam. Salvo não traz implementação/recuperação: lacuna.
- Tela de login: Google/Apple no topo, sem abas que distraem, etiqueta
  do último método usado, privacidade/termos visíveis no rodapé.

## Cache e offline: onde guarda cada coisa

- Cache Storage: arquivos (página, CSS, JS, imagens); service worker
  abre o app sem internet daí.
- IndexedDB: dados do app (listas, objetos, foto), cabe muito, não trava
  a página, service worker acessa.
- localStorage: ~5 MB, só texto, síncrono, service worker não enxerga;
  só preferência simples (tema). Objeto volta "[object Object]".
- Página "você está offline" também vai no Cache.
- Sem internet: avisar e guardar o que a pessoa fez, nunca só dar erro
  e perder o texto digitado.

## Performance mobile

- Skeleton se layout é conhecido; spinner se só descobre depois;
  <1 s nenhum dos dois. Resposta <400 ms, alvo de
  toque maior/perto. dvh em vez de 100vh.
- Lista citada nos referências: debounce na busca, lazy loading, JS dividido
  por página, lista virtualizada, WebP/AVIF, CDN, Brotli/Gzip, cache,
  paginação, sem chamada duplicada, timeout em API externa, streaming
  em resposta de IA, fila para tarefa lenta, sem N+1, índice nas
  consultas comuns.

## Checklist rápido

- [ ] PWA ou loja decidido com custo e atrito de push na mesa
- [ ] Push iPhone: instalação ensinada antes da permissão
- [ ] Login Passkey/Google/Apple, sem senha própria malfeita
- [ ] Cache Storage = arquivo, IndexedDB = dado, localStorage = preferência
- [ ] Offline não perde o que a pessoa digitou
- [ ] Loja: contas, EAS, ícone/splash, descrições/capturas, rebranding
- [ ] Prazo de loja só após conferir revisão/regras vigentes
