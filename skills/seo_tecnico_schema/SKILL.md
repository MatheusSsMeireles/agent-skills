---
name: seo_tecnico_schema
description: Auditoria técnica de site (indexação, Search Console, velocidade, mobile, títulos, links internos, duplicidade e redirecionamentos) e schema de empresa, serviço, FAQ e produto, casando com a ai_seo e com o SEO tradicional no Google Search Console.
---

# SEO técnico e dados estruturados (schema)

Use para auditar e corrigir a parte técnica de um site aparecer no Google:
indexação, Search Console, velocidade, celular, títulos, links internos,
duplicidade e dados estruturados. SEO tradicional fica
no Google Search Console, gratuito. A camada de ser citado por IA é a skill
ai_seo; as duas se completam, nenhuma substitui a outra.

Fonte da metodologia: skills seo-audit e schema do pacote
coreyhaines31/marketingskills (MIT). Incorporadas adaptadas,
sem rodar script de terceiro.

## Auditoria, nesta ordem

1. **Indexação primeiro.** Search Console conferido e verificado, sitemap
   enviado, páginas importantes indexadas, erro de cobertura tratado.
   Página que o Google não indexa não ranqueia nem é citada.
2. **Endereço e duplicidade.** Um endereço canônico por página, HTTPS
   funcionando, redirecionamento 301 de endereço antigo para o novo,
   sem versão duplicada com e sem www competindo.
3. **Título e descrição.** Título único por página, com o serviço e a
   pergunta do cliente, descrição honesta que convida ao clique sem
   promessa falsa. Sem localização pessoal que não deva ser divulgada.
4. **Celular e velocidade.** Página abre rápido no celular, texto legível
   sem zoom, botão tocável, imagem leve. Medir antes e depois, não chutar.
5. **Links internos.** Página importante a poucos cliques da inicial,
   link com texto que diz para onde vai, nenhum link quebrado.
6. **Conteúdo que responde.** Uma página para cada serviço ou pergunta
   real, resposta direta no começo (isso também alimenta a ai_seo).

## Dados estruturados (schema)

Marcação que diz ao Google, em formato de máquina, o que a página é:

- Empresa local/serviço: nome, logo, site, WhatsApp comercial e serviços
  da empresa, sem endereço pessoal.
- Serviço: nome, descrição e quem oferece, um por página de serviço.
- FAQ: só pergunta e resposta que estão visíveis na página, sem inventar.
- Produto: só quando houver produto com preço aprovado de verdade.

Schema descreve o que já está na página; nunca promete o que a página não
diz. Conferir a marcação em ferramenta de teste do Google antes de dar
como pronta.

## Aplicação imediata

o site da empresa: confirmar o registro no Search Console, fechar o
redirecionamento 301 do antigo o domínio antigo, conferir indexação das
páginas principais e aplicar schema de empresa e serviços. Registrar data
e resultado de cada conferência; número de ferramenta sem data não entra
em proposta para cliente.

Combinar com ai_seo para citação em IA e com frontend_ui_design quando a
página precisar nascer de novo.
