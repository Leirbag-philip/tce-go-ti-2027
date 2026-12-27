# Mapas Mentais — TCE-GO TI (Edital nº 01/2026 • Banca FCC)

> **Como usar:** Leia cada mapa fazendo *active recall* (cubra um ramo e tente explicar em voz alta no formato **T-N-A-C**: Tese → Norma/Framework → Aplicação TCE-GO → Risco/Controle). Abra também [mapas_mentais.html](mapas_mentais.html) para versão interativa offline com busca e colapso de nós.

---

## Mapa 1 — IA, Ciência de Dados & Sistemas Agentivos (9 questões — 20% das Específicas!)

```mermaid
flowchart LR
  A["IA, ML & Agentivos (9q)"] --> B["Machine Learning"]
  B --> B1["Supervisionado: Classificação / Regressão"]
  B --> B2["Não supervisionado: Clustering / PCA"]
  B --> B3["Reforço: Recompensa / RLHF"]
  B --> B4["Métricas Desbalanceadas: Recall, Precision, F1, AUC-PR"]
  B --> B5["Overfitting vs Underfitting + Sem Data Leakage"]
  A --> C["IA Generativa & RAG"]
  C --> C1["Transformer: Self-Attention O(n²)"]
  C --> C2["RAG: Chunking → Embeddings → Vetorial + ACL → Grounding"]
  C --> C3["RAG vs Fine-Tuning vs Prompt"]
  C --> C4["Evals: Recall@k, MRR, Faithfulness"]
  A --> D["Eng. SW Assistida por IA"]
  D --> D1["Intent-Based Programming"]
  D --> D2["Prompt Eng. vs Context Eng. (evita lost-in-the-middle)"]
  D --> D3["MCP: JSON-RPC (Resources, Tools, Prompts)"]
  D --> D4["Riscos: Prompt Injection Indireta, Slopsquatting, Shadow AI"]
  A --> E["Ética & Governança"]
  E --> E1["XAI: SHAP (global/local) & LIME (local)"]
  E --> E2["Human-in-the-loop + LGPD Art. 20 (revisão automatizada)"]
```

---

## Mapa 2 — Segurança da Informação & Resposta a Incidentes (4q + Estudo de Caso!)

```mermaid
flowchart LR
  S["Segurança da Informação"] --> P["CIDAN"]
  P --> P1["Confidencialidade: AES/RSA"]
  P --> P2["Integridade: SHA-256 / HMAC"]
  P --> P3["Disponibilidade: HA / Backup"]
  P --> P4["Autenticidade & Não Repúdio: Assinatura Digital"]
  S --> Z["Identidade & Zero Trust"]
  Z --> Z1["NIST SP 800-207: Verify Explicitly + Least Privilege"]
  Z --> Z2["OAuth 2.0 (Autorização) + OIDC (Autenticação)"]
  Z --> Z3["JWT (JWS Base64URL assinado, NÃO cifrado!)"]
  Z --> Z4["MFA (saber + ter + ser) • FIDO2"]
  S --> O["OWASP & DevSecOps"]
  O --> O1["A01 Broken Access Control / BOLA"]
  O --> O2["SQLi → Prepared Statements | XSS → CSP/Encoding | CSRF → SameSite"]
  O --> O3["Shift-Left: SAST + SCA/SBOM + Secret Scan + DAST"]
  S --> I["ISO 27000 & Incidentes"]
  I --> I1["27001 Certificável | 27002 (93 controles) | 27005 Riscos | 27701 Privacidade"]
  I --> I2["NIST 800-61: Prep → Detect → Contain/Eradicate/Recover → Post"]
  I --> I3["Ransomware: RPO (dados) vs RTO (tempo) + Backup 3-2-1-1-0"]
```

---

## Mapa 3 — Legislação Aplicada à TI & Normativos TCE-GO (4q + Ouro na Discursiva!)

```mermaid
flowchart LR
  L["Legislação TI & TCE-GO"] --> G["Quarteto TCE-GO"]
  G --> G1["RN nº 13/2016 → CETI (Estratégico)"]
  G --> G2["RA nº 14/2024 → Governança Organizacional"]
  G --> G3["RA nº 17/2024 → PSI / SGSI (revogou RA 11/2022!)"]
  G --> G4["RA nº 14/2025 → Diretoria de TI e unidades"]
  G --> G5["LC Estadual nº 205/2025 + PDTI 2025–2026"]
  L --> LG["LGPD (Lei 13.709/2018)"]
  LG --> LG1["Art. 6º: Finalidade, Necessidade, Segurança, Accountability"]
  LG --> LG2["Art. 23: Poder Público (dispensa consentimento p/ obrigação legal/política)"]
  LG --> LG3["Art. 20: Revisão de decisão automatizada"]
  LG --> LG4["Art. 48: Incidente relevante → ANPD + titular"]
  LG --> LG5["Anonimização (fora) vs Pseudonimização (dentro!)"]
  L --> LI["Lei 14.133/2021 (TIC)"]
  LI --> LI1["Art. 18: DFD → ETP → TR → Mapa de Riscos"]
  LI --> LI2["Pagamento por resultado / SLA-ANS (vedado homem-hora cego)"]
  LI --> LI3["Anti Lock-in: APIs abertas, portabilidade, plano de saída"]
  LI --> LI4["Pregão: menor preço/maior desconto (NÃO técnica e preço!)"]
  L --> GD["Governo Digital & ICP-Brasil"]
  GD --> GD1["Lei 14.129/2021: Once-only, Interoperabilidade, Dados Abertos + presencial"]
  GD --> GD2["ICP-Brasil: AR (valida) | AC (emite) | LCR/OCSP (revogação)"]
```

---

## Mapa 4 — Engenharia de Software & Desenvolvimento (9q — 20% das Específicas!)

```mermaid
flowchart LR
  E["Eng. Software + Dev (9q)"] --> D["Dev & APIs (5q)"]
  D --> D1["Big-O: Busca Binária O(log n) | Hash O(1) | Merge O(n log n) estável"]
  D --> D2["Java (Checked vs RuntimeException, equals/hashCode) | Python (yield, hashable)"]
  D --> D3["TS (unknown > any) | Node Event Loop (microtask > timer) | React hooks"]
  D --> D4["REST (safe/idempotente, 401 vs 403) | GraphQL (N+1) | WebSocket (full-duplex)"]
  E --> ARQ["Arquitetura & Design"]
  ARQ --> ARQ1["Monolito Modular vs SOA vs Microsserviços (Strangler Fig) vs EDA"]
  ARQ --> ARQ2["SOLID + DRY/KISS/YAGNI • Alta coesão, baixo acoplamento"]
  ARQ --> ARQ3["GoF: Decorator, Adapter, Facade, Strategy, Observer, Singleton"]
  E --> PRO["Ágil, Modelagem & Testes"]
  PRO --> PRO1["Scrum (Review=produto, Retro=processo) | Kanban (WIP) | XP (TDD)"]
  PRO --> PRO2["UML: include (Base→Inc) vs extend (Ext→Base) • Composição=cheio"]
  PRO --> PRO3["BPMN: XOR (X=1) | AND (+=todos) | OR (O=1+)"]
  PRO --> PRO4["Pirâmide: Unitário → Integração → E2E | Caixa Preta (valor limite)"]
```

---

## Mapa 5 — Banco de Dados (Relacional, NoSQL & Vetorial) (4q)

```mermaid
flowchart LR
  B["Banco de Dados"] --> R["Relacional & SQL"]
  R --> R1["1FN (atômico) → 2FN (sem dep. parcial) → 3FN (sem transitiva) → BCNF"]
  R --> R2["WHERE (linhas) vs HAVING (grupos) | UNION vs UNION ALL"]
  R --> R3["Álgebra: σ (linhas) | π (colunas) | ⋈ (junção)"]
  R --> R4["View (lógica) vs Materialized View (física)"]
  B --> T["ACID & Performance"]
  T --> T1["PostgreSQL: MVCC, Read Committed, Autovacuum, WAL, pgvector"]
  T --> T2["Oracle: Undo, Redo, RAC, Data Guard"]
  T --> T3["Índices: B-Tree (prefixo), Hash (=), GIN (JSONB/trgm), GiST"]
  T --> T4["Replicação síncrona (RPO=0) vs assíncrona ≠ Backup!"]
  B --> N["NoSQL & Vetorial"]
  N --> N1["CAP: em Partição (P) escolhe CP ou AP"]
  N --> N2["Redis (memória/cache) | MongoDB (JSON) | Neo4j (grafos/fraude)"]
  N --> N3["Vetorial: Embeddings + Cosseno + ANN (HNSW / IVF)"]
```

---

## Mapa 6 — SO, Redes & Computação em Nuvem (5q)

```mermaid
flowchart LR
  N["SO, Redes & Nuvem"] --> SO["Sistemas Operacionais"]
  SO --> SO1["Processo vs Thread | Deadlock: 4 condições de Coffman"]
  SO --> SO2["PowerShell: Pipeline de Objetos .NET ($_), Verbo-Substantivo"]
  SO --> SO3["AD DS | LDAP 389/636 | Kerberos 88 (tickets + NTP)"]
  SO --> SO4["VM (hypervisor+SO) vs Container (kernel compartilhado: namespaces/cgroups)"]
  N --> RD["Redes & Borda"]
  RD --> RD1["TCP (confiável) vs UDP | HTTP/2 (TCP, HoL transp.) vs HTTP/3 (QUIC/UDP)"]
  RD --> RD2["CIDR: /26=62 | /27=30 | /28=14 hosts úteis"]
  RD --> RD3["Forward vs Reverse Proxy | LB (L4/L7) | WAF (L7) | IDS vs IPS"]
  RD --> RD4["DNSSEC (assina, não cifra) | TLS 1.3 | mTLS"]
  N --> CL["Nuvem & Híbrido"]
  CL --> CL1["IaaS / PaaS / SaaS → Dados, IAM e LGPD ficam SEMPRE no órgão"]
  CL --> CL2["VPN IPsec / Link Dedicado + Federação SSO + FinOps (OpEx)"]
```

---

## Mapa 7 — DevOps, Entrega Contínua & Observabilidade (4q)

```mermaid
flowchart LR
  V["DevOps & Entrega"] --> CI["Git & CI/CD"]
  CI --> CI1["Git Flow vs Trunk-Based + Feature Flags"]
  CI --> CI2["revert (seguro) vs reset --hard (destrutivo) • rebase ≠ public"]
  CI --> CI3["CI → Delivery (gate manual) → Deployment (auto)"]
  CI --> CI4["Deploy: Rolling | Blue-Green | Canary (ex.: 5%)"]
  V --> KC["Containers & IaC"]
  KC --> KC1["Docker multi-stage • CMD vs ENTRYPOINT • Volumes"]
  KC --> KC2["K8s: Pod, Deployment, Service, Ingress, ConfigMap"]
  KC --> KC3["Secret = Base64 (exige KMS/RBAC!) • Readiness ≠ Liveness"]
  KC --> KC4["IaC Declarativa (Terraform) = Idempotente, sem Drift"]
  V --> OB["Observabilidade & DORA"]
  OB --> OB1["3 Pilares: Métricas, Logs, Traces (OpenTelemetry)"]
  OB --> OB2["Velocidade: Deploy Freq + Lead Time"]
  OB --> OB3["Estabilidade: Change Failure Rate + MTTR"]
```

---

## Mapa 8 — Governança de TI (COBIT 2019, ITIL v4, ISO 38500, PMBOK 8) (4q)

```mermaid
flowchart LR
  G["Governança de TI"] --> C["COBIT 2019"]
  C --> C1["40 objetivos = 5 EDM (Gov) + 35 Gestão (APO 14, BAI 11, DSS 6, MEA 4)"]
  C --> C2["Valor = Benefícios + Otimização de Riscos + Otimização de Recursos"]
  C --> C3["Fatores de Design (customização sob medida)"]
  G --> I["ITIL v4"]
  I --> I1["SVS + 4 Dimensões + 34 Práticas + 7 Princípios"]
  I --> I2["Incidente (restaurar) ≠ Problema (causa raiz) ≠ Requisição"]
  I --> I3["Mudança Padrão (pré-aprovada) | Normal | Emergencial (+ PIR)"]
  I --> I4["SLA (cliente) ≥ suportado por OLA (interno) e UC (fornecedor)"]
  G --> IS["ISO/IEC 38500:2024 & PMBOK 8"]
  IS --> IS1["ISO 38500: Avaliar, Dirigir, Monitorar (IA, nuvem, sustentabilidade)"]
  IS --> IS2["PMBOK 8: Princípios, Domínios, Valor, Tailoring & Híbrido/Ágil"]
```
