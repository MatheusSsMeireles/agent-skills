---
name: seguranca_app_autenticacao
description: Segurança técnica de app/site/SaaS: nunca confiar no front, segredos, RLS, auth, sessão, rate limit, upload, checklist de lançamento. Use para segurança de app, autenticação, login, vazamento, auditoria de código, antes de publicar sistema.
---

# Segurança de App e Autenticação

Síntese de práticas de mercado, resumida com palavras próprias. Segurança técnica de código; a parte legal/LGPD é da
lgpd_skills — esta skill não é parecer jurídico. Estatística de referência
sem conferência não vira regra; item alarmista fora.

## Quando usar

- Antes de publicar app/site/SaaS, ao mexer em login/sessão/dado de
  cliente, ao auditar sistema próprio ou de cliente, ao explicar risco.
- Combine com lgpd_skills (base legal, consentimento, retenção),
  plano_e_revisao_dev (teste/revisão) e mobile_pwa_loja_passkey.

## Princípios (o recado que se repete nos referências)

1. **Nunca confiar no front.** Preço, permissão, regra, IP e input do
   navegador são mentira até o servidor provar; servidor recalcula e
   confere tudo. Teste: interceptar a
   compra e trocar R$ 500 por R$ 0,01; se aceita, falhou.
2. **Chave secreta fora do front e do Git.** Erro mais repetido:
   .env commitado, prefixo público (NEXT_PUBLIC/VITE_) em chave secreta,
   chave paga exposta no navegador. Varrer histórico do Git.
3. **Banco fechado por padrão.** RLS ligado, cliente A nunca vê dado do
   B; tabela sem RLS entrega dado a quem abrir o DevTools.
4. **Rota sem autenticação é porta aberta.** Testar rota sem login e ID
   trocado na URL (241 → 242).
5. **Autorização em toda camada:** middleware, rota e query — não só no
   "porteiro".
6. **Ataque vai no esquecido:** plugin velho, site parado, banco de
   teste exposto, porta aberta indexada (Shodan). Obscuridade não é
   segurança.
7. **App feito com IA nasce com falha básica:** checklist antes de
   publicar + pedir à IA para tentar invadir o próprio app e guardar o
   relatório.

## Autenticação e sessão

- Passkey/login pronto (Google/Apple/Supabase Auth) em vez de senha
  própria malfeita. RLS
  `auth.uid() = user_id` fechando o acesso.
- Token de sessão nunca em localStorage/sessionStorage (nem CPF/e-mail/
  telefone): cookie HttpOnly + Secure.
- Revogar sessão no servidor no logout/troca de senha; access token
  curto; refresh token de uso único — reuso denuncia roubo.
  MFA não impede phishing por proxy roubando cookie: sessão revogável é
  a defesa citada.
- Hash de senha lento de propósito (bcrypt ~200 ms), nunca texto puro.
- 2FA no admin, alerta de login estranho, link de redefinir senha que
  expira, URL de login do WordPress trocada.
- OTP: código de 6 dígitos tem 1 milhão de combinações; limite por IP
  sozinho não protege. Redis com TTL para OTP/sessão/rate
  limit.

## Força bruta, bots e rate limit

- Limite por IP é furado: troca de IP/proxy, header X-Forwarded-For
  forjado, pedidos em paralelo lendo o contador antes de incrementar.
  Mitigações citadas: agrupar por prefixo, IP só de proxy confiável,
  conferir-e-incrementar atômico (Redis/Postgres).
- IP de header é sugestão do atacante: nunca decidir segurança com dado
  do cliente.
- Credential stuffing (senha vazada testada em massa): bloquear IP não
  pega, bloquear conta tranca o cliente real, bcrypt caro vira negação
  de serviço. Saída citada: decidir antes de verificar — filtro barato
  (impressão TLS JA3/JA4, falhas do cliente, aparelho conhecido):
  risco baixo passa, médio captcha, alto descarta sem gastar CPU.
- Rate limit também protege a fatura: endpoint de IA sem limite é bot
  gerando conta alta.
- Ritmo como sinal: centenas de pedidos em minutos, de madrugada =
  indício de automação.

## Falhas clássicas para caçar

XSS (campo vira código e rouba sessão), rota/ID exposto, chave exposta,
banco sem regra, SQL injection (queries parametrizadas), login sem
limite, prompt injection (instrução escondida em e-mail/mensagem vira
ordem para a IA), pacote inventado pela IA entrando no projeto.

- Upload: validar conteúdo real (magic bytes/MIME no servidor), nunca
  só extensão; guardar fora da raiz do site, em lugar que mostra mas
  não executa; nome novo gerado pelo servidor; permissão mínima, não
  root.
- Mass assignment bloqueado; resposta da API enxuta (sem campo a mais);
  input validado/sanitizado no servidor; CORS só do próprio domínio;
  CSRF, security headers, HTTPS forçado, source maps desligados em
  produção, dependências auditadas.
- Antes do código, 5 documentos: segredos, acesso, dados (LGPD), mapa
  de ameaças, checklist de lançamento; depois conferir no código se foi
  implementado.
- IA com acesso a banco de cliente = permissão mínima, mesmo cuidado de
  qualquer acesso poderoso.

## Site de cliente / WordPress / servidor

1. Atualizar site/plugin/sistema toda semana.
2. Tirar do ar o que não usa.
3. Senha/chave fora de arquivo que o site lê.
4. Isolar cada site (vizinho invadido reinfecta).
5. Olhar o ritmo dos pedidos.

WordPress: núcleo/plugins/temas atualizados, URL de login trocada, 2FA
admin, WAF + rate limit no proxy reverso, sem diretório sensível nem
backup acessível, input sanitizado.

## Checklist de lançamento

- [ ] Segredo fora do front/Git; histórico varrido; .env no .gitignore
- [ ] RLS/regra por usuário/empresa em toda tabela; A não vê B
- [ ] Toda rota com auth; teste sem login e com ID trocado
- [ ] Preço/plano/regra conferidos no servidor (teste R$ 0,01)
- [ ] Sessão HttpOnly+Secure, revogável, refresh de uso único
- [ ] Rate limit em login, recuperação e endpoint de IA; IP de header
      não decide nada
- [ ] Upload com as 4 regras; input tratado; API enxuta
- [ ] Prompt injection pensado onde IA lê mensagem de terceiro
- [ ] HTTPS, headers, CORS próprio, CSRF, source maps off, deps auditadas
- [ ] IA tentou invadir o próprio app; relatório guardado
- [ ] Exposição externa conferida (porta aberta/banco de teste/Shodan)

## Limites e cuidado

- Ferramenta de ataque (Burp, Nmap, Shodan etc.) só no próprio sistema,
  laboratório ou com autorização por escrito.
- Treinar em ambiente feito para isso: PortSwigger Web Security
  Academy, OWASP Juice Shop local, TryHackMe.
- Dado público já exposto é risco silencioso (rosto, e-mail, avaliação,
  processo): testar consigo mesmo, remover o que der; Have I Been Pwned
  para e-mail em vazamento.
- Não transformar relato/alerta de referência em fato: número sem fonte,
  "multa de X", ranking opinativo de ferramenta ficam fora da regra.
