---
name: pronuncia_pt_br_tts
description: 'Calibrar pronúncia de narração em português brasileiro antes de gerar áudio: texto falado fonético separado da legenda, siglas soletradas, estrangeirismos abrasileirados, nomes estrangeiros, números por extenso e teste da frase de risco. Use para pronúncia, narração, voz, TTS, reels falado, podcast e áudio em pt-BR.'
---

# Pronúncia pt-BR para TTS e narração

Calibrar a pronúncia de qualquer narração em português brasileiro antes de gerar o áudio final. Vale para reels, TikTok, YouTube, podcast, atendimento e mensagem de voz.

Mantenha um **dicionário de pronúncia** próprio, com os termos que você mais usa, e consulte a tabela antes de gravar qualquer narração. Esta skill resume o fluxo; o seu dicionário manda nos detalhes. Modelo de campos: termo escrito, texto falado fonético, observação.

## Regra central: dois textos

Nunca mandar o texto cru para a voz. Manter sempre duas versões:

1. **Texto da tela/legenda:** grafia correta (ferramenta de IA em destaque, app, login, LGPD).
2. **Texto falado:** escrito do jeito que se fala, só para a voz ler. Nunca publicar a versão fonética como legenda.

## Fluxo de calibragem

1. **Marcar os termos de risco** no roteiro: nome próprio estrangeiro, sigla, termo em inglês, número, dinheiro, data, homógrafa e palavra com sílaba tônica traiçoeira.
2. **Consultar o dicionário** para cada termo marcado. Se não estiver lá, decidir pela pronúncia abrasileirada que o público reconhece.
3. **Reescrever o texto falado:**
   - Sigla soletrável vira letras faladas: LGPD → "éle gê pê dê"; IA → "i á" ou expandir para "inteligência artificial"; DPO → "dê pê ó".
   - Inglês incorporado vira grafia fonética abrasileirada: login → "loguim"; backup → "becápi" ou trocar por "cópia de segurança"; WhatsApp → "uátzápi"; site → "sáite".
   - Nome estrangeiro vira grafia fonética com acento na sílaba forte: ferramenta de IA em destaque → "Grók Bót".
   - Quando existe palavra em português clara, preferir ela na fala: app → "aplicativo"; backup → "cópia de segurança". A tela continua mostrando o termo original.
   - Número, dinheiro, data e hora sempre por extenso.
   - Frases curtas, ponto final para pausa longa, vírgula para pausa curta. Sem frase inteira em maiúsculas.
4. **Testar a frase de risco isolada** na mesma voz antes do áudio inteiro, quando houver termo novo ou nome estrangeiro. Alterar um elemento por vez: grafia, pontuação ou contexto.
5. **Gerar, conferir e registrar:** ouvir/conferir o áudio inteiro, não só o começo. Termo novo que a voz acertou ou errou entra no léxico abaixo e, quando for recorrente, no dicionário.

## Heterotônicos: a tônica muda o sentido

Palavras com grafia igual ou quase igual em que a posição da sílaba tônica muda o significado. A voz costuma escolher a forma mais comum (geralmente o substantivo/adjetivo proparoxítono) e erra o verbo. No texto falado, forçar a tônica com acento gráfico na sílaba certa, mesmo que a grafia oficial não tenha acento ali. A legenda mantém a grafia oficial.

| Escrito | Sentido | Texto falado |
|---|---|---|
| publica | verbo publicar (ele publica) | publíca (pu-BLI-ca) |
| pública | adjetivo (coisa pública) | pública (PÚ-bli-ca) |
| pratica | verbo praticar | pratíca (pra-TI-ca) |
| prática | substantivo/adjetivo | prática (PRÁ-ti-ca) |
| analise | verbo analisar | analíse (a-na-LI-se) |
| análise | substantivo | análise (a-NÁ-li-se) |
| medico | verbo medicar (eu medico) | medíco (me-DI-co) |
| médico | profissional | médico (MÉ-di-co) |
| valido | verbo validar (eu valido) | valído (va-LI-do) |
| válido | adjetivo | válido (VÁ-li-do) |
| secretaria | repartição/órgão | secretaría (se-cre-ta-RI-a) |
| secretária | pessoa | secretária (se-cre-TÁ-ria) |
| sabia | verbo saber | sabía (sa-BI-a) |
| sábia | adjetivo | sábia (SÁ-bi-a) |
| critica | verbo criticar | critíca (cri-TI-ca) |
| crítica | substantivo/adjetivo | crítica (CRÍ-ti-ca) |
| fabrica | verbo fabricar | fabríca (fa-BRI-ca) |
| fábrica | substantivo | fábrica (FÁ-bri-ca) |
| diagnostico | verbo diagnosticar | diagnostíco (di-ag-nos-TI-co) |
| diagnóstico | substantivo | diagnóstico (di-ag-NÓS-ti-co) |

Regra de conferência: todo verbo em -a/-e/-o que também é substantivo/adjetivo com acento na antepenúltima sílaba entra na lista de termos de risco do roteiro.

## Léxico calibrado

| Escrito | Texto falado | Nota |
|---|---|---|
| ferramenta de IA em destaque | Grók Bót | Nome estrangeiro; acento força a sílaba certa |
| app | aplicativo (fala) / épi | Preferir "aplicativo" na narração |
| IA | i á / inteligência artificial | Nunca "ai" em inglês |
| login | loguim | lo-GUIN, vogal fechada |
| backup | becápi / cópia de segurança | Preferir "cópia de segurança" para público leigo |
| LGPD | éle gê pê dê | Soletrado, letras separadas por espaço |
| DPO | dê pê ó | Na 1ª vez: "encarregado de proteção de dados, o dê pê ó" |
| WhatsApp | uátzápi | Abrasilerado consagrado |
| [nome da empresa] | [texto falado] | Preencher no seu dicionário |
| [nome próprio] | [texto falado] | Forçar a sílaba tônica |
| [nome de lugar] | [texto falado] | Forçar a sílaba tônica |

## Erros que esta skill existe para evitar

- Mandar sigla crua (LGPD, IA) e a voz ler como palavra ou em inglês.
- Mandar nome estrangeiro cru (ferramenta de IA) e a voz aplicar regra de leitura do português ou do inglês errado.
- Confundir legenda com roteiro falado: a legenda mostra a grafia certa, a voz lê a grafia fonética.
- Aprovar narração sem conferir os termos de risco; pronúncia errada reprova a peça mesmo com vídeo bom.
- Trocar de voz para corrigir pronúncia: primeiro corrige o texto falado, a voz é o último ajuste.
