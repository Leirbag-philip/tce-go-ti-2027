# Caderno de Estudos de Caso Discursivos FCC — TCE-GO TI (Edital nº 01/2026)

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

- **Caso 01** — [Assistente de IA com RAG e Agentes (MCP) no TCE-GO: Governança, Alucinação, Engenharia de Contexto, LGPD e Segurança](#caso-01)  
  *IA & RAG · Sistemas Agentivos / MCP · Engenharia de Contexto · LGPD · Segurança da Informação* | Dificuldade: **Alta** | 65 min | 30 linhas
- **Caso 02** — [Incidente de Ransomware e Vazamento de Dados: PSI (RA nº 17/2024), ISO/IEC 27001/27002, LGPD, Backup 3-2-1-1-0 e Zero Trust](#caso-02)  
  *Segurança da Informação · Resposta a Incidentes · LGPD · Continuidade de Negócios · Zero Trust* | Dificuldade: **Alta** | 65 min | 30 linhas
- **Caso 03** — [Contratação de Fábrica de Software e Nuvem pela Lei nº 14.133/2021: ETP, TR, Segurança, SLAs/ANS e Governança](#caso-03)  
  *Lei nº 14.133/2021 · Contratações de TIC · Nuvem / FinOps · Segurança / LGPD · COBIT 2019 / ITIL v4* | Dificuldade: **Alta** | 65 min | 30 linhas
- **Caso 04** — [Migração de Monolito Legado para Microsserviços e Kubernetes: Arquitetura, SOLID, DevOps/CI-CD, Observabilidade e ITIL v4](#caso-04)  
  *Arquitetura de Software · Microsserviços / Kubernetes · SOLID · DevOps / CI-CD / Observabilidade · ITIL v4* | Dificuldade: **Alta** | 65 min | 30 linhas
- **Caso 05** — [Performance e Alta Disponibilidade em Banco de Dados Híbrido (PostgreSQL/Oracle + Redis + Vetorial)](#caso-05)  
  *Banco de Dados Relacional · Tuning SQL e Índices · ACID e Isolamento · Alta Disponibilidade · NoSQL / Redis / Vetorial* | Dificuldade: **Média-Alta** | 65 min | 30 linhas
- **Caso 06** — [Segurança de APIs REST/GraphQL e DevSecOps: OWASP Top 10, IAM/OAuth2/JWT, Hardening de Containers e Pentest](#caso-06)  
  *Segurança de APIs · OWASP Top 10 · IAM / OAuth 2.0 / OIDC / JWT · Containers / DevSecOps · Pentest* | Dificuldade: **Alta** | 65 min | 30 linhas
- **Caso 07** — [Transformação Digital no Setor Público: Lei nº 14.129/2021, ENGD, Interoperabilidade, ICP-Brasil e ISO/IEC 38500:2024](#caso-07)  
  *Governo Digital · Lei nº 14.129/2021 · ENGD (Decreto nº 12.069/2024) · Certificação Digital / ICP-Brasil · ISO/IEC 38500:2024* | Dificuldade: **Média-Alta** | 65 min | 30 linhas
- **Caso 08** — [Modernização de Infraestrutura Híbrida (On-Premises + Cloud): AD/LDAP, Redes (HTTP/2, HTTP/3, VPN, Firewall, LB), PowerShell e IaC](#caso-08)  
  *Infraestrutura Híbrida · Active Directory / LDAP / Kerberos · Redes (HTTP/2, HTTP/3, TLS, VPN, WAF) · PowerShell · IaC / Terraform* | Dificuldade: **Média-Alta** | 65 min | 30 linhas
- **Caso 09** — [Gestão de Projetos e Entrega Ágil de Sistema de Auditoria: PMBOK 8ª Edição, Scrum/Kanban, Requisitos, BPMN/UML e Testes](#caso-09)  
  *PMBOK 8ª Edição · Scrum / Kanban · Engenharia de Requisitos · BPMN 2.0 / UML 2.5 · Testes de Software* | Dificuldade: **Média-Alta** | 65 min | 30 linhas
- **Caso 10** — [Engenharia de Software Assistida por IA no Setor Público: Intent-Based Programming, Context Engineering, Dívida Técnica e Compliance](#caso-10)  
  *Engenharia de Software Assistida por IA · Intent-Based / Context Engineering · Qualidade e Dívida Técnica · Segurança / Supply Chain · Compliance / LC nº 205/2025* | Dificuldade: **Alta** | 65 min | 30 linhas
- **Caso 11** — [Auditoria de Dados e Ciência de Dados no Controle Externo: ML, Overfitting, Métricas, Viés e Explicabilidade](#caso-11)  
  *Ciência de Dados / Machine Learning · Avaliação de Modelos / Métricas · Ética e Viés Algorítmico · Explicabilidade (XAI) · LGPD / LC nº 205/2025* | Dificuldade: **Alta** | 65 min | 30 linhas
- **Caso 12** — [Governança Corporativa de TI e Alinhamento Estratégico no TCE-GO: CETI (RN nº 13/2016), RAs nº 14/2024 e nº 14/2025, PDTI e COBIT 2019](#caso-12)  
  *Governança Corporativa de TI · COBIT 2019 · ISO/IEC 38500:2024 · Normativos TCE-GO · PDTI 2025–2026* | Dificuldade: **Alta** | 65 min | 30 linhas

---

<a id="caso-01"></a>

## Caso 01: Assistente de IA com RAG e Agentes (MCP) no TCE-GO: Governança, Alucinação, Engenharia de Contexto, LGPD e Segurança

**Disciplinas Integradas:** IA & RAG, Sistemas Agentivos / MCP, Engenharia de Contexto, LGPD, Segurança da Informação  
**Dificuldade:** Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

Com o objetivo de acelerar a instrução processual nas unidades de fiscalização, a área técnica do Tribunal de Contas do Estado de Goiás (TCE-GO) propôs a implantação de um assistente baseado em Modelos de Linguagem de Grande Escala (LLMs) integrado a acervos internos de acórdãos, pareceres e processos de prestação de contas — parte deles contendo dados pessoais e informações sob sigilo legal. O protótipo inicial, contudo, limitava-se a enviar documentos extensos diretamente na janela de contexto de um provedor externo em nuvem, sem controle granular de acesso, gerando citações jurisprudenciais inexistentes, perda de relevância em trechos longos e exposição potencial de dados pessoais.

Em fase subsequente, a equipe planeja evoluir a solução para um sistema agentivo conectado via Model Context Protocol (MCP) aos sistemas corporativos de tramitação, consulta financeira e emissão de despachos preliminares. Durante testes em homologação, verificou-se que um documento externo em PDF continha instruções textuais ocultas capazes de induzir o agente a tentar acionar uma ferramenta de exportação de autos restritos. Considerando o arcabouço normativo aplicável ao TCE-GO, em especial a LGPD (Lei nº 13.709/2018), a Resolução Administrativa nº 17/2024 e a Lei Complementar Estadual nº 205/2025, redija texto dissertativo-argumentativo respondendo fundamentadamente aos quesitos a seguir.

### Quesitos

- **a) (25 pts):** Justifique tecnicamente a adoção de arquitetura RAG (Retrieval-Augmented Generation) com engenharia de contexto em detrimento do envio integral de documentos ou do fine-tuning isolado, indicando como mitigar alucinações e aferir a fidelidade das respostas.
- **b) (25 pts):** Analise os riscos de segurança específicos do uso de agentes integrados via MCP — incluindo o incidente simulado no PDF — e proponha controles técnicos de contenção e supervisão humana.
- **c) (25 pts):** Fundamente as exigências da LGPD (Lei nº 13.709/2018) e da Política de Segurança da Informação do TCE-GO (RA nº 17/2024) aplicáveis ao tratamento de dados pessoais e sigilosos no provedor em nuvem e no índice vetorial.
- **d) (25 pts):** Indique as diretrizes de governança, transparência, explicabilidade e conformidade com a LC Estadual nº 205/2025 necessárias antes da entrada em produção no controle externo.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **RAG / Grounding e Engenharia de Contexto** | Escrever apenas que 'RAG melhora a IA e evita alucinação', sem explicar o pipeline de recuperação, a diferença para fine-tuning ou as métricas de avaliação. | Conectar chunking semântico, busca híbrida (BM25 e vetorial com reranking), filtro prévio por ACL e métricas de retrieval/geração (Recall@k e Faithfulness) à redução de alucinações e ao fenômeno lost-in-the-middle no acervo dinâmico do TCE-GO. |
| **MCP e Injeção Indireta de Prompt** | Tratar o MCP como um 'framework de RAG' ou sugerir apenas 'dizer no prompt para o agente não obedecer ao PDF'. | Explicar que o MCP padroniza a interface cliente-servidor (Resources e Tools), que o ataque descrito é Prompt Injection Indireta (OWASP LLM01) e que sua mitigação exige allowlist de ferramentas, OAuth/menor privilégio, sandbox, validação determinística e human-in-the-loop para ações de escrita. |
| **LGPD no Poder Público e Sigilo Vetorial** | Afirmar que o Tribunal precisa coletar consentimento de todos os jurisdicionados ou omitir que embeddings preservam informação semântica sensível. | Articular os arts. 6º (finalidade e necessidade), 7º, 23 (competência legal e interesse público) e 46 da Lei nº 13.709/2018 com a RA nº 17/2024, exigindo zero data retention no provedor, criptografia e filtragem de ACL antes da injeção do trecho recuperado. |
| **LC Estadual nº 205/2025 e Decisão Humana** | Tratar o assistente como substituto automático do auditor de controle externo ou ignorar a norma estadual de IA. | Vincular a solução à Política Estadual de Fomento à Inovação em IA (LC nº 205/2025) e ao art. 20 da LGPD, assegurando transparência, explicabilidade, rastreabilidade de citações, preferência por padrões abertos interoperáveis e revisão humana obrigatória antes de atos de controle externo. |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Justificativa de RAG híbrido + engenharia de contexto (versus prompt gigante/context rot e fine-tuning), citando chunking, ACL, temperature baixa, citações verificáveis e métricas (Recall@k, Faithfulness/Groundedness). | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Identificação de injeção indireta de prompt (OWASP LLM01) em arquitetura MCP (Resources/Tools), com controles: allowlist, menor privilégio/OAuth, sandbox, guardrails, logs de tool calls e human-in-the-loop em ações de escrita/exportação. | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Aplicação correta da LGPD (arts. 6º, 7º/23 — dispensa de consentimento geral no exercício de competência legal — e art. 46) e da RA nº 17/2024 (PSI/SGSI), contemplando minimização, zero data retention, criptografia e ACL no índice vetorial. | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Governança institucional e conformidade com a LC Estadual nº 205/2025 e LGPD (art. 20), destacando explicabilidade, auditabilidade, testes de regressão (evals), preferência por padrões abertos/interoperáveis e validação humana final. | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 320 palavras · 2269 caracteres · ~28 linhas manuscritas densas)

> A implantação segura de um assistente inteligente no TCE-GO exige arquitetura RAG (Retrieval-Augmented Generation) aliada à engenharia de contexto, pois o fine-tuning custa caro, atualiza-se lentamente e tende a memorizar dados sigilosos nos pesos do modelo, enquanto janelas extensas degradam a atenção por excesso de ruído (context rot). Na indexação, acórdãos e pareceres passam por chunking semântico e busca híbrida (BM25 e vetorial com reranking) com lista de controle de acesso (ACL); na consulta, apenas trechos autorizados sustentam o prompt com citação obrigatória e baixa temperatura, aferindo-se qualidade por suítes de evals (Recall@k e Faithfulness).
>
> Na evolução agentiva via Model Context Protocol (MCP), a padronização cliente-servidor de Resources e Tools amplia a superfície de ataque. O PDF malicioso caracteriza injeção indireta de prompt (OWASP LLM01), agravada por agência excessiva. Como instruções textuais no prompt são insuficientes, impõem-se controles determinísticos: allowlist de ferramentas, menor privilégio via OAuth, segregação entre leitura e escrita, sandbox isolado, guardrails de entrada e saída e logs imutáveis das chamadas. Ações sensíveis, como exportar autos ou expedir despachos, exigem revisão humana explícita (human-in-the-loop).
>
> Sob a LGPD (Lei nº 13.709/2018) e a PSI do TCE-GO (RA nº 17/2024, integrada ao SGSI), o exercício de competências constitucionais dispensa consentimento genérico (arts. 7º e 23), mas mantém os princípios de finalidade, necessidade e responsabilização (art. 6º) e medidas técnicas eficazes (art. 46). O provedor em nuvem deve vedar treinamento, garantir retenção zero e criptografia, cabendo ao Tribunal anonimizar dados dispensáveis e aplicar filtro prévio de ACL no índice vetorial.
>
> Antes de entrar em produção, cumpre observar a Política Estadual de Fomento à Inovação em IA (LC Estadual nº 205/2025), priorizando transparência, auditabilidade e padrões abertos interoperáveis. Em consonância com o art. 20 da LGPD, o sistema deve apenas subsidiar a instrução, exibindo fontes verificáveis e assegurando explicabilidade e decisão humana fundamentada. Por conseguinte, RAG auditável, contenção determinística e conformidade protegem o sigilo e o devido processo legal no controle externo.

> **Dica de Ouro FCC:** A FCC costuma armar duas ciladas fatais nesse tema: (1) induzir o candidato a propor 'fine-tuning para atualizar jurisprudência' (errado: conhecimento dinâmico e sigiloso com citação exige RAG com ACL); e (2) aceitar 'reforçar o system prompt' como defesa suficiente contra Prompt Injection Indireta em agentes MCP (errado: defesa eficaz é arquitetural — menor privilégio, sandbox, validação determinística e human-in-the-loop).

---

<a id="caso-02"></a>

## Caso 02: Incidente de Ransomware e Vazamento de Dados: PSI (RA nº 17/2024), ISO/IEC 27001/27002, LGPD, Backup 3-2-1-1-0 e Zero Trust

**Disciplinas Integradas:** Segurança da Informação, Resposta a Incidentes, LGPD, Continuidade de Negócios, Zero Trust  
**Dificuldade:** Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

Durante a madrugada, o monitoramento do TCE-GO detectou tráfego anômalo de exfiltração de arquivos seguido da criptografia parcial de servidores de aplicação e de um repositório de processos que armazenava dados pessoais e cadastrais de gestores e servidores públicos. A investigação preliminar apontou comprometimento de uma credencial administrativa de acesso remoto via VPN sem autenticação multifator (MFA), permitindo movimentação lateral pela rede interna plana até alcançar servidores de arquivos e parte dos backups conectados on-line ao mesmo domínio do diretório corporativo.

Em reunião extraordinária de crise, a gestão propôs formatar imediatamente todas as máquinas atingidas para restabelecer o atendimento pela manhã e evitar repercussão externa, sem acionar a ANPD nem revisar a arquitetura de rede. Diante desse cenário, redija texto dissertativo-argumentativo à luz da Resolução Administrativa nº 17/2024 do TCE-GO, das normas ABNT NBR ISO/IEC 27001 e 27002, do NIST SP 800-61, da LGPD (Lei nº 13.709/2018) e da arquitetura Zero Trust (NIST SP 800-207), respondendo integralmente aos quesitos abaixo.

### Quesitos

- **a) (25 pts):** Conduza a crítica à proposta de formatação imediata e descreva as fases corretas de resposta a incidentes (NIST SP 800-61), vinculando-as à PSI vigente do TCE-GO (RA nº 17/2024) e às normas ISO/IEC 27001/27002.
- **b) (25 pts):** Avalie as obrigações legais decorrentes da suspeita de exfiltração de dados pessoais segundo a LGPD (arts. 46 e 48), esclarecendo o papel do Encarregado (DPO) e os critérios para comunicação à ANPD e aos titulares.
- **c) (25 pts):** Proponha a estratégia técnica de backup e continuidade de negócios para eliminar o ponto único de falha observado, diferenciando snapshot, replicação e a regra 3-2-1-1-0 com referência a RPO, RTO e PCN/DRP.
- **d) (25 pts):** Estruture a evolução da arquitetura de rede e identidade do modelo perimetral comprometido para Zero Trust (NIST SP 800-207), detalhando controles para impedir movimentação lateral.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **RA nº 17/2024 vs RA nº 11/2022** | Citar a Resolução Administrativa nº 11/2022 (revogada) ou apenas dizer 'seguir a política interna de segurança'. | Indicar expressamente que vigora a RA nº 17/2024 (PSI/SGSI do TCE-GO, que revogou a RA nº 11/2022), articulada à ISO/IEC 27001 (requisitos do SGSI) e à ISO/IEC 27002:2022 (controles práticos de gestão de incidentes e segurança). |
| **Contenção e Preservação Forense** | Concordar com 'formatar e restaurar rápido' ou confundir erradicação com desligamento destrutivo. | Rejeitar a formatação precipitada por destruir evidências voláteis (memória, logs e cadeia de custódia), estruturando as quatro fases do NIST SP 800-61: Preparação, Detecção e Análise, Contenção/Erradicação/Recuperação e Pós-Incidente (lições aprendidas). |
| **Comunicação de Incidente (LGPD art. 48)** | Afirmar que omitir o incidente evita sanções ou que qualquer evento interno sem risco gera notificação indistinta. | Esclarecer que a exfiltração de dados pessoais com potencial risco ou dano relevante exige comunicação pelo controlador à ANPD e aos titulares em prazo razoável (art. 48 da LGPD), intermediada pelo Encarregado (DPO), documentando medidas de mitigação (art. 46). |
| **Backup 3-2-1-1-0 e Zero Trust** | Dizer 'fazer backup na nuvem e usar VPN mais forte' como solução completa. | Demonstrar que snapshots e replicação propagam ransomware, impondo backup 3-2-1-1-0 (cópia imutável/air-gapped fora do domínio AD, 0 erros em restore) ancorado em RPO/RTO e PCN/DRP; e substituir a rede plana por Zero Trust (verificação explícita, MFA resistente a phishing, menor privilégio e microssegmentação). |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Crítica técnica à formatação imediata (destruição de evidências forenses), descrição das 4 fases NIST SP 800-61 e articulação com a RA nº 17/2024 (revogadora da RA nº 11/2022) e ISO/IEC 27001/27002 (requisitos do SGSI x controles). | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Aplicação da LGPD (arts. 46 e 48), atuação do Encarregado (DPO), critério de risco ou dano relevante, comunicação à ANPD e aos titulares em prazo razoável e vedação ao ocultamento do vazamento. | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Diferenciação clara entre snapshot, replicação e backup; regra 3-2-1-1-0 (imutável/air-gapped, segregado do domínio e testado); e vinculação a RPO, RTO, BIA e PCN/DRP. | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Transição para Zero Trust (NIST SP 800-207): verificação contínua explícita (PDP/PEP), MFA forte (ex.: FIDO2), menor privilégio/PAM, microssegmentação e suposição de violação (assume breach). | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 314 palavras · 2188 caracteres · ~28 linhas manuscritas densas)

> No incidente de ransomware com indícios de exfiltração no TCE-GO, formatar imediatamente os ativos mostra-se tecnicamente inadequado, pois destrói evidências voláteis, viola a cadeia de custódia forense e impede apurar o vetor de intrusão. À luz da PSI vigente (RA nº 17/2024, que revogou a RA nº 11/2022 e instituiu o SGSI) e das normas ISO/IEC 27001 (requisitos) e 27002 (controles), cumpre seguir as quatro fases do NIST SP 800-61: Preparação; Detecção e Análise (triagem de IOCs, memória e logs); Contenção (isolamento lógico e revogação da VPN), Erradicação e Recuperação validada; e Atividade Pós-Incidente com causa raiz e lições aprendidas.
>
> Juridicamente, ocultar o evento afronta os deveres de transparência e responsabilização da LGPD (Lei nº 13.709/2018). Confirmada exfiltração de dados pessoais capaz de gerar risco ou dano relevante, o Tribunal, na condição de controlador, deve comunicá-la formalmente à ANPD e aos titulares em prazo razoável (art. 48), informando natureza dos dados, riscos e medidas corretivas. Essa interlocução compete ao Encarregado (DPO), cabendo comprovar as salvaguardas técnicas e administrativas previamente adotadas (art. 46).
>
> No eixo de resiliência, a cifra dos backups expôs dependência indevida do domínio comprometido. Snapshots locais e replicação favorecem disponibilidade, mas propagam ransomware e não substituem cópia independente. Impõe-se adotar a regra 3-2-1-1-0: três cópias em duas mídias distintas, uma off-site, uma imutável ou air-gapped (fora do Active Directory afetado) e zero erros comprovados em testes periódicos de restauração. Tais metas integram o PCN/DRP, parametrizado por RPO (perda máxima de dados) e RTO (tempo máximo de parada).
>
> Por fim, a rede interna plana e a VPN sem MFA exigem migração para arquitetura Zero Trust (NIST SP 800-207): nunca confiar implicitamente, sempre verificar e assumir violação. Recomenda-se verificação contínua de identidade, dispositivo e contexto via PDP/PEP, MFA resistente a phishing (FIDO2), acesso privilegiado temporário (PAM/JIT) e microssegmentação com mTLS. Assim, forense, conformidade, recuperação imutável e Zero Trust asseguram continuidade segura ao controle externo.

> **Dica de Ouro FCC:** Três erros eliminatórios clássicos na FCC neste tema: citar a RA nº 11/2022 já revogada em vez da RA nº 17/2024; confundir RPO (perda de dados aceitável — frequência de backup) com RTO (tempo de indisponibilidade aceitável); e afirmar que replicação de banco de dados dispensa backup imutável air-gapped.

---

<a id="caso-03"></a>

## Caso 03: Contratação de Fábrica de Software e Nuvem pela Lei nº 14.133/2021: ETP, TR, Segurança, SLAs/ANS e Governança

**Disciplinas Integradas:** Lei nº 14.133/2021, Contratações de TIC, Nuvem / FinOps, Segurança / LGPD, COBIT 2019 / ITIL v4  
**Dificuldade:** Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

O TCE-GO pretende contratar, de forma integrada ou em lotes distintos, serviços contínuos de fábrica de software sob demanda e infraestrutura de computação em nuvem pública (IaaS e PaaS) para hospedar novos sistemas de auditoria eletrônica. A minuta inicial elaborada por uma unidade requisitante propõe remuneração fixa mensal por mera alocação de desenvolvedores (homem-hora), indica nominalmente um único provedor de nuvem sem justificativa técnica formal e omite cláusulas de portabilidade, métricas de nível de serviço e exigências de segurança da informação.

Além disso, não há estimativa de consumo elástico nem definição de papéis entre Tribunal e contratadas quanto à proteção de dados pessoais e fiscalização contratual. Considerando a Lei nº 14.133/2021, a LGPD, a RA nº 17/2024 do TCE-GO e os referenciais COBIT 2019 e ITIL v4, redija texto dissertativo-argumentativo abordando todos os quesitos apresentados.

### Quesitos

- **a) (25 pts):** Estruture o planejamento da contratação conforme o art. 18 da Lei nº 14.133/2021, demonstrando o conteúdo indispensável do Estudo Técnico Preliminar (ETP), do Termo de Referência (TR) e da justificativa quanto ao parcelamento e à vedação ao direcionamento de marca.
- **b) (25 pts):** Critique a remuneração por alocação de homem-hora e proponha modelo de medição por resultados e SLAs/ANS, bem como cláusulas de prevenção ao vendor lock-in e governança financeira (FinOps) em nuvem.
- **c) (25 pts):** Defina os requisitos de segurança da informação, propriedade intelectual e LGPD exigíveis no TR à luz do modelo de responsabilidade compartilhada e da RA nº 17/2024 do TCE-GO.
- **d) (25 pts):** Articule os papéis de gestão e fiscalização contratual aos referenciais COBIT 2019 e ITIL v4, diferenciando SLA, OLA e contrato de apoio (UC) no controle de fornecedores.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **ETP e Termo de Referência (art. 18)** | Dizer apenas 'fazer licitação por pregão e elaborar edital com ETP e TR' sem diferenciar a função de cada artefato. | Separar DFD, ETP (viabilidade, análise de alternativas como nuvem vs on-premises, parcelamento em lotes e estimativa de custo), TR (especificações técnicas, critérios de medição, sanções e modelo de execução) e Mapa de Riscos, impugnando a indicação de marca sem padronização ou justificativa técnica robusta. |
| **Pagamento por Resultado vs Homem-Hora** | Propor apenas 'acompanhar o ponto dos terceirizados da fábrica de software'. | Condenar o pagamento por mera disponibilidade de mão de obra (risco de baixa produtividade e apontamento de controle externo), defendendo remuneração vinculada a entregas aferíveis (ex.: UST/APF calibradas com critérios de qualidade, retrabalho e aceite) e glosas proporcionais ao descumprimento de ANS/SLA. |
| **Vendor Lock-in e FinOps** | Citar 'usar nuvem porque é mais barato' sem tratar custos variáveis (OpEx) ou saída contratual. | Exigir APIs e formatos abertos, portabilidade de dados/artefatos, plano de transição/desmobilização (exit strategy) e práticas FinOps (tagging por centro de custo, budgets, alertas automáticos, right-sizing e desligamento de ociosos) para prevenir antieconomicidade. |
| **SLA, OLA, UC e Responsabilidade Compartilhada** | Dizer que na nuvem 'toda a segurança e LGPD passam a ser responsabilidade do fornecedor'. | Distinguir controlador (TCE-GO) e operador (contratadas), reforçar que classificação de dados, IAM e conformidade LGPD são indelegáveis, e relacionar SLA (externo ao cliente), OLA (interno da TI) e UC (contrato com provedor/fábrica) sob COBIT 2019 (APO10/MEA) e ITIL v4 (Gestão de Fornecedores). |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Fase preparatória (art. 18 da Lei nº 14.133/2021): DFD, ETP (viabilidade, alternativas, parcelamento nuvem/fábrica, estimativa), TR e Mapa de Riscos; vedação ao direcionamento injustificado de marca e escolha da modalidade (pregão para serviços comuns). | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Crítica técnica à remuneração por homem-hora; adoção de pagamento por resultado (UST/PF/entregas aceitas) com SLA/ANS e glosas; cláusulas anti-lock-in (portabilidade, padrões abertos, exit strategy) e práticas FinOps para OpEx elástico. | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Responsabilidade compartilhada (IaaS/PaaS) sem delegação de IAM/dados/LGPD; papéis controlador x operador; segurança da informação (RA nº 17/2024, criptografia, logs, retenção zero) e cessão integral de propriedade intelectual do código desenvolvido sob encomenda. | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Segregação de gestão e fiscalização contratual (gestor, fiscal técnico e administrativo), integração com COBIT 2019 (governança EDM e gestão APO10/MEA) e ITIL v4 (dimensão Parceiros e Fornecedores), diferenciando SLA, OLA e UC. | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 304 palavras · 2139 caracteres · ~26 linhas manuscritas densas)

> A minuta submetida ao TCE-GO contraria a fase preparatória da Lei nº 14.133/2021 (art. 18). Impõe-se formalizar o DFD e elaborar Estudo Técnico Preliminar (ETP) comprovando viabilidade técnica e econômica, comparando alternativas (local, nuvem e híbrida), estimando consumo elástico e avaliando o parcelamento em lotes distintos (fábrica de software e nuvem) para ampliar a competitividade. A indicação nominal de provedor único sem justificativa técnica formal fere a isonomia; logo, o Termo de Referência (TR) deve fixar especificações objetivas, acompanhado do Mapa de Riscos e licitado, em regra, por pregão eletrônico para serviços comuns de TIC.
>
> Na execução, cumpre rejeitar o pagamento fixo por alocação de homem-hora, censurado pelo controle externo por remunerar esforço improdutivo. Recomenda-se aferição por resultados mensuráveis (pontos de função ou UST vinculados a entregas aceitas e qualidade), com SLAs/ANS objetivos e glosas proporcionais. Para prevenir vendor lock-in, o TR deve exigir APIs e formatos abertos, portabilidade integral de dados e plano de desmobilização (exit strategy). Diante do OpEx variável da nuvem, impõe-se FinOps: tagging por unidade, tetos orçamentários, alertas, right-sizing e desligamento de ociosos.
>
> Quanto à segurança e à propriedade intelectual, incidem a RA nº 17/2024 e a LGPD. Em IaaS e PaaS, apesar da responsabilidade compartilhada pela infraestrutura e runtime, classificação de dados, gestão de identidades e acessos (IAM) e conformidade legal permanecem indelegáveis ao Tribunal (controlador), atuando as contratadas como operadoras. Exigem-se criptografia, logs auditáveis, retenção zero após encerramento e cessão integral do código desenvolvido sob encomenda.
>
> Na fiscalização contratual, segregam-se gestor, fiscal técnico e fiscal administrativo, apoiados pelo COBIT 2019 (supervisão EDM e gestão APO/MEA) e pela dimensão Parceiros e Fornecedores da ITIL v4. O SLA prometido às áreas usuárias jamais deve exceder o suportado pelos OLAs internos da TI e pelos contratos de apoio (UCs) externos. Assim, planejamento rigoroso, pagamento por valor e controle resguardam o erário.

> **Dica de Ouro FCC:** Pegadinha recorrente da FCC: confundir parcelamento de lotes (fábrica ≠ nuvem, para ampliar competição) com contratação única por 'comodidade', e esquecer que, mesmo em contratos SaaS/PaaS/IaaS com SLA alto, a governança de dados, o IAM e a responsabilidade legal de controlador na LGPD jamais são terceirizados.

---

<a id="caso-04"></a>

## Caso 04: Migração de Monolito Legado para Microsserviços e Kubernetes: Arquitetura, SOLID, DevOps/CI-CD, Observabilidade e ITIL v4

**Disciplinas Integradas:** Arquitetura de Software, Microsserviços / Kubernetes, SOLID, DevOps / CI-CD / Observabilidade, ITIL v4  
**Dificuldade:** Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

O principal sistema de controle processual do TCE-GO opera há doze anos como um monolito fortemente acoplado, com base de dados única e implantações manuais em janela noturna que frequentemente causam indisponibilidade após correções emergenciais não validadas. Diante do aumento de demanda em períodos de fechamento de contas, uma consultoria recomendou reescrever integralmente o sistema do zero (big bang) em trinta microsserviços independentes sobre Kubernetes, compartilhando o mesmo esquema relacional legado para acelerar o cronograma.

Ocorre que a equipe interna possui maturidade inicial em contêineres, ainda não dispõe de esteira automatizada de entrega contínua nem de rastreamento distribuído, e registra incidentes recorrentes após mudanças sem aprovação formal ou plano de retorno testado. Com base em engenharia de software, DevOps, Kubernetes, OpenTelemetry e ITIL v4, elabore texto dissertativo-argumentativo respondendo integralmente aos quesitos formulados.

### Quesitos

- **a) (25 pts):** Avalie criticamente a proposta de reescrita big bang em trinta microsserviços com banco compartilhado, recomendando alternativa arquitetural incremental coerente com a maturidade da equipe e os princípios SOLID.
- **b) (25 pts):** Projete a estratégia de orquestração em Kubernetes e entrega contínua (CI/CD), distinguindo estratégias de deploy, probes e práticas de versionamento e branching voltadas às métricas DORA.
- **c) (25 pts):** Especifique a arquitetura de observabilidade (métricas, logs e traces) com OpenTelemetry, esclarecendo como ela se diferencia do monitoramento tradicional e reduz o MTTR em sistemas distribuídos.
- **d) (25 pts):** Enquadre as falhas de implantação na prática de Habilitação de Mudança da ITIL v4, diferenciando os tipos de mudança e propondo controles para evitar novas indisponibilidades.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **Microsserviços vs Monolito Modular / Strangler Fig** | Aplaudir a migração total para trinta microsserviços por 'ser mais moderno' e ignorar o banco de dados compartilhado. | Alertar que banco compartilhado gera 'monolito distribuído' (alto acoplamento e falhas em cascata) e que big bang amplia o risco operacional; recomendar modularização prévia (alta coesão, baixo acoplamento, SRP e DIP) e extração incremental pelo padrão Strangler Fig com database per service. |
| **CI/CD e Kubernetes Probes** | Trocar Continuous Delivery por Deployment ou recomendar Liveness probe apontando para o banco de dados. | Propor Trunk-Based Development com feature flags, artefato imutável único (build once, deploy many), deploy Canary/Blue-Green, e diferenciar Startup, Readiness (retira do tráfego sem reiniciar) e Liveness probe (reinicia apenas em deadlock local), medindo sucesso pelas quatro métricas DORA. |
| **Observabilidade e OpenTelemetry** | Citar 'instalar Prometheus e ver CPU' como se isso resolvesse falhas em sistemas distribuídos. | Explicar que monitoramento alerta SE falhou, enquanto observabilidade esclarece POR QUE falhou em cenários inéditos, unificando métricas (SLI/SLO), logs estruturados com correlação por trace_id e traces distribuídos via OpenTelemetry (vendor-neutral). |
| **ITIL v4 — Habilitação de Mudança** | Afirmar que toda mudança — inclusive rotina pré-aprovada — precisa de reunião do CAB, ou dispensar revisão em emergências. | Diferenciar Mudança Padrão (baixo risco, pré-autorizada), Normal (avaliação e autorização formal proporcional) e Emergencial (fluxo acelerado, exigindo documentação e Revisão Pós-Implementação — PIR), vinculando rollback testado ao ITSM. |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Crítica ao big bang e ao banco compartilhado ('monolito distribuído'); avaliação de maturidade (monolito modular vs microsserviços); aplicação de alta coesão, baixo acoplamento e SOLID (ex.: SRP/DIP); migração incremental via Strangler Fig e database per service. | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Kubernetes (Deployment, Service, Ingress, ConfigMap/Secret protegido), probes (Startup/Readiness/Liveness sem derrubar por falha do BD), pipeline CI/CD (distinguindo Continuous Delivery e Deployment), Trunk-Based + Canary/Blue-Green e 4 métricas DORA. | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Os 3 pilares (métricas com SLI/SLO, logs estruturados imutáveis, traces distribuídos/spans) padronizados com OpenTelemetry; distinção entre monitoramento e observabilidade; impacto direto na redução do MTTR e auditabilidade. | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Prática Habilitação de Mudança da ITIL v4; diferenciação precisa entre mudança Padrão, Normal e Emergencial; exigência de avaliação de risco, janela, plano de rollback testado e PIR (Revisão Pós-Implementação), além de gestão de incidente/problema. | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 297 palavras · 2116 caracteres · ~27 linhas manuscritas densas)

> A reescrita big bang em trinta microsserviços impõe risco excessivo frente à baixa maturidade operacional da equipe do TCE-GO. Além disso, compartilhar o esquema relacional legado gera o antipadrão de monolito distribuído, preservando acoplamento, latência de rede e complexidade transacional sem ganho real. Recomenda-se consolidar primeiro um monolito modular — orientado à alta coesão, ao baixo acoplamento e aos princípios SOLID (sobretudo SRP e DIP) — e extrair gradualmente os domínios de maior gargalo via padrão Strangler Fig, com API Gateway e banco isolado por serviço (database per service).
>
> Em Kubernetes, adotam-se artefatos imutáveis (build once, deploy many), ConfigMaps e cofres externos para credenciais (pois Secrets nativos apenas codificam em Base64, exigindo criptografia em repouso e RBAC). Startup e Readiness probes retiram Pods indisponíveis do Service sem reiniciá-los, enquanto Liveness checa apenas saúde local — jamais o banco externo, evitando reinícios em cascata. A esteira CI/CD deve empregar Trunk-Based Development, feature flags, Continuous Delivery (gate manual, distinta do Deployment automático) e liberação Canary, monitorando as quatro métricas DORA: frequência, lead time, taxa de falha e MTTR.
>
> Como o monitoramento tradicional apenas alerta se algo falhou, impõe-se observabilidade padronizada com OpenTelemetry (vendor-neutral) para investigar por que falhou em cenários inéditos. Seus três pilares atuam correlacionados: métricas de séries temporais (SLI/SLO de latência, erro e saturação), logs estruturados e imutáveis com request_id para auditoria e traces distribuídos (spans ponta a ponta), reduzindo o MTTR nos picos de fechamento de contas.
>
> Por fim, as quedas noturnas decorrem de falhas na prática de Habilitação de Mudança da ITIL v4. Cumpre classificar alterações em Padrão (baixo risco, pré-autorizada), Normal (avaliação formal, testes e janela) e Emergencial (rito acelerado com registro e Revisão Pós-Implementação — PIR). Associando rollback automatizado, ITSM e Gestão de Problemas, o Tribunal moderniza a plataforma com continuidade e rastreabilidade.

> **Dica de Ouro FCC:** Na FCC, recomendar 'microsserviços para tudo' sem avaliar maturidade ou ignorar que banco compartilhado quebra o princípio do desacoplamento derruba drasticamente a nota. Sempre cite o padrão Strangler Fig e diferencie Readiness de Liveness probe.

---

<a id="caso-05"></a>

## Caso 05: Performance e Alta Disponibilidade em Banco de Dados Híbrido (PostgreSQL/Oracle + Redis + Vetorial)

**Disciplinas Integradas:** Banco de Dados Relacional, Tuning SQL e Índices, ACID e Isolamento, Alta Disponibilidade, NoSQL / Redis / Vetorial  
**Dificuldade:** Média-Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

Um sistema crítico de fiscalização e consulta jurisprudencial do TCE-GO, apoiado em bancos relacionais PostgreSQL e Oracle, passou a apresentar lentidão severa nos horários de pico. A auditoria de banco identificou consultas com curinga à esquerda em cláusulas LIKE, ausência de índices em chaves estrangeiras, leituras repetitivas de tabelas de parâmetros estáticos, problema N+1 na camada de aplicação e degradação progressiva por acúmulo de tuplas mortas no PostgreSQL. Paralelamente, cogita-se migrar os registros financeiros de empenhos e multas para um armazenamento em memória a fim de ganhar velocidade.

Além disso, o projeto prevê disponibilizar busca semântica sobre milhares de decisões e garantir continuidade operacional mesmo diante de falha em um centro de dados, tendo sido sugerido que a replicação assíncrona dispensaria rotinas de backup. Considerando os fundamentos de modelagem, tuning, ACID, persistência poliglota, alta disponibilidade e embeddings vetoriais, redija texto dissertativo-argumentativo respondendo a todos os quesitos.

### Quesitos

- **a) (25 pts):** Diagnostique as causas de lentidão descritas e proponha plano técnico de tuning SQL, indexação adequada (B-Tree, GIN), manutenção MVCC e ajuste de modelagem sem comprometer a integridade transacional.
- **b) (25 pts):** Avalie a proposta de migrar registros de empenhos e multas para armazenamento em memória sob a ótica das propriedades ACID, níveis de isolamento SQL e persistência poliglota com Redis.
- **c) (25 pts):** Estruture a arquitetura de alta disponibilidade (PostgreSQL e Oracle) diferenciando replicação síncrona, assíncrona e failover, e refute tecnicamente a ideia de que replicação substitui backup.
- **d) (25 pts):** Projete a camada de busca semântica com embeddings e índices ANN (HNSW ou IVF), explicando como conciliar desempenho vetorial com controle de acesso e consistência frente à base relacional.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **Diagnóstico e Tuning (não 'comprar mais RAM')** | Propor apenas escalar verticalmente CPU e memória ou criar índices em todas as colunas da tabela. | Indicar uso de EXPLAIN ANALYZE para confirmar planos de execução, explicar que LIKE '%termo' inutiliza B-Tree (resolvível com índice GIN/trigram ou busca textual), eliminar N+1 via JOIN/batch, alertar sobre o overhead de índices em escritas e ativar tuning do autovacuum no PostgreSQL (MVCC/bloat/wraparound). |
| **ACID e Persistência Poliglota** | Aceitar colocar empenhos e multas em Redis ou confundir Read Committed com Serializable. | Preservar dados financeiros em SGBD relacional normalizado (até 3FN) pelas garantias ACID e integridade referencial (nível padrão Read Committed; elevação pontual onde necessário), reservando o Redis em memória para cache (cache-aside com TTL), sessões e rate limiting. |
| **Replicação Síncrona vs Assíncrona e Backup** | Afirmar que replicação assíncrona tem RPO = 0 ou que replica apenas dados íntegros. | Diferenciar replicação síncrona (RPO = 0, maior latência) de assíncrona (baixa latência, RPO > 0 por lag), citar WAL/streaming replication (PostgreSQL) e Redo/Undo/Data Guard (Oracle), e refutar a dispensa de backup porque DELETE acidental ou ransomware propaga-se ao standby. |
| **Busca Vetorial e ANN (HNSW / IVF)** | Escrever apenas 'usar banco vetorial com IA' sem explicar métrica de distância ou índice aproximado. | Descrever embeddings densos em pgvector ou motor dedicado com similaridade cosseno/produto interno, justificar ANN (HNSW para alto recall e baixa latência em RAM versus IVF para menor memória), filtrar por metadados/ACL e sincronizar atualizações/exclusões com a tabela relacional oficial. |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Uso de EXPLAIN ANALYZE; falha do B-Tree em LIKE '%x' e uso de GIN/full-text; eliminação de N+1 e índices em FKs (com cautela ao overhead de escrita); ajuste de autovacuum/MVCC (bloat e wraparound); 3FN transacional vs Materialized View para leitura. | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Recusa da migração de dados financeiros ao armazenamento em memória; fundamentação em ACID (durabilidade via WAL/redo), integridade referencial e níveis de isolamento (Read Committed padrão, anomalias); persistência poliglota com Redis (cache/sessões/rate limiting e TTL). | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Replicação síncrona (RPO=0, maior latência) vs assíncrona (RPO>0), failover controlado; mecanismos PostgreSQL (WAL/streaming) e Oracle (Redo/Undo, RAC/Data Guard); refutação explícita de que replicação substitui backup (erro lógico/ransomware propagado). | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Embeddings semânticos, distância cosseno/euclidiana/produto interno, trade-off busca exata O(n·d) vs ANN (HNSW vs IVF), pré-filtragem por ACL/metadados e consistência/expurgo sincronizado com o registro autoritativo relacional. | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 301 palavras · 2168 caracteres · ~28 linhas manuscritas densas)

> A lentidão no TCE-GO exige diagnóstico baseado em evidências via EXPLAIN ANALYZE, não ampliação acrítica de hardware. Cláusulas LIKE com curinga à esquerda anulam índices B-Tree e forçam varredura sequencial, exigindo busca textual indexada via GIN (ou trigramas), além da indexação criteriosa das chaves estrangeiras sem onerar escritas. Na aplicação, cumpre eliminar o problema N+1 mediante carregamento em lote e adotar Materialized Views para agregações gerenciais, preservando a modelagem normalizada até a 3FN. No PostgreSQL (MVCC), impõe-se calibrar o autovacuum para remover tuplas mortas, conter bloat e evitar wraparound.
>
> Migrar empenhos e multas para armazenamento em memória compromete a integridade contábil do controle externo. Tais dados exigem SGBD relacional com integridade referencial, garantias ACID (durabilidade por WAL no PostgreSQL ou Redo logs no Oracle) e isolamento adequado — Read Committed por padrão, evitando leitura suja, ou níveis superiores em concorrência crítica. Adota-se persistência poliglota: o núcleo relacional permanece fonte autoritativa, enquanto o Redis acelera parâmetros estáticos, sessões e rate limiting via cache-aside com TTL e invalidação consistente.
>
> Em alta disponibilidade, combinam-se failover automatizado e replicação síncrona (RPO igual a zero, maior latência) para proteção local, e assíncrona (baixa latência, RPO superior a zero por lag) para contingência geográfica, valendo-se de streaming replication no PostgreSQL e Data Guard (além de RAC quando aplicável) no Oracle. Todavia, replicação jamais substitui backup, pois exclusões acidentais, erros lógicos ou ransomware propagam-se ao standby; impõem-se cópias independentes, imutáveis e testadas em restauração.
>
> Por fim, a busca semântica sobre decisões emprega embeddings vetoriais (como extensão pgvector) com distância cosseno ou produto interno. Para evitar busca exata onerosa, utilizam-se índices aproximados ANN — sobretudo HNSW (alto recall e baixa latência em RAM) ou IVF em memória restrita — com pré-filtragem por ACL e sincronização de atualizações e expurgos com a base relacional oficial, unindo desempenho escalável e auditabilidade.

> **Dica de Ouro FCC:** A FCC cobra frequentemente a diferença entre View (lógica, não armazena dados) e Materialized View (física, exige refresh), o fato de LIKE '%abc' não usar B-Tree, e a pegadinha clássica de que 'replicação síncrona dispensa backup' (falso: erro lógico e ransomware são replicados instantaneamente!).

---

<a id="caso-06"></a>

## Caso 06: Segurança de APIs REST/GraphQL e DevSecOps: OWASP Top 10, IAM/OAuth2/JWT, Hardening de Containers e Pentest

**Disciplinas Integradas:** Segurança de APIs, OWASP Top 10, IAM / OAuth 2.0 / OIDC / JWT, Containers / DevSecOps, Pentest  
**Dificuldade:** Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

O TCE-GO disponibilizou novas APIs REST e um endpoint GraphQL para consulta de processos de contas, certidões e integrações com municípios jurisdicionados. Uma avaliação preliminar constatou que qualquer usuário autenticado conseguia visualizar autos de outro órgão apenas alterando o parâmetro numérico na URL, que dados cadastrais sigilosos eram trafegados no payload de tokens JWT sob a crença de que seriam criptografados, e que consultas GraphQL aninhadas sem limite derrubavam o banco com múltiplas chamadas repetidas.

Verificou-se ainda que os contêineres em produção executavam como usuário root a partir de imagens completas com pacotes obsoletos, sem varredura automatizada na esteira CI/CD e sem testes ofensivos formais antes da publicação. À luz do OWASP Top 10 (Web e API), de OAuth 2.0/OIDC/JWT e de práticas DevSecOps, redija texto dissertativo-argumentativo respondendo integralmente a todos os quesitos.

### Quesitos

- **a) (25 pts):** Identifique as vulnerabilidades nas APIs REST e GraphQL segundo o OWASP Top 10 (Web e API) e proponha mitigações em profundidade na borda, no contrato e na aplicação.
- **b) (25 pts):** Esclareça os papéis de OAuth 2.0, OpenID Connect (OIDC) e JWT, corrigindo o equívoco quanto à confidencialidade do token e especificando validações obrigatórias no servidor.
- **c) (25 pts):** Estruture as medidas de hardening de contêineres e a esteira DevSecOps (abordagem shift-left), diferenciando SAST, DAST, SCA/SBOM e varredura de segredos e imagens.
- **d) (25 pts):** Diferencie análise automatizada de vulnerabilidades de teste de intrusão (pentest), indicando modalidades (black, gray e white box) e requisitos formais de governança e autorização no TCE-GO.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **BOLA (API1) e Limites no GraphQL** | Dizer apenas 'usar HTTPS e validação no front-end' para impedir que um município veja dados de outro. | Nomear Broken Access Control (A01) / Broken Object Level Authorization (BOLA/API1), exigindo validação server-side deny-by-default por objeto/órgão, API Gateway com WAF/rate limiting, validação estrita por OpenAPI Schema e, no GraphQL, DataLoader (mitiga N+1), limites de profundidade/complexidade e desativação de introspection em produção. |
| **OAuth 2.0 ≠ Autenticação e JWT não é Criptografado** | Chamar OAuth 2.0 de protocolo de autenticação ou sugerir 'esconder a senha dentro do JWT'. | Distinguir OAuth 2.0 (autorização delegada / access token), OIDC (camada de autenticação / ID token) e JWT (JWS assinado em Base64URL — legível, não confidencial, salvo JWE), impondo tempo curto de expiração, validação de assinatura, iss, aud e exp, e vedação a dados sensíveis no payload. |
| **DevSecOps Shift-Left e Hardening** | Listar siglas (SAST, DAST, SCA) soltas sem dizer onde atuam na esteira nem definir gates de bloqueio. | Conectar multi-stage build (imagem mínima distroless/non-root/rootfs read-only) e gestão de segredos em cofre aos gates bloqueantes de CI/CD: secret scanning, SAST (estático no código), SCA + SBOM (dependências/CVEs), scan de imagem, DAST em homologação e policy-as-code (OPA). |
| **Pentest vs Scan de Vulnerabilidades** | Tratar scanner automatizado como sinônimo de pentest ou recomendar testes ofensivos livres em produção. | Esclarecer que scan apenas lista falhas potenciais, enquanto pentest tenta explorá-las para comprovar impacto real; distinguir black, gray e white box e exigir autorização formal, escopo e Regras de Engajamento (RoE), preferencialmente em homologação espelhada. |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Diagnóstico de BOLA/IDOR (OWASP API1 / A01) e risco de queries abusivas/N+1 em GraphQL; defesa em profundidade (API Gateway, WAF, rate limiting, TLS 1.3, validação server-side deny-by-default, OpenAPI Schema, DataLoader e depth/complexity limit). | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Diferenciação precisa entre OAuth 2.0 (autorização), OIDC (autenticação) e JWT (assinado/Base64URL, não criptografado salvo JWE); retirada de PII do payload; validação server-side de assinatura/algoritmo, iss, aud, exp e expiração curta/revogação. | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Hardening de contêineres (multi-stage, imagem mínima, usuário non-root, read-only rootfs, network policies, segredos fora da imagem) e gates DevSecOps shift-left (secret scanning, SAST, SCA/SBOM, scan de imagens, DAST e bloqueio de CVEs críticas). | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Distinção entre análise automatizada de vulnerabilidades e pentest; definição de black, gray e white box; governança formal (autorização, escopo, RoE, janelas, preservação de dados e reteste após correção). | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 307 palavras · 2145 caracteres · ~26 linhas manuscritas densas)

> As falhas nas APIs do TCE-GO configuram exposições críticas catalogadas no OWASP Top 10. Manipular o identificador na URL para acessar autos alheios caracteriza Broken Access Control (A01) e Broken Object Level Authorization (BOLA/API1), exigindo autorização server-side por objeto e órgão sob o princípio deny by default — sendo inócua a checagem apenas no cliente. Em defesa em profundidade, adotam-se API Gateway, TLS 1.3, WAF, rate limiting, logs auditáveis sem tokens e validação estrita via OpenAPI Schema. No GraphQL, consultas abusivas e N+1 mitigam-se com limites de profundidade e complexidade, paginação, DataLoader e desativação de introspection em produção.
>
> Quanto à identidade, OAuth 2.0 é um framework de autorização delegada (access token), enquanto OpenID Connect (OIDC) provê a camada de autenticação (ID token). O JWT padrão (JWS) é apenas codificado em Base64URL e assinado digitalmente — garantindo integridade e autenticidade, nunca confidencialidade —, de modo que expõe dados sigilosos inseridos no payload. Impõe-se omitir dados sensíveis (ou empregar JWE) e validar no servidor assinatura, algoritmo permitido, emissor (iss), audiência (aud) e expiração curta, com rotação de chaves e controle de revogação.
>
> Na execução e entrega (DevSecOps shift-left), contêineres exigem hardening: multi-stage build com imagem mínima (distroless), usuário não root, sistema de arquivos raiz somente leitura, network policies restritivas e segredos injetados via cofre externo. A esteira CI/CD deve impor gates bloqueantes de secret scanning, SAST (análise estática), SCA acompanhado de SBOM (dependências, CVEs e licenças), varredura de imagens e DAST em homologação, impedindo a implantação de falhas críticas.
>
> Por fim, cumpre distinguir análise automatizada de vulnerabilidades — inventário amplo de falhas potenciais — de teste de intrusão (pentest), exploração ativa que comprova impacto real. As modalidades black, gray (eficaz para testar BOLA entre perfis) e white box exigem autorização formal, escopo delimitado, Regras de Engajamento (RoE) e reteste das correções, consolidando evidências auditáveis sob a RA nº 17/2024.

> **Dica de Ouro FCC:** As duas pegadinhas favoritas da FCC neste bloco são: afirmar que OAuth 2.0 autentica usuários (quem autentica é OIDC) e afirmar que o payload do JWT é criptografado (é apenas codificado em Base64URL e assinado — salvo uso explícito de JWE). Sempre lembre de BOLA (OWASP API1)!

---

<a id="caso-07"></a>

## Caso 07: Transformação Digital no Setor Público: Lei nº 14.129/2021, ENGD, Interoperabilidade, ICP-Brasil e ISO/IEC 38500:2024

**Disciplinas Integradas:** Governo Digital, Lei nº 14.129/2021, ENGD (Decreto nº 12.069/2024), Certificação Digital / ICP-Brasil, ISO/IEC 38500:2024  
**Dificuldade:** Média-Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

Visando modernizar o relacionamento com municípios jurisdicionados, fornecedores e cidadãos, o TCE-GO iniciou a concepção do seu Portal Integrado de Serviços e Transparência. Atualmente, os usuários precisam preencher múltiplos formulários repetindo dados cadastrais já mantidos em bases estaduais e federais, alguns documentos de prestação de contas ainda são protocolados com cópia digitalizada sem validade jurídica aferível, e cogitou-se encerrar integralmente os canais presenciais de atendimento logo após o lançamento digital.

Simultaneamente, a área de transparência propôs publicar em formato aberto o inteiro teor das bases de denúncias e auditorias em andamento, sem anonimização prévia, enquanto o comitê executivo discute como estruturar o direcionamento estratégico da iniciativa envolvendo nuvem e inteligência artificial. Considerando a Lei do Governo Digital (Lei nº 14.129/2021), a Estratégia Nacional de Governo Digital (ENGD — Decreto nº 12.069/2024), a Lei nº 14.063/2020 (ICP-Brasil), a LGPD e a ABNT NBR ISO/IEC 38500:2024, redija texto dissertativo-argumentativo atendendo a todos os quesitos.

### Quesitos

- **a) (25 pts):** Analise o projeto sob as diretrizes da Lei nº 14.129/2021 e da ENGD (Decreto nº 12.069/2024), abordando plataforma única, princípio once-only, interoperabilidade e atendimento inclusivo.
- **b) (25 pts):** Equacione a tensão entre dados abertos/transparência ativa e proteção de dados pessoais e sigilo legal na divulgação das bases de denúncias e auditorias.
- **c) (25 pts):** Especifique a solução de assinatura eletrônica e certificação digital (Lei nº 14.063/2020 e ICP-Brasil) para garantir validade jurídica e não repúdio, diferenciando os papéis de AC, AR e LCR/OCSP.
- **d) (25 pts):** Estruture o papel da alta direção segundo a norma ISO/IEC 38500:2024, detalhando o modelo de governança atualizado (engajamento de partes interessadas e ciclo EDM) e os princípios aplicáveis.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **Lei nº 14.129/2021 e Atendimento Presencial** | Dizer que o Governo Digital obriga a fechar imediatamente os balcões presenciais para economizar recursos. | Refutar o encerramento abrupto do atendimento presencial, demonstrando que a Lei nº 14.129/2021 e a ENGD (Decreto nº 12.069/2024) promovem autosserviço, acessibilidade, identidade única e atendimento inclusivo, mantendo canais assistidos para cidadãos com barreiras digitais. |
| **Dados Abertos vs LGPD / Sigilo** | Afirmar que 'tudo no setor público deve ser aberto' ou, no extremo oposto, 'fechar toda a base por causa da LGPD'. | Equilibrar transparência ativa em formatos abertos e legíveis por máquina com a LGPD (arts. 6º e 12) e hipóteses legais de sigilo, diferenciando anonimização irreversível de pseudonimização (esta ainda sujeita à LGPD) e protegendo denunciantes e investigações em curso. |
| **Assinatura Eletrônica e ICP-Brasil** | Trocar Autoridade Certificadora (AC) por Autoridade de Registro (AR) ou dizer que apenas hash garante não repúdio. | Classificar as assinaturas da Lei nº 14.063/2020 (simples, avançada e qualificada — esta com certificado ICP-Brasil e maior presunção de autoria/não repúdio), detalhando AC (emite/revoga), AR (identifica/valida solicitante) e verificação de revogação via LCR/OCSP. |
| **ISO/IEC 38500:2024** | Tratar a ISO 38500 como manual técnico operacional de programação ou omitir a atualização de 2024. | Vincular a norma à alta direção (distinta da gestão cotidiana), articulando a prática de engajamento de partes interessadas ao ciclo Avaliar, Dirigir e Monitorar (EDM) e aos seis princípios (Responsabilidade, Estratégia, Aquisição, Desempenho, Conformidade e Comportamento Humano) aplicados a IA, nuvem e sustentabilidade. |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Lei nº 14.129/2021 e ENGD 2024–2027 (Decreto nº 12.069/2024 / Rede Gov.br / IPDs): plataforma única e autosserviço, interoperabilidade (once-only), avaliação de satisfação, acessibilidade e manutenção de atendimento presencial inclusivo. | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Conciliação entre transparência ativa/dados abertos legíveis por máquina e proteção de dados pessoais (LGPD arts. 6º e 12) + sigilo legal de auditorias/denúncias; distinção entre anonimização e pseudonimização. | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Lei nº 14.063/2020 (assinaturas simples, avançada e qualificada/ICP-Brasil) para autenticidade, integridade e não repúdio; diferenciação precisa entre AC, AR e consulta de revogação (LCR/OCSP). | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): ISO/IEC 38500:2024 voltada à alta direção (não operação), destacando Engage Stakeholders + ciclo EDM (Avaliar, Dirigir, Monitorar), seis princípios e escopo modernizado (IA, nuvem, cibersegurança e sustentabilidade). | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 325 palavras · 2363 caracteres · ~29 linhas manuscritas densas)

> A transformação digital do TCE-GO deve alinhar-se à Lei do Governo Digital (Lei nº 14.129/2021) e à Estratégia Nacional de Governo Digital (ENGD 2024–2027, Decreto nº 12.069/2024, estruturada com a Rede Gov.br). O Portal deve operar como plataforma única de autosserviço com autenticação unificada e interoperabilidade por APIs padronizadas, efetivando o princípio once-only para impedir que jurisdicionados reapresentem dados já custodiados pelo Estado. Ademais, impõem-se acessibilidade digital, avaliação contínua de satisfação e manutenção de atendimento presencial inclusivo, vedada a exclusão de cidadãos que enfrentem barreiras tecnológicas.
>
> Na abertura de denúncias e auditorias em andamento, impõe-se equilibrar transparência ativa e proteção legal. Embora a Lei nº 14.129/2021 incentive dados abertos estruturados e legíveis por máquina, tal diretriz não autoriza violar o sigilo legal de apurações nem expor dados pessoais desnecessários. Em observância à LGPD (arts. 6º e 12), apenas registros públicos ou submetidos à anonimização irreversível — distinta da pseudonimização, que permanece dado pessoal protegido — devem compor o catálogo aberto, resguardando-se a identidade de denunciantes mediante motivação e trilha auditável.
>
> Para conferir segurança jurídica às prestações de contas, adotam-se as assinaturas eletrônicas da Lei nº 14.063/2020: simples, avançada (como autenticação forte gov.br) e qualificada. Atos formais, pareceres e tomadas de contas exigem assinatura qualificada respaldada em certificado ICP-Brasil, que garante autenticidade, integridade e não repúdio com máxima presunção legal ao assinar o hash do documento com chave privada. Na cadeia ICP-Brasil, a Autoridade de Registro (AR) valida a identidade do requerente e a Autoridade Certificadora (AC) emite, renova e revoga o certificado; antes do aceite no protocolo, cumpre consultar a LCR ou o protocolo OCSP.
>
> Por fim, a direção estratégica compete à alta administração sob a ISO/IEC 38500:2024 — atualizada para abarcar IA, nuvem, cibersegurança e sustentabilidade. O modelo integra o engajamento de partes interessadas ao ciclo Avaliar, Dirigir e Monitorar (EDM), pautado nos seis princípios: responsabilidade, estratégia, aquisição, desempenho, conformidade e comportamento humano. Assim, digitalização e governança convertem-se em valor público efetivo e inclusivo.

> **Dica de Ouro FCC:** Duas trocas frequentes da FCC: (1) afirmar que a Lei nº 14.129/2021 extingue o atendimento presencial (falso: exige acessibilidade e inclusão!); e (2) inverter AC (emite/revoga certificados) com AR (identifica e cadastra o solicitante).

---

<a id="caso-08"></a>

## Caso 08: Modernização de Infraestrutura Híbrida (On-Premises + Cloud): AD/LDAP, Redes (HTTP/2, HTTP/3, VPN, Firewall, LB), PowerShell e IaC

**Disciplinas Integradas:** Infraestrutura Híbrida, Active Directory / LDAP / Kerberos, Redes (HTTP/2, HTTP/3, TLS, VPN, WAF), PowerShell, IaC / Terraform  
**Dificuldade:** Média-Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

O TCE-GO decidiu estender seu datacenter local para uma infraestrutura híbrida em nuvem pública, mantendo sistemas legados e o Active Directory Domain Services (AD DS) on-premises enquanto hospeda novos portais de transparência e serviços de análise de dados na nuvem. Na fase piloto, a equipe interligou os ambientes por link HTTP simples e regras de firewall permissivas, enfrentou falhas intermitentes de autenticação Kerberos após dessincronização de relógios, e notou lentidão de carregamento em dispositivos móveis com perda de pacotes.

Adicionalmente, o provisionamento das sub-redes e o gerenciamento em lote de usuários e políticas de segurança ainda são realizados manualmente em interface gráfica, provocando divergências entre ambientes (configuration drift) e erros operacionais recorrentes. Considerando arquitetura híbrida, redes TCP/IP, protocolos HTTP/2 e HTTP/3, automação com Windows PowerShell e Infraestrutura como Código (IaC), redija texto dissertativo-argumentativo respondendo integralmente a todos os quesitos.

### Quesitos

- **a) (25 pts):** Estruture a integração segura de identidades entre o AD DS local e a nuvem, diferenciando AD DS, LDAP/LDAPS e Kerberos, e justifique a causa da falha de autenticação observada.
- **b) (25 pts):** Defina a arquitetura de conectividade e perímetro híbrido (VPN/link dedicado, sub-redes, NGFW, WAF, Reverse Proxy, Load Balancer L4/L7 e TLS 1.3/mTLS), diferenciando IDS de IPS.
- **c) (25 pts):** Compare HTTP/1.1, HTTP/2 e HTTP/3 quanto ao protocolo de transporte, multiplexação e head-of-line (HoL) blocking, justificando qual protocolo mitiga a lentidão em redes móveis instáveis.
- **d) (25 pts):** Substitua a operação manual por automação via Windows PowerShell (pipeline de objetos) e Infraestrutura como Código (IaC declarativa e idempotente), indicando como eliminar o configuration drift e garantir auditabilidade.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **AD DS, LDAP e Kerberos (NTP)** | Dizer que 'LDAP faz a autenticação por tickets' ou ignorar o papel do relógio sincronizado. | Separar AD DS (serviço de diretório/GPOs/OUs), LDAP/LDAPS (consulta ao diretório — porta 389 / 636 com TLS) e Kerberos (autenticação por tickets KDC/TGT/TGS, porta 88, sensível à divergência > 5 min entre relógios, exigindo NTP), integrando à nuvem via federação SAML/OIDC com SSO e MFA. |
| **HTTP/2 vs HTTP/3 e HoL Blocking** | Afirmar que HTTP/2 elimina totalmente o head-of-line blocking ou que HTTP/3 roda sobre TCP. | Explicar que HTTP/2 (binário, multiplexação, HPACK sobre TCP) elimina HoL blocking apenas na camada HTTP, mantendo-o no TCP quando há perda de pacotes; já HTTP/3 usa QUIC sobre UDP (porta 443) com TLS 1.3 nativo, streams independentes (elimina HoL no transporte), 0-RTT e migração de conexão. |
| **Perímetro Híbrido e IDS vs IPS** | Tratar VPN como substituto de autorização da aplicação ou dizer que IDS bloqueia ataques sozinho. | Segregar borda (Reverse Proxy/WAF/Load Balancer L7), interconexão sede-nuvem (VPN IPsec redundante ou link dedicado privado) e banco (sub-rede privada sem IP público), diferenciando NGFW (DPI), IDS (passivo, alerta) e IPS (inline, bloqueia ativamente). |
| **PowerShell (Objetos) e IaC Declarativa** | Descrever PowerShell como 'script de texto igual ao CMD' ou propor scripts shell imperativos sem controle de versão. | Destacar que PowerShell trafega objetos .NET tipados no pipeline (cmdlets Verbo-Substantivo, execução assinada e logs de auditoria), e combinar com IaC declarativa (ex.: Terraform/OpenTofu) versionada em Git, idempotente, com revisão via Pull Request, detecção de drift e tagging FinOps. |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Distinção precisa entre AD DS, LDAP (389)/LDAPS (636) e Kerberos (88, tickets TGT/TGS); diagnóstico da falha por dessincronização de relógio (>5 min padrão) e correção via NTP; federação de identidades (SAML/OIDC) com SSO e MFA. | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Interconexão segura (VPN IPsec redundante/link dedicado), segmentação em sub-redes (pública/app/dados privados), Reverse Proxy, Load Balancer (L4/L7 + health checks), WAF, NGFW (DPI), TLS 1.3/mTLS e diferenciação IDS (passivo/alerta) x IPS (inline/bloqueio). | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Comparação correta entre HTTP/1.1, HTTP/2 (TCP, multiplexação, HPACK, mantém HoL no transporte) e HTTP/3 (QUIC sobre UDP/443, TLS 1.3 nativo, streams independentes sem HoL no transporte, 0-RTT/migração de rede). | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): PowerShell baseado em pipeline de objetos .NET (cmdlets Verbo-Substantivo, assinatura/logs/RBAC) e IaC declarativa (Terraform/OpenTofu) vs imperativa, destacando idempotência, versionamento em Git, eliminação de configuration drift e tagging FinOps. | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 333 palavras · 2254 caracteres · ~29 linhas manuscritas densas)

> A modernização da infraestrutura híbrida do TCE-GO exige, inicialmente, distinguir com precisão AD DS (serviço de diretório, OUs e GPOs), LDAP (protocolo de consulta na porta 389, que deve ser substituído por LDAPS na porta 636 com TLS) e Kerberos (autenticação por tickets simétricos KDC/TGT/TGS na porta 88, sem trafegar senhas). As falhas intermitentes decorrem de desvio de relógio superior a cinco minutos por padrão, exigindo sincronização NTP redundante e hierarquizada. Para estender o acesso à nuvem sem duplicar credenciais, recomenda-se federação de identidades (SAML ou OIDC) aliada a Single Sign-On (SSO) e MFA.
>
> Na camada de conectividade e proteção, substituem-se enlaces em texto claro e regras permissivas por VPN IPsec redundante ou link dedicado privado entre sede e nuvem, com segmentação estrita em sub-redes públicas, de aplicação e de dados (bancos sem IP público). Na borda, atuam Reverse Proxy (TLS 1.3), Load Balancer L4/L7 com health checks e WAF contra ataques web (OWASP); internamente, NGFW com inspeção profunda (DPI), mTLS entre serviços críticos, IDS (sensor passivo que detecta e alerta) e IPS (atuação inline que bloqueia automaticamente mediante sintonia fina).
>
> Quanto à lentidão móvel sob perda de pacotes, o HTTP/1.1 trafega em texto e sofre bloqueio head-of-line (HoL) na aplicação. O HTTP/2 emprega quadro binário, compressão HPACK e multiplexação, eliminando o HoL apenas na camada HTTP; como permanece sobre TCP, a perda de um pacote paralisa os demais fluxos. Assim, recomenda-se habilitar HTTP/3 na borda: operando sobre QUIC (UDP, porta 443) com TLS 1.3 embutido, adota streams independentes (suprimindo o HoL no transporte), 0-RTT e migração de conexão entre redes móveis e Wi-Fi.
>
> Por fim, para extinguir o configuration drift das operações manuais, impõe-se automação auditável. Scripts Windows PowerShell superam prompts legados por operarem com pipeline de objetos .NET tipados (cmdlets Verbo-Substantivo), combinados a assinatura digital e logs centralizados. Já redes e nuvem demandam Infraestrutura como Código (IaC) declarativa (Terraform ou OpenTofu) — distinta da imperativa —, idempotente, versionada em Git e revisada via Pull Request, assegurando padronização, rastreabilidade e tagging FinOps.

> **Dica de Ouro FCC:** Três armadilhas clássicas da FCC neste tema: dizer que HTTP/2 elimina completamente o HoL blocking (falso: mantém no TCP; quem elimina no transporte é HTTP/3 via QUIC/UDP); trocar LDAP (consulta) por Kerberos (autenticação por ticket); e ignorar o papel do NTP na falha do Kerberos.

---

<a id="caso-09"></a>

## Caso 09: Gestão de Projetos e Entrega Ágil de Sistema de Auditoria: PMBOK 8ª Edição, Scrum/Kanban, Requisitos, BPMN/UML e Testes

**Disciplinas Integradas:** PMBOK 8ª Edição, Scrum / Kanban, Engenharia de Requisitos, BPMN 2.0 / UML 2.5, Testes de Software  
**Dificuldade:** Média-Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

O TCE-GO iniciou o desenvolvimento de um novo sistema de acompanhamento de auditorias de obras públicas com prazo legal de entrega e orçamento anual fixo. Sob o argumento de 'seguir o Manifesto Ágil', a equipe dispensou qualquer documentação arquitetural, deixou de registrar critérios de aceite e passou a realizar apenas testes manuais de ponta a ponta ao final de cada ciclo mensal, o que provocou retrabalho, atrasos nas integrações e divergências na interpretação dos fluxos de fiscalização entre auditores e desenvolvedores.

Além disso, na reunião final do ciclo, o time dedicou o encontro apenas a reclamar de problemas internos sem apresentar o incremento às áreas interessadas, e o mapeamento visual do processo misturou decisões exclusivas com execuções simultâneas, além de inverter relacionamentos obrigatórios e opcionais nos diagramas de casos de uso. À luz do PMBOK 8ª Edição, de Scrum/Kanban, da engenharia de requisitos, de BPMN 2.0, UML 2.5 e estratégia de testes, redija texto dissertativo-argumentativo respondendo a todos os quesitos.

### Quesitos

- **a) (25 pts):** Refute o falso dilema entre agilidade e governança pública integrando o PMBOK 8ª Edição (princípios, domínios de desempenho, processos e tailoring) a um modelo híbrido com Scrum e Kanban.
- **b) (25 pts):** Corrija a condução dos eventos e artefatos do Scrum (distinguindo Sprint Review de Retrospective e DoD de Critério de Aceite) e estabeleça a especificação verificável de requisitos (RF/RNF, INVEST e Gherkin).
- **c) (25 pts):** Sane as falhas de modelagem apontadas diferenciando os gateways BPMN 2.0 (XOR, AND e OR) e os relacionamentos UML 2.5 de casos de uso (<<include>> e <<extend>>, com direção correta das setas).
- **d) (25 pts):** Substitua os testes manuais exclusivamente E2E por estratégia estruturada na Pirâmide de Testes, combinando técnicas de caixa-preta e caixa-branca, regressão automatizada e qualidade desde a concepção.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **PMBOK 8ª Edição (Modelo Híbrido e Tailoring)** | Dizer que 'o PMBOK é só burocracia em cascata' ou citar a estrutura antiga sem mencionar os 6 princípios, 7 domínios e 40 processos da 8ª edição. | Demonstrar que o PMBOK 8ª edição articula 6 princípios (como foco no valor, qualidade incorporada e sustentabilidade) e 7 domínios de desempenho (com 40 processos em 5 áreas de foco), viabilizando tailoring híbrido: marco preditivo para orçamento/prazo legal e execução incremental via Scrum/Kanban. |
| **Scrum: Review vs Retrospective e DoD vs CA** | Tratar Sprint Review como reunião para discutir problemas da equipe ou confundir DoD com critérios específicos de cada história. | Corrigir a cerimônia: Sprint Review inspeciona o incremento com stakeholders e adapta o Product Backlog; Sprint Retrospective trata melhoria do processo. Diferenciar DoD (compromisso global de qualidade) de Critérios de Aceite (específicos de cada User Story INVEST, redigidos em Dado/Quando/Então). |
| **BPMN 2.0 e UML 2.5 (Setas!)** | Dizer que gateway paralelo avalia condições ou errar a direção da seta de <<extend>>. | Distinguir Gateway Exclusivo (XOR/X — único caminho condicional), Paralelo (AND/+ — ativa/sincroniza todos sem condição) e Inclusivo (OR/O — um ou mais verdadeiros); e fixar UML: <<include>> obrigatório (seta Base ---> Incluído) versus <<extend>> opcional/condicional (seta Extensor ---> Base). |
| **Pirâmide de Testes vs Casquinha de Sorvete** | Propor 'testar mais com usuários manuais no fim do mês' ou omitir testes de integração e técnicas formais. | Reverter o antipadrão de foco exclusivo em E2E manual: base ampla de testes unitários automatizados (TDD/regras de cálculo), camada intermediária de integração (APIs/BD), topo enxuto de E2E/aceitação (Gherkin) e regressão no CI, aliando caixa-preta (equivalência/valor limite) e caixa-branca (ramos/cobertura). |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Refutação do mito 'ágil = sem documentação'; PMBOK 8ª edição (6 princípios, 7 domínios de desempenho, 40 processos/5 áreas de foco, tailoring híbrido e foco em valor/sustentabilidade); articulação com Scrum (sprints/backlog) e Kanban (fluxo contínuo, WIP, lead/cycle time). | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Diferenciação precisa entre Sprint Review (incremento/stakeholders) e Retrospective (processo); DoD (qualidade global) vs Critério de Aceite (por item); distinção entre RF e RNF; User Stories (INVEST) e BDD/Gherkin (Dado/Quando/Então). | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Gateways BPMN 2.0 (XOR exclusivo, AND paralelo sem condições, OR inclusivo; referência a pools/lanes) e UML 2.5 (<<include>> obrigatório Base→Incluído; <<extend>> opcional/condicional Extensor→Base). | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Pirâmide de Testes (unitários, integração, E2E/aceitação) contraposta ao antipadrão manual E2E; regressão automatizada no CI; técnicas caixa-preta (equivalência, valor limite, tabela de decisão) e caixa-branca (cobertura de instruções/ramos). | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 299 palavras · 2079 caracteres · ~25 linhas manuscritas densas)

> A dispensa de documentação distorce o Manifesto Ágil, que privilegia software em funcionamento sem abolir registros essenciais e auditáveis no setor público. Para conciliar prazo legal e orçamento anual fixo com entregas frequentes de valor, adota-se modelo híbrido ancorado no PMBOK 8ª Edição: seis princípios (visão holística, valor, qualidade incorporada, liderança responsável, sustentabilidade e cultura empoderada), sete domínios de desempenho e quarenta processos em cinco áreas de foco. O tailoring mantém controle preditivo no orçamento e executa entregas via Scrum (sprints fixas) e Kanban (fluxo contínuo, limite de WIP e monitoramento de lead e cycle time).
>
> No Scrum, houve inversão de eventos: a Sprint Review inspeciona o incremento com stakeholders e adapta o Product Backlog, ao passo que a Sprint Retrospective melhora pessoas, processos e ferramentas. Ademais, separa-se a Definição de Pronto (DoD, compromisso global de qualidade) dos critérios de aceite (específicos da demanda). Os requisitos distinguem funcionais e não funcionais (latência, segurança e LGPD), expressos em User Stories INVEST com cenários verificáveis em Gherkin (Dado/Quando/Então).
>
> Nos fluxos de fiscalização, a notação BPMN 2.0 (pools e lanes) exige uso rigoroso dos gateways: Exclusivo (XOR, único caminho condicional), Paralelo (AND, ativa e sincroniza todos os ramos sem avaliar condição) e Inclusivo (OR, aciona um ou mais caminhos verdadeiros). Na UML 2.5, o relacionamento obrigatório <<include>> aponta do caso base ao incluído, enquanto <<extend>> (opcional) aponta do extensor para o base.
>
> Por fim, concentrar verificações em testes manuais E2E encarece correções e atrasa integrações. Em consonância com a qualidade incorporada, impõe-se a Pirâmide de Testes: base ampla unitária automatizada (regras de cálculo), camada média de integração (APIs e banco) e topo enxuto E2E e de aceitação, com regressão contínua no CI. A combinação de caixa-preta (equivalência e valor limite) e caixa-branca (cobertura de ramos) assegura previsibilidade e evidências auditáveis ao TCE-GO.

> **Dica de Ouro FCC:** Campeãs absolutas de pegadinha na FCC em Engenharia de Software: direção das setas UML (Include: Base→Incluído; Extend: Extensor→Base), confundir Sprint Review (produto) com Retrospective (processo), dizer que gateway paralelo (+) avalia condição e inverter DoD com Critério de Aceite.

---

<a id="caso-10"></a>

## Caso 10: Engenharia de Software Assistida por IA no Setor Público: Intent-Based Programming, Context Engineering, Dívida Técnica e Compliance

**Disciplinas Integradas:** Engenharia de Software Assistida por IA, Intent-Based / Context Engineering, Qualidade e Dívida Técnica, Segurança / Supply Chain, Compliance / LC nº 205/2025  
**Dificuldade:** Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

Com o intuito de elevar a produtividade, desenvolvedores do TCE-GO passaram a utilizar, de modo informal e sem política institucional (Shadow AI), assistentes generativos e agentes de codificação em contas pessoais gratuitas na nuvem. Na prática, trechos de código-fonte contendo regras internas de malhas fiscais, esquemas de banco e credenciais de teste foram colados em prompts externos; além disso, bibliotecas inexistentes sugeridas pela IA chegaram a ser instaladas manualmente e testes unitários gerados pelo próprio modelo foram aprovados sem revisão humana por pares.

Em auditoria interna de qualidade, constatou-se aumento da complexidade ciclomática, duplicação de lógica e vulnerabilidades de injeção SQL nos módulos recentes. Considerando os conceitos de Intent-Based Programming, Context Engineering, gestão de dívida técnica, segurança de código gerado por LLM, LGPD, RA nº 17/2024 e LC Estadual nº 205/2025, redija texto dissertativo-argumentativo respondendo integralmente aos quesitos abaixo.

### Quesitos

- **a) (25 pts):** Estruture o uso disciplinado de Programação Baseada em Intenção (Intent-Based Programming) e diferencie Engenharia de Prompt de Engenharia de Contexto (incluindo Codebase RAG por AST), explicando por que despejar arquivos irrelevantes degrada a saída.
- **b) (25 pts):** Proponha controles de qualidade, revisão de código e gestão de dívida técnica para interromper a degradação observada, abordando o risco de viés circular nos testes gerados pela própria IA e o conceito correto de refatoração.
- **c) (25 pts):** Analise os riscos de segurança específicos de código e agentes de codificação (vazamento de segredos, injeção SQL, slopsquatting/supply chain e licenças) e especifique barreiras técnicas na IDE/CLI e na esteira CI.
- **d) (25 pts):** Recomende a política institucional de uso aceitável em substituição à proibição informal (Shadow AI), articulando conformidade com a RA nº 17/2024, a LGPD e a LC Estadual nº 205/2025.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **Intent-Based Programming e Context Engineering** | Dizer que 'programar por intenção dispensa o engenheiro' ou tratar Context Engineering como sinônimo de escrever prompts bonitos. | Esclarecer que na Intent-Based Programming o engenheiro especifica contratos (OpenAPI/schemas), restrições e critérios de aceite sob supervisão humana; diferenciar Prompt Engineering (redação da instrução) de Context Engineering (seleção/poda de regras do repo, schemas e AST Codebase RAG), evitando ruído e lost-in-the-middle. |
| **Testes Circulares e Refatoração** | Aceitar testes gerados automaticamente pela mesma IA depois do código e chamar mudança de regra de negócio de 'refatoração'. | Demonstrar o viés circular (teste gerado após o bug tende a validar o próprio bug), preconizando TDD assistido ou especificações prévias, code review humano obrigatório (PR/MR), SonarQube (complexidade/duplicação), percentual fixo de backlog para dívida técnica e refatoração sem alteração de comportamento externo. |
| **Slopsquatting e Supply Chain** | Focar apenas em 'não vazar senha' e ignorar pacotes alucinados, licenças copyleft e vulnerabilidades SAST. | Identificar alucinação de pacotes explorada por atacantes (slopsquatting/typosquatting), código inseguro (SQLi) e incompatibilidade de licenças; exigir registry interno espelhado/allowlist, SCA + SBOM, SAST, secret scanning, sandbox de agentes e aprovação humana em comandos de CLI. |
| **Shadow AI vs Política de Uso Aceitável** | Sugerir apenas 'proibir toda ferramenta de IA no TCE-GO'. | Explicar que a proibição absoluta estimula Shadow AI clandestino; propor política formal alinhada à RA nº 17/2024, LGPD (minimização/zero data retention em ambiente corporativo) e LC Estadual nº 205/2025 (ética, transparência, preferência por soluções auditáveis/abertas e responsabilização humana integral). |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Definição de Intent-Based Programming (contratos/critérios + supervisão humana); distinção entre Prompt Engineering e Context Engineering (arquivos mínimos de alto sinal, regras de repo, AST Codebase RAG, mitigação de lost-in-the-middle/context rot). | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Mitigação do viés circular em testes gerados por IA (TDD/critérios independentes); code review humano obrigatório; controle de dívida técnica (SonarQube: complexidade/duplicação, backlog dedicado) e definição estrita de refatoração (preservar comportamento observável). | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Riscos específicos (vazamento de PII/segredos, SQLi, slopsquatting/supply chain, licenças incompatíveis, injeção via README/issues) e controles (secret scanning, SAST, SCA/SBOM, registry privado/allowlist, sandbox e human-in-the-loop em comandos). | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Alternativa regulatória à proibição cega (evitar Shadow AI): política de uso aceitável, ambiente corporativo isolado com zero data retention, treinamento, RA nº 17/2024, LGPD (arts. 6º e 46) e LC Estadual nº 205/2025 (ética, auditabilidade e responsabilidade humana). | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 315 palavras · 2295 caracteres · ~30 linhas manuscritas densas)

> O uso disciplinado de IA no desenvolvimento do TCE-GO requer Programação Baseada em Intenção (Intent-Based Programming), na qual o engenheiro especifica formalmente contratos (OpenAPI), restrições arquiteturais e critérios de aceite, mantendo responsabilidade integral pela validação da saída. Cumpre distinguir Engenharia de Prompt (redação eficaz da instrução, exemplos few-shot e formato estruturado) de Engenharia de Contexto, gestão sistêmica dos insumos da janela: arquivos pertinentes, regras de repositório, schemas, logs e memória podada. Recomenda-se Codebase RAG com fragmentação por AST, pois saturar a janela com ruído provoca lost-in-the-middle e alucinação de assinaturas.
>
> Contra a elevação da complexidade ciclomática e da duplicação, a revisão humana por pares via Pull Request mostra-se inegociável, avaliando arquitetura, lógica fiscal e segurança. Aprovar acriticamente testes criados pela própria IA após o código gera viés circular ao validar eventuais defeitos embutidos; logo, privilegia-se TDD assistido a partir de especificações independentes. A dívida técnica acumulada deve ser monitorada (por exemplo, no SonarQube), priorizada em fatia fixa do backlog e reduzida por refatoração — melhoria da estrutura interna amparada em testes automatizados, sem alterar comportamento externo observável.
>
> Adicionalmente, agentes de codificação ampliam vetores de risco: vazamento de segredos e regras internas, injeção SQL por concatenação, pacotes alucinados exploráveis na cadeia de suprimentos (slopsquatting), licenças incompatíveis e injeção indireta via issues ou README. Impõem-se barreiras na IDE e na esteira CI: secret scanning pré-commit, gates bloqueantes de SAST, SCA acompanhado de SBOM (CVEs e licenças), repositório interno espelhado com allowlist, execução em sandbox e confirmação humana antes de comandos de terminal.
>
> Por fim, proibir a IA sem alternativa fomenta Shadow AI clandestino. À luz da RA nº 17/2024, da LGPD (princípios da necessidade e segurança, arts. 6º e 46) e da LC Estadual nº 205/2025, cumpre instituir Política de Uso Aceitável com ambiente corporativo homologado, retenção zero, vedação de treinamento externo, priorização de soluções abertas auditáveis e capacitação contínua, preservando soberania de código e responsabilidade humana.

> **Dica de Ouro FCC:** Atenção a três conceitos novíssimos que diferenciam notas 95+: (1) diferenciar Context Engineering (gestão de sinal/ruído e AST Codebase RAG) de Prompt Engineering; (2) alertar para viés circular em testes gerados pela própria IA; e (3) nomear o risco de supply chain 'slopsquatting' (pacotes alucinados registrados por atacantes).

---

<a id="caso-11"></a>

## Caso 11: Auditoria de Dados e Ciência de Dados no Controle Externo: ML, Overfitting, Métricas, Viés e Explicabilidade

**Disciplinas Integradas:** Ciência de Dados / Machine Learning, Avaliação de Modelos / Métricas, Ética e Viés Algorítmico, Explicabilidade (XAI), LGPD / LC nº 205/2025  
**Dificuldade:** Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

A unidade de auditoria baseada em dados do TCE-GO desenvolveu um modelo de aprendizado de máquina para triar indícios de fraude e direcionamento em licitações municipais. Embora apenas 1,5% dos certames históricos tenham apresentado irregularidade comprovada, a equipe celebrou o alcance de 98,5% de acurácia em um modelo que classificava quase todos os processos como regulares; além disso, realizou padronização numérica (scaling) e imputação de valores ausentes antes da separação entre treino e teste, utilizando validação cruzada aleatória sobre registros de exercícios financeiros sucessivos (2020 a 2025).

Em etapa paralela, sugeriu-se usar diretamente a pontuação opaca (caixa-preta) do algoritmo para emitir imputação automática de multa aos gestores de municípios de menor porte — nos quais o modelo apresentou taxa de falsos positivos significativamente superior — sem apresentar razões técnicas nem oportunidade de revisão humana. Considerando ciência de dados, ética em IA, LGPD e LC Estadual nº 205/2025, redija texto dissertativo-argumentativo atendendo integralmente aos quesitos.

### Quesitos

- **a) (25 pts):** Justifique a escolha entre aprendizado supervisionado e não supervisionado (incluindo detecção de anomalias) para o controle externo e critique tecnicamente os erros de preparo e validação de dados identificados (data leakage e validação temporal).
- **b) (25 pts):** Desconstrua a falácia dos 98,5% de acurácia em classes desbalanceadas e defina as métricas corretas (Precision, Recall, F1-Score, ROC-AUC e PR-AUC), indicando qual deve ser priorizada na triagem de fraudes.
- **c) (25 pts):** Diagnostique o risco de overfitting/underfitting e de viés algorítmico contra municípios menores, indicando estratégias de regularização e auditoria de equidade entre subgrupos.
- **d) (25 pts):** Fundamente os requisitos de explicabilidade (SHAP e LIME) e reprove a imputação automática de multa à luz do devido processo, do art. 20 da LGPD e da LC Estadual nº 205/2025.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **Data Leakage e Validação Temporal** | Dizer apenas 'separar 80/20 e usar k-fold' ignorando o scaling antes do split e a ordem cronológica. | Apontar dois vazamentos de dados (data leakage): pré-processamento (scaling/imputação) antes do split contamina treino com estatísticas do teste, e k-fold aleatório vaza futuro para o passado em dados de 2020–2025. Corrigir com pipeline encapsulado pós-split e validação temporal (expanding/sliding window). |
| **Acurácia Enganosa vs Recall / PR-AUC** | Citar as fórmulas de Precision e Recall sem ligá-las ao custo assimétrico do erro em auditoria pública. | Demonstrar que 1,5% de fraude permite 98,5% de acurácia chutando sempre 'regular' (zero utilidade). Definir Precision (evita falso alarme), Recall (evita fraude não detectada — prioridade em triagem), F1 (média harmônica) e preferir PR-AUC à ROC-AUC em desbalanceamento severo. |
| **Viés Algorítmico e Modelos Clássicos** | Achar que 'dados numéricos não têm preconceito' ou propor LLM puro para tabular. | Explicar que sub-representação ou assimetria de qualidade cadastral em municípios pequenos gera viés sistêmico (falso positivo desproporcional). Propor regularização (L1/L2, bagging como Random Forest / boosting regularizado como XGBoost), tratamento de desbalanceamento e auditoria periódica de métricas por porte/subgrupo. |
| **SHAP vs LIME e Decisão Automatizada** | Aceitar o score do modelo como prova suficiente para aplicar multa se 'o algoritmo for muito preciso'. | Distinguir LIME (aproximação linear local) de SHAP (valores de Shapley, consistência local e global), enfatizando que no controle externo a IA apenas prioriza indícios: sanção automática viola o contraditório, a ampla defesa, o art. 20 da LGPD (revisão de decisão automatizada) e a LC Estadual nº 205/2025 (explicabilidade e revisão humana). |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Distinção entre ML supervisionado (classificação/regressão com rótulos históricos — ex.: Random Forest/XGBoost) e não supervisionado (sem rótulos — ex.: clustering/Isolation Forest para anomalias inéditas); identificação de data leakage (scaling/imputação antes do split) e substituição do k-fold aleatório por validação temporal. | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Crítica matemática aos 98,5% de acurácia com 1,5% de classe positiva; definição precisa de Precision, Recall, F1-Score, ROC-AUC e PR-AUC (superior em desbalanceamento severo); priorização justificada de Recall na triagem para reduzir falsos negativos. | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Overfitting (alta variância) vs underfitting (alto viés) e mitigações (regularização L1/L2, early stopping, bagging/boosting controlado); diagnóstico do viés algorítmico contra municípios menores e auditoria contínua de métricas desagregadas por subgrupo/data drift. | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Explicabilidade com LIME (aproximação linear local) e SHAP (valores de Shapley, local e global); vedação à sanção automática, garantindo contraditório, revisão humana fundamentada, LGPD (arts. 6º e 20) e LC Estadual nº 205/2025. | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 304 palavras · 2257 caracteres · ~29 linhas manuscritas densas)

> Na triagem de licitações do TCE-GO, o aprendizado supervisionado (classificação com algoritmos tabulares como Random Forest ou XGBoost, frequentemente mais precisos e auditáveis que LLMs) detecta padrões históricos rotulados, enquanto o não supervisionado (clustering ou detecção de anomalias como Isolation Forest) revela tipologias inéditas sem rótulo prévio. Contudo, o fluxo descrito incorre em duplo data leakage: executar scaling e imputação antes da divisão treino-teste contamina o treino com estatísticas do teste, e aplicar k-fold aleatório aos registros de 2020 a 2025 vaza dados do futuro para o passado. Impõe-se encapsular o pré-processamento em pipeline pós-split e adotar validação temporal (expanding ou sliding window).
>
> Com apenas 1,5% de fraudes, celebrar 98,5% de acurácia evidencia o paradoxo do desbalanceamento severo, pois rotular todos os certames como regulares atinge igual índice com utilidade nula. Cumpre adotar Precision (alertas confirmados, evitando falsos alarmes), Recall ou sensibilidade (fraudes efetivamente capturadas), F1-Score (média harmônica) e curvas ROC-AUC e PR-AUC — sendo a PR-AUC mais informativa sob raridade extrema. Na triagem fiscalizatória, prioriza-se alto Recall para minimizar falsos negativos danosos ao erário.
>
> Ademais, convém equilibrar viés e variância: sobreajuste (overfitting, alta variância) mitiga-se com regularização L1/L2, early stopping e bagging (Random Forest), enquanto subajuste (underfitting, alto viés) demanda atributos mais informativos e menor restrição. Os falsos positivos desproporcionais em municípios menores evidenciam viés algorítmico decorrente de sub-representação ou assimetria cadastral, requerendo curadoria de variáveis, auditoria de métricas desagregadas por subgrupo e monitoramento de data drift.
>
> Por fim, imputar multa automática baseada em modelo caixa-preta viola garantias constitucionais e legais. Deve-se aplicar explicabilidade (XAI) via LIME (aproximação linear local) e, preferencialmente, SHAP (valores de Shapley, atribuição consistente local e global). Sob o devido processo legal, os arts. 6º e 20 da LGPD e a LC Estadual nº 205/2025, o algoritmo apenas prioriza indícios; toda sanção exige fundamentação humana, prova documental e contraditório.

> **Dica de Ouro FCC:** Pegadinhas clássicas da FCC em Ciência de Dados: (1) usar acurácia em fraude/anomalia rara; (2) aplicar scaler/SMOTE antes do split (data leakage!); (3) usar k-fold aleatório em série temporal; e (4) confundir L1 (Lasso — zera pesos e seleciona features) com L2 (Ridge — apenas encolhe pesos).

---

<a id="caso-12"></a>

## Caso 12: Governança Corporativa de TI e Alinhamento Estratégico no TCE-GO: CETI (RN nº 13/2016), RAs nº 14/2024 e nº 14/2025, PDTI e COBIT 2019

**Disciplinas Integradas:** Governança Corporativa de TI, COBIT 2019, ISO/IEC 38500:2024, Normativos TCE-GO, PDTI 2025–2026  
**Dificuldade:** Alta | **Tempo Sugerido:** 65 min | **Limite:** 30 linhas | **Total:** 100 pontos

### Enunciado

Uma avaliação diagnóstica de governança no TCE-GO revelou fragmentação nas decisões tecnológicas: unidades finalísticas contratam diretamente ferramentas isoladas de nuvem e inteligência artificial fora do portfólio institucional, sem submissão prévia à instância colegiada competente nem vinculação ao Plano Diretor de Tecnologia da Informação (PDTI 2025–2026). Como consequência, projetos estratégicos de auditoria sofrem escassez orçamentária, há sobreposição de licenças e a Diretoria de TI tem sido acionada apenas para manter servidores e corrigir falhas operacionais, acumulando decisões políticas e técnicas sem clara segregação de papéis.

Em busca de reestruturação, solicitou-se um plano integrado que articule os normativos internos vigentes — Resolução Normativa nº 13/2016 (CETI), Resolução Administrativa nº 14/2024 (Governança Organizacional), Resolução Administrativa nº 17/2024 (PSI/SGSI) e Resolução Administrativa nº 14/2025 (estrutura e competências da Diretoria de TI) — à LC Estadual nº 205/2025, ao COBIT 2019 e à ISO/IEC 38500:2024. Elabore texto dissertativo-argumentativo respondendo fundamentadamente a todos os quesitos.

### Quesitos

- **a) (25 pts):** Diferencie Governança de TI e Gestão de TI à luz do COBIT 2019 (domínios EDM versus APO, BAI, DSS e MEA) e da ISO/IEC 38500:2024, demonstrando como corrigir a sobreposição de papéis constatada.
- **b) (25 pts):** Articule corretamente o papel institucional da RN nº 13/2016 (CETI), da RA nº 14/2024 (Governança Organizacional), da RA nº 14/2025 (Diretoria de TI) e do PDTI 2025–2026 no fluxo decisório e orçamentário de TI.
- **c) (25 pts):** Aplique os Fatores de Design e os três pilares de criação de valor do COBIT 2019 para reordenar o portfólio fragmentado de projetos e conter contratações isoladas fora da estratégia.
- **d) (25 pts):** Integre os requisitos transversais de segurança e inovação responsável — RA nº 17/2024 e LC Estadual nº 205/2025 — aos mecanismos de conformidade, gestão de riscos e prestação de contas do Tribunal.

*Total dos quesitos: 100 pontos.*

### Blindagem Anti-Marcar-X

| Conceito / Palavra-chave | Erro Comum (Candidato 60/100) | Como Dissertar (Padrão 90–95+) |
| :--- | :--- | :--- |
| **Governança (EDM) ≠ Gestão (APO/BAI/DSS/MEA)** | Usar 'governança' e 'gestão' como sinônimos ou atribuir ao CETI tarefas operacionais de configurar servidores. | Separar com precisão os 40 objetivos do COBIT 2019: 5 objetivos de Governança (EDM — Avaliar, Dirigir e Monitorar, papel colegiado/alta direção) contra 35 de Gestão (APO 14, BAI 11, DSS 6 e MEA 4 — planejar, construir, entregar e monitorar a execução), evitando confundir EDM com MEA. |
| **Quarteto Normativo do TCE-GO** | Trocar os números das resoluções internas ou inventar artigos específicos inexistentes. | Fixar com segurança o escopo exato: RN nº 13/2016 = CETI (colegiado estratégico/consultivo); RA nº 14/2024 = Política de Governança Organizacional; RA nº 17/2024 = PSI/SGSI (revogou RA nº 11/2022); RA nº 14/2025 = estrutura e competências da Diretoria de TI e unidades vinculadas; PDTI 2025–2026 = instrumento tático-operacional de metas e orçamento. |
| **Fatores de Design e 3 Pilares de Valor (COBIT 2019)** | Citar 'COBIT 2019' sem mencionar seu diferencial em relação ao COBIT 5 nem explicar o que é 'valor'. | Explicar que os Fatores de Design (estratégia, perfil de risco, compliance, sourcing e papel da TI) adaptam sob medida o sistema de governança e seus 7 componentes, equilibrando os três pilares de geração de valor: realização de benefícios, otimização de riscos e otimização de recursos (eliminando licenças duplicadas). |
| **Conformidade Transversal (RA 17/2024 e LC 205/2025)** | Tratar segurança e ética de IA como 'problemas da área de TI' após o contrato já estar assinado. | Inserir gates prévios obrigatórios (análise de risco SGSI sob a RA nº 17/2024, privacidade LGPD e diretrizes de inovação aberta/ética/revisão humana da LC Estadual nº 205/2025) na etapa de aprovação do portfólio junto ao CETI e monitoramento contínuo de indicadores. |

### Espelho de Correção FCC

| ID | Categoria | Critério de Avaliação | Pontos |
| :---: | :--- | :--- | :---: |
| `c1` | Conteúdo Técnico | Quesito (a): Diferenciação clara entre Governança (EDM — 5 objetivos) e Gestão (APO/BAI/DSS/MEA — 35 objetivos; total 40 objetivos no COBIT 2019, sem confundir EDM com MEA) e alinhamento à ISO/IEC 38500:2024 (Engage Stakeholders + EDM para alta direção). | **15** |
| `c2` | Conteúdo Técnico | Quesito (b): Articulação exata das normas do TCE-GO sem erros de numeração: RN nº 13/2016 (CETI), RA nº 14/2024 (Governança Organizacional), RA nº 14/2025 (estrutura e competências da Diretoria de TI) e PDTI 2025–2026 (priorização, metas e orçamento). | **15** |
| `c3` | Conteúdo Técnico | Quesito (c): Uso dos Fatores de Design (e referência aos 7 componentes) do COBIT 2019 para customizar a governança ao TCE-GO; equilíbrio dos 3 pilares de Valor (benefícios, otimização de riscos e otimização de recursos) eliminando compras isoladas e licenças redundantes. | **15** |
| `c4` | Conteúdo Técnico | Quesito (d): Integração transversal da RA nº 17/2024 (PSI/SGSI, revogadora da RA nº 11/2022) e da LC Estadual nº 205/2025 (ética, transparência, IA aberta e explicabilidade/revisão humana) nos ritos de aprovação e monitoramento (KPIs/auditabilidade). | **15** |
| `e1` | Adequação e Estrutura | Resposta direta a todos os quesitos com progressão lógica, coesão e visão de controle externo. | **15** |
| `e2` | Adequação e Estrutura | Respeito ao limite de linhas (25-30 linhas) e linguagem técnica impessoal. | **10** |
| `n1` | Norma Culta | Ortografia, concordância, regência, pontuação e clareza redacional. | **15** |
| **—** | **TOTAL** | **Conteúdo (60) + Adequação e Estrutura (25) + Norma Culta (15)** | **100** |

### Resposta-Modelo (Nota 95–100 | 321 palavras · 2297 caracteres · ~29 linhas manuscritas densas)

> A fragmentação decisória no TCE-GO evidencia confusão entre governança e gestão de TI. À luz do COBIT 2019 (estruturado em quarenta objetivos) e da ISO/IEC 38500:2024 (voltada à alta direção mediante engajamento de partes interessadas e ciclo EDM), a governança reúne cinco objetivos EDM (Avaliar, Dirigir e Monitorar), responsáveis por fixar diretrizes, prioridades estratégicas e apetite a risco. Já a gestão executiva abrange trinta e cinco objetivos (APO, BAI, DSS e MEA) voltados a planejar, construir, entregar, suportar e monitorar a execução, sem confundir MEA (monitoramento gerencial) com EDM (supervisão estratégica colegiada).
>
> No arcabouço normativo do Tribunal, a Resolução Administrativa nº 14/2024 estabelece a Política de Governança Organizacional, orientando alinhamento estratégico e avaliação de resultados. Desdobrando essa diretriz, o Comitê Estratégico de TI (CETI), instituído pela Resolução Normativa nº 13/2016 como colegiado consultivo permanente, deve apreciar demandas estratégicas e subsidiar a priorização de investimentos. O PDTI 2025–2026 converte tais objetivos em metas, ações e orçamento, cabendo à Diretoria de TI e suas unidades vinculadas (competências definidas na RA nº 14/2025) executar projetos e serviços aderentes ao plano aprovado.
>
> Para conter contratações isoladas e sobreposição de licenças, recomenda-se customizar o sistema de governança e seus sete componentes por meio dos Fatores de Design do COBIT 2019 (estratégia, metas, perfil de risco, compliance, papel da TI e modelo de sourcing). Toda aquisição de nuvem ou inteligência artificial deve submeter-se à avaliação prévia de portfólio que equilibre os três pilares de Valor: realização de benefícios institucionais, otimização de riscos e otimização de recursos públicos, extinguindo redundâncias orçamentárias.
>
> Transversalmente, nenhum projeto deve avançar sem gates prévios de segurança, privacidade e ética vinculados à PSI/SGSI vigente (RA nº 17/2024, que revogou a RA nº 11/2022) e às diretrizes da LC Estadual nº 205/2025 — estimulando interoperabilidade, soluções abertas auditáveis, explicabilidade e revisão humana em IA. Por conseguinte, indicadores estratégicos e monitoramento contínuo consolidam uma TI orientada ao valor público e exemplar perante o próprio controle externo.

> **Dica de Ouro FCC:** Memorize o quarteto normativo do TCE-GO sem trocar um dígito: RN 13/2016 = CETI | RA 14/2024 = Governança Organizacional | RA 17/2024 = PSI/SGSI (revogou RA 11/2022) | RA 14/2025 = Estrutura/Diretoria de TI. E no COBIT 2019, jamais confunda EDM (governança) com MEA (gestão)!

---
