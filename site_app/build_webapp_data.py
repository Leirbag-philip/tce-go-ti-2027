#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Empacota todos os JSONs, dados de simulação, mapas mentais, legislação e cronograma
em site_app/data/bundle_data.js e copia os gráficos SVG para site_app/assets/.
Permite que o PWA funcione 100% offline, inclusive via file:// sem erro de CORS.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
APP_DIR = BASE_DIR / "site_app"
DATA_OUT = APP_DIR / "data" / "bundle_data.js"
ASSETS_DIR = APP_DIR / "assets"

sys.path.insert(0, str(BASE_DIR / "agenda"))
import gerar_agenda_ics  # type: ignore


MIND_MAPS = [
    {
        "title": "1. IA, Ciência de Dados & Sistemas Agentivos",
        "badge": "9q • 20% das Específicas",
        "nodes": [
            ["Machine Learning", ["Supervisionado: Classificação / Regressão", "Não supervisionado: Clustering (K-Means/DBSCAN), PCA", "Reforço: Recompensa / RLHF", "Desbalanceamento: Recall, Precision, F1, AUC-PR (NÃO só Acurácia)", "Overfitting (variância: L1/L2, dropout) vs Underfitting (viés)", "Data leakage: scaler só após split; série temporal = split temporal", "Bagging (Random Forest → variância) vs Boosting (XGBoost → viés)"]],
            ["IA Generativa & RAG", ["Transformer: Self-Attention O(n²), BERT (encoder), GPT (decoder)", "RAG: Ingestão → Chunking → Embeddings → Vetorial + ACL → Grounding", "RAG (dados dinâmicos/citação) vs Fine-Tuning (estilo/pesos) vs Prompt", "Temperature baixa (precisão) • Top-p (nucleus sampling)", "Evals: Recall@k, MRR, NDCG + Faithfulness/Groundedness"]],
            ["Eng. SW Assistida por IA & MCP", ["Intent-Based Programming: intenção + restrições + validação humana", "Prompt Eng. (instrução) vs Context Eng. (toda a janela + poda de ruído)", "MCP: JSON-RPC cliente-servidor (Resources, Tools, Prompts)", "Prompt Injection Indireta (OWASP LLM01) → sandbox, allowlist, HITL", "Codebase RAG por AST • Risco slopsquatting / Shadow AI • Evals + SAST/SCA"]],
            ["Ética, XAI & LGPD", ["LIME (local) vs SHAP (Shapley, local e global)", "LGPD Art. 20: revisão de decisão unicamente automatizada", "Human-in-the-loop para decisões administrativas/controle externo"]],
        ],
    },
    {
        "title": "2. Segurança da Informação & Incidentes",
        "badge": "4q + Estudo de Caso",
        "nodes": [
            ["CIDAN & Criptografia", ["Confidencialidade (AES/RSA), Integridade (SHA-256), Disponibilidade (HA/Backup)", "Autenticidade & Não Repúdio (assinatura digital com chave privada)", "Envelope Digital: dados com AES efêmera + chave cifrada com RSA/ECC pública do destino"]],
            ["Zero Trust & Identidade", ["NIST SP 800-207: verify explicitly, least privilege, assume breach, microssegmentação", "OAuth 2.0 (autorização) + OIDC (autenticação) + JWT (JWS = Base64URL assinado, NÃO cifrado!)", "MFA: saber + ter + ser (FIDO2 resistente a phishing)"]],
            ["OWASP Top 10 & DevSecOps", ["A01 Broken Access Control / BOLA (validar ownership no backend)", "SQLi → prepared statements | XSS → encoding + CSP | CSRF → SameSite/token", "Shift-Left: Secret Scan + SAST + SCA/SBOM + Image Scan + DAST", "Pentest (Black/Gray/White Box) com escopo/RoE autorizado"]],
            ["ISO 27000 & Ransomware", ["27001 (certificável SGSI) | 27002:2022 (93 controles/4 temas) | 27005 (riscos) | 27701 (privacidade)", "NIST 800-61: Preparação → Detecção/Análise → Contenção/Erradicação/Recuperação → Pós-Incidente", "RPO (perda de dados) vs RTO (indisponibilidade) • Backup 3-2-1-1-0 (1 imutável/air-gapped)"]],
        ],
    },
    {
        "title": "3. Legislação Aplicada à TI & TCE-GO",
        "badge": "4q + Ouro na Discursiva",
        "nodes": [
            ["Quarteto Normativo TCE-GO", ["RN nº 13/2016 → CETI (Comitê Estratégico de TI)", "RA nº 14/2024 → Política de Governança Organizacional", "RA nº 17/2024 → PSI / SGSI vigente (revogou RA nº 11/2022!)", "RA nº 14/2025 → Diretoria de TI e unidades vinculadas", "LC Estadual nº 205/2025 (Inovação IA) + PDTI 2025–2026"]],
            ["LGPD (Lei 13.709/2018)", ["Art. 6º: Finalidade, Adequação, Necessidade, Segurança, Prevenção, Accountability", "Art. 23: Poder Público (finalidade pública + DPO; dispensa consentimento em obrigação legal)", "Art. 48: comunicar incidente relevante à ANPD e ao titular", "Anonimização irreversível (fora) vs Pseudonimização (DENTRO da LGPD)"]],
            ["Lei nº 14.133/2021 (TIC)", ["Art. 18: DFD → ETP → TR → Mapa de Riscos", "SLAs/ANS e pagamento por resultado (vedado homem-hora cego)", "Anti lock-in: padrões abertos, portabilidade, plano de transição, titularidade do código", "Pregão: menor preço/maior desconto (NÃO técnica e preço!)"]],
            ["Governo Digital & ICP-Brasil", ["Lei nº 14.129/2021 + ENGD (Dec. 12.069/2024): interoperabilidade, once-only, dados abertos + presencial", "Lei 14.063/2020: Simples, Avançada, Qualificada (ICP-Brasil)", "ICP-Brasil: AR (valida) | AC (emite/revoga) | LCR/OCSP (consulta revogação)"]],
        ],
    },
    {
        "title": "4. Engenharia de Software & Desenvolvimento",
        "badge": "9q • 20% das Específicas",
        "nodes": [
            ["Desenvolvimento (5q)", ["Big-O: Busca Binária O(log n) | Hash médio O(1) | Merge Sort O(n log n) estável", "Java: Checked vs RuntimeException; Error/Exception < Throwable; equals→hashCode", "Python: yield (lazy O(1) memória), dict/set exigem hashables", "TS: unknown > any | Node Event Loop: microtasks > setTimeout | React hooks", "REST (safe: GET/HEAD/OPTIONS; idempotentes: +PUT/DELETE) | GraphQL (N+1) | WebSocket", "401 = não autenticado | 403 = sem autorização | Refatoração = sem mudar comportamento"]],
            ["Arquitetura & Design", ["Camadas vs SOA (ESB) vs Microsserviços (db per service, Strangler Fig) vs EDA", "SOLID (SRP, OCP, LSP, ISP, DIP) + DRY/KISS/YAGNI • Alta coesão, baixo acoplamento", "GoF: Singleton/Factory/Builder | Adapter/Facade/Decorator | Observer/Strategy", "ISO 25010: Disponibilidade = MTBF / (MTBF + MTTR)"]],
            ["Ágil, Modelagem & Testes", ["Scrum: Review (produto) vs Retrospective (processo); DoD global vs Critério por item", "Kanban: fluxo contínuo + limite WIP | XP: TDD, pair programming, refatoração", "UML: <<include>> Base→Inc (obrigatório) | <<extend>> Ext→Base (opcional) | Composição = cheio", "BPMN: XOR (X=1) | AND (+=todos) | OR (O=1+)", "Pirâmide: Unitário → Integração → E2E • Valor limite (caixa preta) • Estático (SAST)"]],
        ],
    },
    {
        "title": "5. Banco de Dados & Vetorial",
        "badge": "4q",
        "nodes": [
            ["Modelagem, SQL & Álgebra", ["1FN (atômico) → 2FN (sem dep. parcial) → 3FN (sem dep. transitiva) → BCNF", "WHERE (linhas) vs HAVING (grupos) | UNION vs UNION ALL | NULL → IS NULL", "Álgebra: σ (linhas) | π (colunas) | ⋈ (junção)", "View (lógica) vs Materialized View (física + REFRESH) | DELETE vs TRUNCATE vs DROP"]],
            ["ACID, Tuning & SGBDs", ["PostgreSQL: MVCC, Read Committed, Autovacuum, WAL, pgvector", "Oracle: Undo, Redo, RAC, Data Guard", "Índices: B-Tree (não acelera '%termo%'), Hash (=), GIN (JSONB/trgm), GiST", "Replicação síncrona (RPO=0) vs assíncrona ≠ Backup (DELETE replica!)"]],
            ["NoSQL & Bancos Vetoriais", ["CAP: em Partição (P) escolhe-se CP ou AP", "MongoDB (docs) | Redis (chave-valor RAM) | Cassandra (colunas) | Neo4j (grafos/fraude)", "Embeddings + similaridade cosseno + ANN: HNSW (grafo) e IVF (clusters)"]],
        ],
    },
    {
        "title": "6. SO, Redes & Nuvem",
        "badge": "5q",
        "nodes": [
            ["SO, AD & Containers", ["Processo vs Thread • Deadlock: quebrar 1 das 4 condições de Coffman", "PowerShell: pipeline de objetos .NET ($_), Verbo-Substantivo", "AD DS | LDAP 389 / LDAPS 636 | Kerberos 88 (tickets + NTP < 5 min)", "VM (hypervisor + SO) vs Container (kernel compartilhado: namespaces/cgroups)"]],
            ["Redes & Perímetro", ["TCP (confiável) vs UDP | HTTP/2 (TCP, HoL transp.) vs HTTP/3 (QUIC/UDP, sem HoL)", "CIDR: /26=62 | /27=30 | /28=14 hosts utilizáveis", "Forward Proxy (cliente) | Reverse Proxy (servidor) | LB (L4/L7) | WAF (L7)", "IDS (passivo) vs IPS (inline) | DNSSEC (assina, não cifra) | TLS 1.3 / mTLS"]],
            ["Nuvem Híbrida & FinOps", ["IaaS / PaaS / SaaS → Dados, IAM e LGPD permanecem SEMPRE com o órgão", "VPN IPsec / Link Dedicado + Federação SSO + FinOps (tagging, budgets, right-sizing)"]],
        ],
    },
    {
        "title": "7. DevOps, K8s & Observabilidade",
        "badge": "4q",
        "nodes": [
            ["Git & CI/CD", ["Git Flow vs Trunk-Based + Feature Flags", "CI → Delivery (gate manual) → Deployment (auto)", "git revert (seguro) vs reset --hard | Nunca rebase em branch pública", "Deploy: Rolling | Blue-Green (rollback instantâneo, 2x custo) | Canary (ex.: 5%)"]],
            ["Docker, K8s & IaC", ["Dockerfile multi-stage • CMD vs ENTRYPOINT • Volumes", "K8s: Pod, Deployment, Service, Ingress, ConfigMap, Secret (= Base64! Exige KMS/RBAC)", "Probes: Readiness (tráfego, não mata) vs Liveness (reinicia!) vs Startup", "IaC declarativa (Terraform/OpenTofu) = idempotente, versionada, sem drift"]],
            ["Observabilidade & DORA", ["Métricas + Logs estruturados + Traces distribuídos (OpenTelemetry)", "DORA Velocidade: Deployment Frequency + Lead Time for Changes", "DORA Estabilidade: Change Failure Rate + Time to Restore Service (MTTR)"]],
        ],
    },
    {
        "title": "8. Governança de TI",
        "badge": "4q",
        "nodes": [
            ["COBIT 2019", ["40 objetivos: 5 Governança (EDM) + 35 Gestão (APO 14, BAI 11, DSS 6, MEA 4)", "Tríade de Valor: Realização de Benefícios + Otimização de Riscos + Otimização de Recursos", "Fatores de Design (Design Factors) para customização contextual"]],
            ["ITIL v4", ["SVS + 4 Dimensões + 34 Práticas + 7 Princípios Orientadores", "Incidente (restaurar rápido) ≠ Problema (causa raiz/KEDB) ≠ Requisição", "Mudança: Padrão (pré-aprovada), Normal (CAB), Emergencial (+ PIR)", "SLA (cliente) ≥ suportado por OLA (interno) e UC (fornecedor)"]],
            ["ISO 38500:2024 & PMBOK 8", ["ISO/IEC 38500:2024: EDM + Engage Stakeholders (IA, nuvem, resiliência, sustentabilidade)", "PMBOK 8ª ed.: 6 princípios, 7 domínios, valor, tailoring e modelos híbridos/ágeis"]],
        ],
    },
]

LEGISLACAO_CARDS = [
    {"norma": "RN nº 13/2016 (TCE-GO)", "objeto": "CETI — Comitê Estratégico de TI", "detalhe": "Instância colegiada estratégica que alinha TI ao plano institucional, prioriza projetos e acompanha o PDTI."},
    {"norma": "RA nº 14/2024 (TCE-GO)", "objeto": "Política de Governança Organizacional", "detalhe": "Diretrizes superiores de governança, liderança, estratégia, controle e prestação de contas no Tribunal."},
    {"norma": "RA nº 17/2024 (TCE-GO)", "objeto": "PSI / SGSI Vigente (revogou RA 11/2022)", "detalhe": "Política de Segurança da Informação alinhada à ISO 27001/27002 e LGPD: ativos, backups, incidentes e papéis."},
    {"norma": "RA nº 14/2025 (TCE-GO)", "objeto": "Diretoria de TI e Unidades", "detalhe": "Estrutura organizacional e competências operacionais/táticas da Diretoria de TI do TCE-GO."},
    {"norma": "LC Estadual nº 205/2025 (GO)", "objeto": "Política Estadual de Inovação em IA", "detalhe": "Diretrizes de transparência, soluções abertas, explicabilidade e supervisão humana para IA no setor público goiano."},
    {"norma": "PDTI 2025–2026 (TCE-GO)", "objeto": "Plano Diretor de TI", "detalhe": "Desdobramento tático-operacional de metas, iniciativas, orçamento e contratações de TI do Tribunal."},
    {"norma": "LGPD (Lei nº 13.709/2018)", "objeto": "Proteção de Dados Pessoais", "detalhe": "Art. 6º (princípios), Art. 20 (revisão decisão automatizada), Art. 23 (Poder Público + DPO), Art. 46/48 (segurança/ANPD)."},
    {"norma": "Lei nº 14.133/2021 + 14.129/2021", "objeto": "Licitações TIC & Governo Digital", "detalhe": "Art. 18 (ETP/TR/Mapa Riscos), SLA por resultado, anti lock-in; Governo Digital: interoperabilidade, once-only e dados abertos."},
]


def main() -> None:
    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    svg_src = BASE_DIR / "analise_matematica" / "graficos"
    for svg in svg_src.glob("*.svg"):
        shutil.copy2(svg, ASSETS_DIR / svg.name)

    flashcards = json.loads((BASE_DIR / "dados" / "flashcards_tce_go.json").read_text(encoding="utf-8"))
    questoes = json.loads((BASE_DIR / "dados" / "questoes_fcc.json").read_text(encoding="utf-8"))
    casos = json.loads((BASE_DIR / "dados" / "estudos_de_caso.json").read_text(encoding="utf-8"))
    sim_raw = json.loads((BASE_DIR / "analise_matematica" / "resultados_simulacao.json").read_text(encoding="utf-8"))

    regimes_clean = {}
    for r in sim_raw["regimes"]:
        est = r["estatisticas_realizadas_N100k"]
        c30 = r["abstencao_sensibilidade"]["30%"]
        sens = r["sensibilidade_marginal"]
        ds_dg = sens["dS_dAG"]
        ds_de = sens["dS_dAE"]
        razao = sens.get("razao_E_sobre_G")
        if razao is None:
            razao = sens.get("razao_marginal_E_G") or (ds_de / ds_dg)
        regimes_clean[r["id"]] = {
            "id": r["id"],
            "nome": r["nome"],
            "peso_prior": r["peso_prior"],
            "mean_G": est["mean_G"],
            "sigma_G": est["sigma_G"],
            "mean_E": est["mean_E"],
            "sigma_E": est["sigma_E"],
            "sigma_S_obj": est["sigma_S_obj"],
            "presentes": c30["presentes"],
            "corte_top48": c30["corte_top48_S_obj"]["media"],
            "corte_top48_ip95": c30["corte_top48_S_obj"]["ip95_coortes"],
            "corte_top10_w1": c30["corte_top10_Nota_Final"]["1.0"]["media"],
            "corte_top10_w1_ip95": c30["corte_top10_Nota_Final"]["1.0"]["ip95_coortes"],
            "dS_dAG": ds_dg,
            "dS_dAE": ds_de,
            "razao_E_G": round(float(razao), 4),
        }

    perfis_clean = []
    for p in sim_raw["perfis"]:
        pr = p["por_regime"]
        p48 = 0.25 * pr["dificil"]["P_top48"] + 0.50 * pr["media"]["P_top48"] + 0.25 * pr["facil"]["P_top48"]
        p10 = (
            0.25 * pr["dificil"]["P_top10_w1_0"]
            + 0.50 * pr["media"]["P_top10_w1_0"]
            + 0.25 * pr["facil"]["P_top10_w1_0"]
        )
        p10_dado_48 = (p10 / p48) if p48 > 0 else 0.0
        perfis_clean.append({
            "id": p["id"],
            "nome": p["nome"],
            "mu_G": p["parametros_prova"]["mu_G"],
            "mu_E": p["parametros_prova"]["mu_E"],
            "mu_Disc": p["parametros_prova"]["mu_Disc"],
            "P_top48": round(p48 * 100, 2),
            "P_top10_dado_48": round(p10_dado_48 * 100, 2),
            "P_top10": round(p10 * 100, 2),
        })

    cronograma = []
    for i, (date_val, fase, manha, esp, caso, noite) in enumerate(gerar_agenda_ics.PLAN_DAYS, start=1):
        start_dt = gerar_agenda_ics.dt.datetime.combine(date_val, gerar_agenda_ics.dt.time(9, 0))
        end_dt = gerar_agenda_ics.dt.datetime.combine(date_val, gerar_agenda_ics.dt.time(15, 30))
        gcal = gerar_agenda_ics.make_gcal_url(
            f"TCE-GO Dia {i:02d}: {esp[:45]}",
            start_dt,
            end_dt,
            f"{fase}\nManhã: {manha}\nPeso 2: {esp}\nDiscursiva: {caso}\nNoite: {noite}",
        )
        cronograma.append({
            "dia": i,
            "data": date_val.strftime("%d/%m/%Y"),
            "iso": date_val.isoformat(),
            "fase": fase,
            "manha": manha,
            "esp": esp,
            "caso": caso,
            "noite": noite,
            "gcal_url": gcal,
        })

    bundle = {
        "flashcards": flashcards,
        "questoes": questoes,
        "casos": casos,
        "regimes": regimes_clean,
        "perfis": perfis_clean,
        "mind_maps": MIND_MAPS,
        "legislacao": LEGISLACAO_CARDS,
        "cronograma": cronograma,
    }

    js_text = "window.TCE_GO_DATA = " + json.dumps(bundle, ensure_ascii=False) + ";\n"
    DATA_OUT.write_text(js_text, encoding="utf-8")
    print(
        f"OK — bundle_data.js gerado ({len(js_text):,} bytes) | "
        f"flashcards={len(flashcards)}, questoes={len(questoes)}, casos={len(casos)}, dias={len(cronograma)}"
    )


if __name__ == "__main__":
    main()
