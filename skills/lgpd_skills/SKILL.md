---
name: lgpd_skills
description: Referência LGPD (Lei 13.709/2018) para pequenas empresas e profissionais — auditoria, mapeamento de dados, bases legais, ROPA, RIPD, DPO/encarregado, direitos do titular, incidentes, retenção, fornecedores e política de privacidade. Usar sempre que o assunto envolver LGPD, ANPD, dados pessoais de clientes, DPO ou conformidade.
---

# LGPD Skills — referência incorporada

Fonte de referência: repositório GitHub `goul4rt/lgpd-skills`
(19 skills: 1 maestro `lgpd-audit` + 18 sub-skills; conformidade LGPD,
resoluções ANPD e ECA Digital Lei 15.211/2025). Metodologia resumida com
palavras próprias; nenhum script de terceiro executado. Antes de usar em
caso concreto, ler a SKILL.md específica no repositório e conferir a norma
vigente em fonte oficial (ANPD/Planalto). Isto é apoio operacional, não
parecer jurídico; quem usa não deve apresentar o conteúdo como parecer jurídico.

## Mapa rápido (qual sub-skill para qual problema)

1. `lgpd-audit` — maestro: "como estamos de LGPD", auditoria geral, gap analysis.
2. `lgpd-data-mapping` — inventário/mapa de dados; rodar ANTES de base legal, ROPA, RIPD e retenção.
3. `lgpd-legal-basis` — base legal por tratamento (art. 7, art. 11 sensíveis, art. 14 menores).
4. `lgpd-ropa` — registro de operações (art. 37), inclusive modelo simplificado ATPP.
5. `lgpd-ripd` — relatório de impacto (art. 38) e teste de alto risco.
6. `lgpd-dpo-encarregado` — encarregado/DPO (art. 41, Res. CD/ANPD 18/2024) ou isenção ATPP.
7. `lgpd-dsar` — direitos do titular (arts. 18–20), prazos simplificado/completo.
8. `lgpd-incident-response` — incidente/vazamento (art. 48, Res. CD/ANPD 15/2024), prazo de comunicação.
9. `lgpd-retention-erasure` — retenção e eliminação (arts. 15, 16, 18).
10. `lgpd-consent-schema` — consentimento (art. 8): livre, informado, inequívoco, revogável, com prova.
11. `lgpd-privacy-policy` — política de privacidade (art. 9); só depois do ROPA; revisão jurídica antes de publicar.
12. `lgpd-dpa` / `lgpd-vendor-audit` — contratos e papéis de operadores/fornecedores (arts. 39, 42).
13. `lgpd-anonymization` — anonimização/pseudonimização.
14. `lgpd-encryption-keys` / `lgpd-audit-logging` — segurança (art. 46) e responsabilização (art. 6, X).
15. `lgpd-international-transfer` — transferência internacional (arts. 33–36, cláusulas-padrão).
16. `lgpd-eca-digital-minors` — crianças/adolescentes e ECA Digital.
17. `lgpd-legacy-retrofit` — diagnóstico de sistema legado.

## Ordem de trabalho padrão

1. Mapear dados primeiro; sem mapa, base legal/ROPA/RIPD viram chute.
2. Base legal por finalidade, uma por tratamento, documentada.
3. Encarregado/canal definido antes de consolidar ROPA e política.
4. Política de privacidade por último, espelhando o fluxo real de dados.
5. Incidente: tratar como emergência, prazo curto de comunicação à ANPD e aos titulares.
6. Nunca prometer "conformidade LGPD" garantida em conteúdo comercial; ensinar prática e revisar processo.
