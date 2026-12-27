# -*- coding: utf-8 -*-
"""Gera o Caderno de Estudos de Caso Discursivos FCC (TCE-GO TI) em Markdown a partir de estudos_de_caso.json."""

import json
import os

JSON_PATH = r"C:\Users\harbt\.gemini\antigravity\scratch\TCE_GO\dados\estudos_de_caso.json"
MD_PATH = r"C:\Users\harbt\.gemini\antigravity\scratch\TCE_GO\discursivas\CADERNO_ESTUDOS_DE_CASO_TCE_GO.md"

GUIA_METODO = r"""# Caderno de Estudos de Caso Discursivos FCC — TCE-GO TI (Edital nº 01/2026)

> **Cargo:** Técnico de Controle Externo — Especialidade: Tecnologia da Informação
> **Banca:** Fundação Carlos Chagas (FCC)
> **Composição:** 12 Estudos de Caso inéditos (25–30 linhas cada, 100 pontos, espelho FCC rigoroso: 60 pts Conteúdo Técnico + 25 pts Adequação e Estrutura + 15 pts Norma Culta)
> **Objetivo:** Transformar o candidato com perfil de "marcar X" (~60/100) em redator técnico de excelência (**88–95+/100**).

---

## Método Anti-Marcar-X: Como Sair de 60 para 90+ no Estudo de Caso da FCC

O candidato que já domina a prova objetiva raramente zera por falta de conhecimento — ele tira **55–65/100** porque **enumera palavras-chave secas** ("implantar RAG, LGPD, Zero Trust e backup"), esperando que o corretor da FCC preencha as lacunas mentais como faria em uma questão de múltipla escolha. **O corretor não pontua intenção implícita:** ele pontua **mecanismo técnico + fundamento normativo + aplicação ao cenário do TCE-GO + efeito de controle**.

### 1. A Fórmula de Parágrafo T-N-A-C (4 passos obrigatórios)

Cada parágrafo de desenvolvimento deve responder a **um quesito** seguindo rigorosamente esta sequência:

1. **T — Tese (1 frase):** Responda diretamente ao comando do quesito, sem copiar o enunciado nem enrolar.
2. **N — Norma / Framework (1 frase):** Ancore a solução em lei federal exata, norma técnica ou resolução do TCE-GO (ex.: `LGPD arts. 6º, 20, 23, 46, 48`, `Lei nº 14.133/2021 art. 18`, `Lei nº 14.129/2021`, `LC Estadual nº 205/2025`, `RN nº 13/2016`, `RA nº 14/2024`, `RA nº 17/2024`, `RA nº 14/2025`, `ISO/IEC 27001/27002`, `ISO/IEC 38500:2024`, `COBIT 2019`, `ITIL v4`, `PMBOK 8ª Edição`).
3. **A — Aplicação ao TCE-GO (2–3 frases):** Explique *como* o mecanismo funciona concretamente diante do problema do enunciado (ex.: *chunking* semântico + ACL no índice vetorial; *allowlist* + *human-in-the-loop* no MCP; regra 3-2-1-1-0 fora do AD; *Strangler Fig* com *database per service*).
4. **C — Controle / Risco / Benefício ao Controle Externo (1 frase):** Feche com o risco mitigado, a métrica verificável ou o ganho institucional (legalidade, auditabilidade, economicidade, continuidade).

### 2. Exemplo de Transformação (60 → 95)

| Estilo "Marcar X" (~60/100) | Estilo Dissertativo FCC (~95/100) |
| :--- | :--- |
| "Para resolver o problema de IA, usar RAG, evitar prompt injection, seguir a LGPD e a lei de Goiás." | "Para mitigar alucinações e assegurar rastreabilidade, recomenda-se arquitetura RAG com *chunking* semântico, busca híbrida e filtragem prévia por ACL, avaliada por *Recall@k* e *Faithfulness*. Em paralelo, frente ao risco de injeção indireta de prompt (OWASP LLM01) via MCP, impõem-se *allowlist* de ferramentas, execução em *sandbox* e revisão humana (*human-in-the-loop*) em ações de escrita, em conformidade com a RA nº 17/2024, os arts. 6º e 46 da LGPD e a LC Estadual nº 205/2025." |

### 3. Gestão Exata dos 65 Minutos dentro das 4h30 Unificadas

| Faixa de Tempo | Duração | Ação Estratégica |
| :--- | :---: | :--- |
| **0h00 – 0h10** | 10 min | Leitura rápida do Estudo de Caso (ativa a memória de fundo enquanto faz a objetiva). |
| **0h10 – 2h20** | 130 min | Resolução das 70 questões objetivas (com marcação das dúvidas no caderno). |
| **2h20 – 2h32** | **12 min** | **Planejamento do Estudo de Caso:** sublinhar os 4 quesitos (a, b, c, d) e anotar ao lado 1 esqueleto **T-N-A-C** por quesito (evita esquecer qualquer subitem!). |
| **2h32 – 2h58** | **26 min** | **Rascunho enxuto** (ou direto por tópicos-frase estruturados para ganhar tempo). |
| **2h58 – 3h20** | **22 min** | **Redação definitiva a limpo** (letra legível, margens respeitadas, **25 a 30 linhas densas**). |
| **3h20 – 3h25** | **5 min** | **Checklist cirúrgico:** conferir quesitos a/b/c/d, vírgula entre sujeito e verbo, crases, `haver` impessoal e troca de `através de` por `por meio de`/`mediante`. |
| **3h25 – 3h55** | 30 min | Transcrição do cartão-resposta das objetivas com conferência dupla. |
| **3h55 – 4h30** | 35 min | Revisão final das objetivas marcadas em dúvida. |

> **Distribuição de linhas em 4 quesitos (30 linhas):** Parágrafo 1 = abertura direta (2 linhas) + quesito (a) (5 linhas) → Parágrafo 2 = quesito (b) (7 linhas) → Parágrafo 3 = quesito (c) (7 linhas) → Parágrafo 4 = quesito (d) (6 linhas) + fechamento de controle externo (3 linhas). Nunca gaste 14 linhas no quesito (a)!

### 4. As 4 Lentes do Controle Externo (o selo do 1º colocado)

Em qualquer estudo de caso do TCE-GO, feche raciocínios com pelo menos duas destas lentes:
- **Legalidade e Conformidade:** aderência a LGPD, Lei nº 14.133/2021, Lei nº 14.129/2021, LC Estadual nº 205/2025 e resoluções internas vigentes.
- **Auditabilidade e Rastreabilidade:** logs imutáveis, trilha de decisão, citações verificáveis, evidências de testes e *PIR*.
- **Economicidade e Valor Público:** pagamento por resultado, prevenção ao *vendor lock-in*, *FinOps*, reutilização e entrega efetiva ao cidadão.
- **Continuidade e Gestão de Riscos:** RPO/RTO, imutabilidade *air-gapped*, menor privilégio, *rollback* testado e supervisão humana.

### 5. Os 7 Erros que Derrubam Nota na FCC

1. **Omitir ou esmagar um quesito:** deixar (c) ou (d) em duas linhas rasas perde até 25 pontos brutos de uma só vez.
2. **Usar listas/tópicos soltos:** quando o enunciado pede texto dissertativo corrido, *bullets* penalizam severamente Adequação e Estrutura.
3. **Desrespeitar o limite de linhas:** estourar 30 linhas corta conteúdo avaliado; escrever menos de 20–22 linhas impede profundidade técnica.
4. **Usar voz pessoal ou tom opinativo:** evite "eu acho", "devemos", "nós"; use sempre "recomenda-se", "impõe-se", "cumpre", "observa-se".
5. **Citar norma revogada ou errar numeração interna:** memorize o quarteto do TCE-GO — **RN nº 13/2016** (CETI) | **RA nº 14/2024** (Governança Organizacional) | **RA nº 17/2024** (PSI/SGSI — *revogou a RA nº 11/2022*) | **RA nº 14/2025** (Estrutura e Diretoria de TI) — além da **LC Estadual nº 205/2025** (Política Estadual de Fomento à Inovação em IA) e do **PDTI 2025–2026**.
6. **Repetir conectivos pobres ou copiar o enunciado:** substitua "além disso" em sequência por *Ademais*, *Outrossim*, *Sob essa perspectiva*, *Por conseguinte*, *Em complemento* e *Não obstante*.
7. **Descuido de norma culta:** vírgula separando sujeito de verbo, crase antes de verbo/masculino, *houveram falhas* (correto: *houve falhas*), *onde* para conceitos abstratos (use *em que* / *no qual*) e *através de* para instrumento (use *por meio de* / *mediante*).

---

## Como Treinar com Este Caderno

1. **Simulado real (cronômetro 65 min):** Leia apenas o **Enunciado** e os **Quesitos** de um caso. Esconda o restante. Escreva à mão em folha pautada de 30 linhas.
2. **Autocorreção pelo Espelho FCC:** Pontue rigorosamente cada critério (`c1`–`c4`, `e1`–`e2`, `n1`). Se ficou abaixo de **80**, reescreva apenas o quesito deficiente no dia seguinte.
3. **Estudo da Tabela Anti-Marcar-X + Resposta-Modelo:** Sublinhe como os parágrafos conectam Tese → Norma → Aplicação → Controle sem nenhum tópico solto.

---

## Índice dos 12 Estudos de Caso

"""


def build_markdown(cases: list) -> str:
    parts = [GUIA_METODO]

    # Índice
    for c in cases:
        disciplinas = " · ".join(c["disciplinas_integradas"])
        parts.append(
            f"- **Caso {c['numero']:02d}** — [{c['titulo']}](#caso-{c['numero']:02d})  \n"
            f"  *{disciplinas}* | Dificuldade: **{c['dificuldade']}** | {c['tempo_sugerido_min']} min | {c['limite_linhas']} linhas\n"
        )

    parts.append("\n---\n")

    # Casos completos
    for c in cases:
        num = f"{c['numero']:02d}"
        parts.append(f"\n<a id=\"caso-{num}\"></a>\n\n## Caso {num}: {c['titulo']}\n\n")
        parts.append(
            f"**Disciplinas Integradas:** {', '.join(c['disciplinas_integradas'])}  \n"
            f"**Dificuldade:** {c['dificuldade']} | **Tempo Sugerido:** {c['tempo_sugerido_min']} min | **Limite:** {c['limite_linhas']} linhas | **Total:** 100 pontos\n\n"
        )

        parts.append("### Enunciado\n\n")
        for par in c["enunciado"].split("\n\n"):
            parts.append(f"{par.strip()}\n\n")

        parts.append("### Quesitos\n\n")
        for q in c["quesitos"]:
            parts.append(f"- **{q['letra']}) ({q['pontos']} pts):** {q['texto']}\n")
        parts.append(f"\n*Total dos quesitos: {sum(q['pontos'] for q in c['quesitos'])} pontos.*\n\n")

        parts.append("### Blindagem Anti-Marcar-X\n\n")
        parts.append("| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |\n")
        parts.append("| :--- | :--- | :--- |\n")
        for item in c["anti_marcar_x"]:
            pc = item["palavra_chave"].replace("|", "\\|")
            ec = item["erro_comum"].replace("|", "\\|")
            cd = item["como_dissertar"].replace("|", "\\|")
            parts.append(f"| **{pc}** | {ec} | {cd} |\n")
        parts.append("\n")

        parts.append("### Espelho de Correção FCC\n\n")
        parts.append("| ID | Categoria | Critério de Avaliação | Pontos |\n")
        parts.append("| :---: | :--- | :--- | :---: |\n")
        for e in c["espelho_fcc"]:
            crit = e["criterio"].replace("|", "\\|")
            parts.append(f"| `{e['id']}` | {e['categoria']} | {crit} | **{e['pontos']}** |\n")
        total_esp = sum(e["pontos"] for e in c["espelho_fcc"])
        parts.append(f"| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **{total_esp}** |\n\n")

        resp = c["resposta_modelo"].strip()
        words = len(resp.split())
        chars = len(resp)
        pars = [p.strip() for p in resp.split("\n\n") if p.strip()]
        lin_est = sum(max(1, (len(p) + 84) // 85) for p in pars)
        parts.append(f"### Resposta-Modelo (Nota 95–100 | {words} palavras · {chars} caracteres · ~{lin_est} linhas manuscritas densas)\n\n")
        for par in resp.split("\n\n"):
            parts.append(f"> {par.strip()}\n>\n")
        # Remove trailing empty blockquote line
        parts[-1] = parts[-1].rstrip(">\n") + "\n\n"

        parts.append(f"> **Dica de Ouro FCC:** {c['dica_ouro_fcc']}\n\n")
        parts.append("---\n")

    return "".join(parts)


def main() -> None:
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        cases = json.load(f)

    assert len(cases) == 12, f"Esperado 12 casos no JSON, encontrado {len(cases)}"
    md_content = build_markdown(cases)

    os.makedirs(os.path.dirname(MD_PATH), exist_ok=True)
    with open(MD_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(md_content)

    print(f"Caderno Markdown gerado com sucesso: {MD_PATH}")
    print(f"Tamanho: {os.path.getsize(MD_PATH)} bytes | Linhas: {md_content.count(chr(10)) + 1}")


if __name__ == "__main__":
    main()
