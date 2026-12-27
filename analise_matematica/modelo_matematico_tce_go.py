#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modelo Matemático e Simulação Monte Carlo (V2 — Calibração Empírica D04 2022 + Cota PcD)
Concurso: TCE-GO (Edital nº 01/2026) — Técnico de Controle Externo – Especialidade: TI (Banca FCC)
Calibração Empírica: Edital nº 09/2023 (Resultado Definitivo TCE-GO 2022 — D04 Analista TI e A01 PcD)
Data da prova: 17/01/2027 | Dias restantes: 22 dias

100% Python 3 stdlib (math, random, statistics, json, os, bisect, datetime).
Seed fixa = 42 para reprodutibilidade completa.
"""
from __future__ import annotations

import bisect
import json
import math
import os
import random
import statistics
from datetime import datetime, timezone

SEED = 42
N_POP = 100_000
N_COHORTS = 5_000
N_USER_MC = 100_000
P_TAIL_AMPLA = 0.06

# ==============================================================================
# DADOS OFICIAIS DO EDITAL 01/2026 (TÉCNICO TI - FCC)
# ==============================================================================
VAGAS_TOTAIS = 10
VAGAS_AMPLA = 7
VAGAS_NEGROS = 2
VAGAS_PCD = 1

INSCRITOS_TOTAIS = 5_222
INSCRITOS_PCD = 298
ABSTENCAO_PRINCIPAL = 0.30
ABSTENCOES_SENS = [0.25, 0.30, 0.35]

CORTE_DISCURSIVA_AMPLA = 48  # Ampla (+ empates na 48ª); PcD: TODOS os habilitados na objetiva!
DIAS_RESTANTES = 22

Q_GERAIS = 25
Q_ESPECIFICAS = 45
PESO_G = 1.0
PESO_E = 2.0
CORTE_HABILITACAO_OBJ = 150.0
MIN_DISCURSIVA_2026 = 50.0

PESOS_DISCURSIVA = [1.0, 1.5, 2.0]

# Baseline real do candidato em 26/12/2026
BASELINE_G_MEAN = 22.5
BASELINE_E_MEAN = 31.5
BASELINE_DISC_MEAN = 60.0

# ==============================================================================
# DADOS OFICIAIS DO EDITAL 09/2023 (RESULTADO DEFINITIVO TCE-GO 2022 — FCC)
# ==============================================================================
D04_2022_ROWS = [
    # (class, nome, disc, esp_acertos_40, esp_np, ger_acertos_60, ger_np, nf)
    (1,  "JOELIO VILA NOVA RIBEIRO",                 79.70, 31, 162.66, 52, 81.46, 403.52),
    (2,  "ANDERSON ORUI",                            81.00, 27, 147.50, 51, 80.18, 389.68),
    (3,  "LAURO PEREIRA DA MOTA JUNIOR",             79.30, 30, 158.86, 42, 68.68, 386.14),
    (4,  "IVAN DE OLIVEIRA RIOS",                    75.70, 29, 155.08, 32, 55.91, 362.39),
    (5,  "PEDRO CESAR DA SILVA ALVARES",             68.70, 28, 151.28, 43, 69.96, 358.64),
    (6,  "CLAUDIVAN DE CARVALHO CELESTINO",          79.00, 25, 139.92, 31, 54.64, 352.56),
    (7,  "JONATHAS MARQUES DAMASCENO",               68.00, 25, 139.92, 44, 71.24, 347.16),
    (8,  "THIAGO VINICIUS BARBOSA FERREIRA VENIS",   76.00, 23, 132.34, 31, 54.64, 338.98),
    (9,  "PAULO HENRIQUE DE MEDEIROS SILVA",         69.00, 22, 128.56, 29, 52.08, 318.64),
    (10, "JULIERME RODRIGUES DA SILVA",              60.00, 21, 124.78, 39, 64.85, 309.63),
    (11, "RENATA DE SOUZA ALVES PAULA CAVALCANTE",   62.00, 20, 120.98, 36, 61.02, 306.00),
]

A01_PCD_2022_ROWS = [
    # (cl_def, cl_geral, disc, esp_np, ger_np, nf)
    (1, 52,   88.00, 133.36, 69.50, 378.86),
    (2, None, 81.00, 123.64, 67.52, 353.16),
    (3, 131,  75.00, 138.22, 64.56, 352.78),
    (4, 142,  79.00, 126.08, 65.54, 349.62),
    (5, 143,  76.00, 128.50, 68.51, 349.01),
    (6, 161,  72.00, 135.80, 62.58, 342.38),
    (7, 178,  71.00, 138.22, 56.65, 336.87),
    (8, None, 70.50, 123.64, 64.56, 329.20),
    (9, None, 62.50, 130.94, 55.66, 311.60),
]

# Regimes calibrados empiricamente a partir de D04 2022 (sigma_E ~ 5.94 -> 6.0; teto Discursiva ~ 81-84)
REGIMES_CONFIG = [
    {
        "id": "dificil",
        "nome": "Difícil (Espelho D04/2022)",
        "descricao": "Espelho direto de D04/2022: sigma_E ≈ 5,95, média baixa em TI e teto discursivo ~81–82.",
        "peso_prior": 0.30,
        "mu_G": 12.5,
        "sigma_G": 3.35,
        "mu_E": 17.5,
        "sigma_E": 5.95,
        "rho_GE": 0.55,
        "disc_mu_pop": 45.5,
        "disc_sigma_pop": 13.0,
        "disc_beta_zobj": 5.5,
        "disc_cap": 82.0,
    },
    {
        "id": "media",
        "nome": "Média (Técnico TI FCC)",
        "descricao": "Dificuldade típica de Técnico TI FCC mantendo sigma_E = 6,00 e correção severa na discursiva (teto ~83).",
        "peso_prior": 0.50,
        "mu_G": 14.5,
        "sigma_G": 3.45,
        "mu_E": 20.5,
        "sigma_E": 6.00,
        "rho_GE": 0.48,
        "disc_mu_pop": 49.0,
        "disc_sigma_pop": 12.5,
        "disc_beta_zobj": 5.5,
        "disc_cap": 83.5,
    },
    {
        "id": "facil",
        "nome": "Fácil (Teto Comprimido)",
        "descricao": "Prova mais acessível em objetiva, mas preservando o padrão restritivo da FCC em Estudo de Caso de TI (teto ~85).",
        "peso_prior": 0.20,
        "mu_G": 16.5,
        "sigma_G": 3.25,
        "mu_E": 24.0,
        "sigma_E": 5.70,
        "rho_GE": 0.40,
        "disc_mu_pop": 53.0,
        "disc_sigma_pop": 12.0,
        "disc_beta_zobj": 5.0,
        "disc_cap": 85.0,
    },
]

# Perfis do candidato (com teto realista da Discursiva FCC TI <= 81!)
PERFIS_CONFIG = [
    {
        "id": "A_baseline",
        "nome": "A — Baseline Hoje (sem evolução)",
        "descricao": "Nível atual informado (G: 22–23/25, E: 30–33/45, Disc: 60/100).",
        "mu_G": 22.5, "sd_G": 1.25,
        "mu_E": 31.5, "sd_E": 2.30,
        "mu_Disc": 60.0, "sd_Disc": 6.5,
    },
    {
        "id": "B_passivo",
        "nome": "B — Releitura / 'Marcar X' Isolado",
        "descricao": "22 dias sem espaçamento nem treino ativo de Estudo de Caso.",
        "mu_G": 22.6, "sd_G": 1.20,
        "mu_E": 32.8, "sd_E": 2.25,
        "mu_Disc": 63.5, "sd_Disc": 6.2,
    },
    {
        "id": "C_anki_pomo",
        "nome": "C — Anki SM-2 + Pomodoro 50/10",
        "descricao": "Revisão espaçada + blocos 50/10 + ~5 estudos de caso.",
        "mu_G": 23.0, "sd_G": 1.10,
        "mu_E": 35.2, "sd_E": 2.10,
        "mu_Disc": 69.5, "sd_Disc": 5.2,
    },
    {
        "id": "D_otimo",
        "nome": "D — Protocolo Combinado Ótimo (Meta 22D)",
        "descricao": "Anki SM-2 + 50/10 + Caderno de Erros + 12 Estudos de Caso T-N-A-C (meta realista dentro do teto de 81).",
        "mu_G": 23.2, "sd_G": 1.00,
        "mu_E": 36.8, "sd_E": 1.95,
        "mu_Disc": 75.0, "sd_Disc": 4.2,
    },
    {
        "id": "E_teto",
        "nome": "E — Execução Máxima (Teto Empírico TI)",
        "descricao": "Protocolo ótimo com fechamento quase total de lacunas e Estudo de Caso perto do recorde histórico (81,0).",
        "mu_G": 23.6, "sd_G": 0.90,
        "mu_E": 38.5, "sd_E": 1.80,
        "mu_Disc": 78.0, "sd_Disc": 3.5,
    },
]

BASE_DIR = r"C:\Users\harbt\.gemini\antigravity\scratch\TCE_GO\analise_matematica"
GRAFICOS_DIR = os.path.join(BASE_DIR, "graficos")
JSON_OUT = os.path.join(BASE_DIR, "resultados_simulacao.json")


def clamp(x: float, lo: float, hi: float) -> float:
    return lo if x < lo else (hi if x > hi else x)


def percentile(sorted_vals: list[float], p: float) -> float:
    n = len(sorted_vals)
    if n == 0:
        return 0.0
    if n == 1:
        return float(sorted_vals[0])
    idx = (p / 100.0) * (n - 1)
    lo = int(math.floor(idx))
    hi = int(math.ceil(idx))
    if lo == hi:
        return float(sorted_vals[lo])
    frac = idx - lo
    return float(sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac)


def summarize_dist(vals: list[float]) -> dict:
    s = sorted(vals)
    n = len(s)
    mean_v = math.fsum(s) / n
    var_v = math.fsum((x - mean_v) ** 2 for x in s) / (n - 1) if n > 1 else 0.0
    std_v = math.sqrt(var_v)
    se = std_v / math.sqrt(n) if n > 0 else 0.0
    return {
        "n": n,
        "media": round(mean_v, 4),
        "desvio": round(std_v, 4),
        "mediana": round(percentile(s, 50.0), 4),
        "p05": round(percentile(s, 5.0), 4),
        "p25": round(percentile(s, 25.0), 4),
        "p75": round(percentile(s, 75.0), 4),
        "p95": round(percentile(s, 95.0), 4),
        "ic95_media": [round(mean_v - 1.96 * se, 4), round(mean_v + 1.96 * se, 4)],
        "ip95_coortes": [round(percentile(s, 2.5), 4), round(percentile(s, 97.5), 4)],
    }


def pearson_corr(xs, ys) -> float:
    n = len(xs)
    mx = math.fsum(xs) / n
    my = math.fsum(ys) / n
    num = math.fsum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.fsum((x - mx) ** 2 for x in xs)
    dy = math.fsum((y - my) ** 2 for y in ys)
    d = math.sqrt(dx * dy)
    return num / d if d > 0 else 0.0


def build_binomial_sampler(n: int, p: float):
    mu = n * p
    sigma = math.sqrt(n * p * (1.0 - p))
    lo = max(0, int(math.floor(mu - 8.0 * sigma)))
    hi = min(n, int(math.ceil(mu + 8.0 * sigma)))
    lg_n1 = math.lgamma(n + 1)
    log_p = math.log(p)
    log_q = math.log(1.0 - p)
    ks, cdf = [], []
    acc = 0.0
    for k in range(lo, hi + 1):
        lp = lg_n1 - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * log_p + (n - k) * log_q
        acc += math.exp(lp)
        ks.append(k)
        cdf.append(acc)
    inv = 1.0 / cdf[-1]
    cdf = [c * inv for c in cdf]
    cdf[-1] = 1.0

    def sample(rng: random.Random) -> int:
        idx = bisect.bisect_left(cdf, rng.random())
        return ks[min(idx, len(ks) - 1)]

    return sample


def analyze_edital_2022() -> dict:
    """Extrai estatísticas exatas por inversão linear do Edital nº 09/2023 (D04 TI + A01 PcD)."""
    def linreg(xs, ys):
        mx, my = statistics.mean(xs), statistics.mean(ys)
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        return my - b * mx, b

    aE, bE = linreg([r[3] for r in D04_2022_ROWS], [r[4] for r in D04_2022_ROWS])
    sigmaE_2022 = 20.0 / bE
    muE_2022 = (100.0 - aE) / bE

    aG, bG = linreg([r[5] for r in D04_2022_ROWS], [r[6] for r in D04_2022_ROWS])
    sigmaG_2022 = 10.0 / bG
    muG_2022 = (50.0 - aG) / bG

    discs = [r[2] for r in D04_2022_ROWS]
    objs = [r[4] + r[6] for r in D04_2022_ROWS]
    nfs = [r[7] for r in D04_2022_ROWS]

    return {
        "edital": "Edital nº 09/2023 (Concurso TCE-GO 2022 — Banca FCC)",
        "cargo": "D04 — Analista de Controle Externo – Especialidade Tecnologia da Informação",
        "inscritos_d04": 288,
        "habilitados_finais_d04": len(D04_2022_ROWS),
        "taxa_habilitacao_pct": round(len(D04_2022_ROWS) / 288 * 100, 2),
        "habilitados_pcd_d04": 0,
        "especificas_40q_peso2": {
            "slope_pts_por_acerto": round(bE, 4),
            "sigma_2022": round(sigmaE_2022, 4),
            "mu_2022": round(muE_2022, 4),
            "acerto_medio_pct": round(muE_2022 / 40 * 100, 2),
            "sigma_escalado_45q": round(sigmaE_2022 * 45 / 40, 4),
            "mu_escalado_45q": round(muE_2022 * 45 / 40, 4),
        },
        "gerais_60q_peso1": {
            "slope_pts_por_acerto": round(bG, 4),
            "sigma_2022": round(sigmaG_2022, 4),
            "mu_2022": round(muG_2022, 4),
            "acerto_medio_pct": round(muG_2022 / 60 * 100, 2),
            "sigma_escalado_25q": round(sigmaG_2022 * 25 / 60, 4),
            "mu_escalado_25q": round(muG_2022 * 25 / 60, 4),
        },
        "discursiva_d04": {
            "teto_empirico_max": max(discs),
            "minimo_habilitado": min(discs),
            "media_habilitados": round(statistics.mean(discs), 2),
            "mediana_habilitados": round(statistics.median(discs), 2),
            "desvio_habilitados": round(statistics.stdev(discs), 2),
            "notas": discs,
        },
        "objetiva_d04": {
            "max": round(max(objs), 2),
            "min": round(min(objs), 2),
            "media": round(statistics.mean(objs), 2),
        },
        "nota_final_d04_peso2_disc": {
            "1o_lugar": nfs[0],
            "5o_lugar": nfs[4],
            "11o_lugar": nfs[-1],
        },
        "referencia_pcd_a01_2022": {
            "habilitados_pcd_a01": len(A01_PCD_2022_ROWS),
            "habilitados_totais_a01": 218,
            "1o_pcd_nota": A01_PCD_2022_ROWS[0][5],
            "1o_pcd_pos_geral": A01_PCD_2022_ROWS[0][1],
            "2o_pcd_nota": A01_PCD_2022_ROWS[1][5],
            "gap_1o_pcd_vs_1o_geral": round(415.42 - A01_PCD_2022_ROWS[0][5], 2),
            "gap_1o_vs_2o_pcd": round(A01_PCD_2022_ROWS[0][5] - A01_PCD_2022_ROWS[1][5], 2),
        },
    }


def simulate_study_methods() -> dict:
    days = list(range(0, DIAS_RESTANTES + 1))
    review_days = [1, 3, 7, 14, 20]

    r_releitura = [math.exp(-t / 2.5) for t in days]
    r_marcar_x = [math.exp(-t / 5.5) for t in days]
    r_pomo = [math.exp(-t / 7.2) if t < 10 else math.exp(-(t - 10) / (7.2 * 1.45)) for t in days]

    def srs_curve(s0: float, factor: float, cap: float = 1.0):
        vals = [cap]
        s_cur, last, k = s0, 0, 0
        for t in range(1, DIAS_RESTANTES + 1):
            if t in review_days:
                k += 1
                s_cur = s0 * (factor ** k)
                last = t
                vals.append(min(cap, 0.995 if cap == 1.0 else cap))
            else:
                vals.append(min(cap, math.exp(-(t - last) / s_cur)))
        return vals

    def avg_cohort_no_rev(s_val: float) -> float:
        return sum(math.exp(-(DIAS_RESTANTES - d0) / s_val) for d0 in range(DIAS_RESTANTES)) / DIAS_RESTANTES

    def avg_cohort_srs(s0: float, factor: float, cap: float = 1.0) -> float:
        vals = []
        for d0 in range(DIAS_RESTANTES):
            s_cur, last, k = s0, d0, 0
            for off in review_days:
                if d0 + off <= DIAS_RESTANTES:
                    k += 1
                    s_cur = s0 * (factor ** k)
                    last = d0 + off
            vals.append(min(cap, math.exp(-(DIAS_RESTANTES - last) / s_cur)))
        return sum(vals) / len(vals)

    r_anki = srs_curve(2.5, 2.1, 1.0)
    r_opt = srs_curve(3.2, 2.25, 0.985)

    # Curva realista da Discursiva TI calibrada no teto empírico D04/2022 (D_max = 82,0 — não 92!)
    d_max_ti = 82.0
    lam_disc = 0.14
    disc_curve = [
        {"k": k, "nota_esperada": round(d_max_ti - (d_max_ti - BASELINE_DISC_MEAN) * math.exp(-lam_disc * k), 2)}
        for k in range(0, 15)
    ]

    summary = [
        {"id": "releitura_passiva", "nome": "Releitura Passiva", "retencao_D22": round(r_releitura[22], 4), "media_edital_D22": round(avg_cohort_no_rev(2.5), 4), "transferencia_fcc": 0.45},
        {"id": "marcar_x_isolado", "nome": "Questões 'Marcar X' Isoladas", "retencao_D22": round(r_marcar_x[22], 4), "media_edital_D22": round(avg_cohort_no_rev(5.5), 4), "transferencia_fcc": 0.72},
        {"id": "pomodoro_50_10_isolado", "nome": "Pomodoro 50/10 Isolado", "retencao_D22": round(r_pomo[22], 4), "media_edital_D22": round(avg_cohort_no_rev(7.2), 4), "transferencia_fcc": 0.78},
        {"id": "anki_sm2_fsrs", "nome": "Anki SM-2 / FSRS (D+1,3,7,14,20)", "retencao_D22": round(r_anki[22], 4), "media_edital_D22": round(avg_cohort_srs(2.5, 2.1, 1.0), 4), "transferencia_fcc": 0.84},
        {"id": "protocolo_combinado_otimo", "nome": "Protocolo Combinado Ótimo (22D)", "retencao_D22": round(r_opt[22], 4), "media_edital_D22": round(avg_cohort_srs(3.2, 2.25, 0.985), 4), "transferencia_fcc": 0.96},
    ]
    for s in summary:
        s["indice_efetivo"] = round(s["media_edital_D22"] * s["transferencia_fcc"], 4)

    return {
        "dias": days,
        "dias_revisao": review_days,
        "series": {
            "releitura_passiva": [round(x, 4) for x in r_releitura],
            "marcar_x_isolado": [round(x, 4) for x in r_marcar_x],
            "pomodoro_50_10_isolado": [round(x, 4) for x in r_pomo],
            "anki_sm2_fsrs": [round(x, 4) for x in r_anki],
            "protocolo_combinado_otimo": [round(x, 4) for x in r_opt],
        },
        "resumo_metodos": summary,
        "curva_discursiva_ti_teto82": {
            "formula": "D(k) = 82.0 - (82.0 - 60.0) * exp(-0.14 * k)",
            "D_max_empirico": d_max_ti,
            "pontos": disc_curve,
        },
    }


def simulate_regime(cfg: dict, rng: random.Random) -> tuple[dict, dict]:
    """Simula população geral (N=100k), coortes Ampla e coortes PcD (Paridade e Empírico)."""
    mu_g_t, sd_g_t = cfg["mu_G"], cfg["sigma_G"]
    mu_e_t, sd_e_t = cfg["mu_E"], cfg["sigma_E"]
    rho = cfg["rho_GE"]
    chol_b = math.sqrt(1.0 - rho * rho)
    gauss = rng.gauss

    a_g = [0] * N_POP
    a_e = [0] * N_POP
    for i in range(N_POP):
        e1 = gauss(0.0, 1.0)
        e2 = gauss(0.0, 1.0)
        vg = int(clamp(round(mu_g_t + sd_g_t * e1), 0, Q_GERAIS))
        ve = int(clamp(round(mu_e_t + sd_e_t * (rho * e1 + chol_b * e2)), 0, Q_ESPECIFICAS))
        a_g[i] = vg
        a_e[i] = ve

    mean_g = math.fsum(a_g) / N_POP
    mean_e = math.fsum(a_e) / N_POP
    sd_g = math.sqrt(math.fsum((x - mean_g) ** 2 for x in a_g) / (N_POP - 1))
    sd_e = math.sqrt(math.fsum((x - mean_e) ** 2 for x in a_e) / (N_POP - 1))
    rho_emp = pearson_corr(a_g, a_e)

    inv_sd_g = 10.0 / sd_g
    inv_sd_e = 10.0 / sd_e
    np_g = [(x - mean_g) * inv_sd_g + 50.0 for x in a_g]
    np_e = [(x - mean_e) * inv_sd_e + 50.0 for x in a_e]
    s_obj = [PESO_G * g + PESO_E * e for g, e in zip(np_g, np_e)]

    mean_sobj = math.fsum(s_obj) / N_POP
    sd_sobj = math.sqrt(math.fsum((x - mean_sobj) ** 2 for x in s_obj) / (N_POP - 1))

    # Discursiva TI calibrada com teto empírico real (D04/2022: máx 81,00!)
    d_mu, d_sd, d_beta, d_cap = cfg["disc_mu_pop"], cfg["disc_sigma_pop"], cfg["disc_beta_zobj"], cfg["disc_cap"]
    d_res = math.sqrt(max(1.0, d_sd ** 2 - d_beta ** 2))
    disc = [0.0] * N_POP
    for i in range(N_POP):
        z_obj = (s_obj[i] - mean_sobj) / sd_sobj
        raw_d = d_mu + d_beta * z_obj + gauss(0.0, d_res)
        # Compressão suave próxima ao teto empírico da banca FCC em TI
        if raw_d > d_cap - 6.0:
            excess = raw_d - (d_cap - 6.0)
            raw_d = (d_cap - 6.0) + 6.0 * math.tanh(excess / 8.0)
        disc[i] = clamp(raw_d, 0.0, d_cap)

    hab_obj = [i for i in range(N_POP) if s_obj[i] >= CORTE_HABILITACAO_OBJ]
    hab_both = [i for i in hab_obj if disc[i] >= MIN_DISCURSIVA_2026]
    disc_hab_vals = [disc[i] for i in hab_both]
    disc_sorted_all = sorted(disc)

    # Subpopulação PcD Empírica (calibrada no deslocamento observado em A01/D04 2022: -0.25 sd_G, -0.30 sd_E, -3.0 pts Disc)
    n_pcd_pool = 30_000
    pcd_emp_sobj = [0.0] * n_pcd_pool
    pcd_emp_disc = [0.0] * n_pcd_pool
    for i in range(n_pcd_pool):
        e1 = gauss(0.0, 1.0)
        e2 = gauss(0.0, 1.0)
        vg = int(clamp(round((mu_g_t - 0.25 * sd_g_t) + sd_g_t * e1), 0, Q_GERAIS))
        ve = int(clamp(round((mu_e_t - 0.30 * sd_e_t) + sd_e_t * (rho * e1 + chol_b * e2)), 0, Q_ESPECIFICAS))
        so = PESO_G * (50.0 + (vg - mean_g) * inv_sd_g) + PESO_E * (50.0 + (ve - mean_e) * inv_sd_e)
        z_obj = (so - mean_sobj) / sd_sobj
        raw_d = (d_mu - 3.0) + d_beta * z_obj + gauss(0.0, d_res)
        if raw_d > d_cap - 6.0:
            raw_d = (d_cap - 6.0) + 6.0 * math.tanh((raw_d - (d_cap - 6.0)) / 8.0)
        pcd_emp_sobj[i] = so
        pcd_emp_disc[i] = clamp(raw_d, 0.0, d_cap)

    # Ordenação por S_obj para Ampla
    order = sorted(range(N_POP), key=s_obj.__getitem__, reverse=True)
    k_tail = int(N_POP * P_TAIL_AMPLA)
    tail_idx = order[:k_tail]
    tail_sobj = [s_obj[i] for i in tail_idx]
    tail_ag = [a_g[i] for i in tail_idx]
    tail_ae = [a_e[i] for i in tail_idx]
    tail_disc = [disc[i] for i in tail_idx]

    abst_results = {}
    cohorts_main = None
    randrange = rng.randrange

    for abst in ABSTENCOES_SENS:
        n_pres_all = round(INSCRITOS_TOTAIS * (1.0 - abst))
        n_pres_pcd = round(INSCRITOS_PCD * (1.0 - abst))
        n_comp_all = n_pres_all - 1
        n_comp_pcd = n_pres_pcd - 1
        binom_all = build_binomial_sampler(n_comp_all, P_TAIL_AMPLA)
        n_coh = N_COHORTS if abs(abst - ABSTENCAO_PRINCIPAL) < 1e-9 else 1_500

        c48_list, c48_ag, c48_ae = [], [], []
        nf_ampla7 = {w: [] for w in PESOS_DISCURSIVA}
        nf_ampla10 = {w: [] for w in PESOS_DISCURSIVA}
        nf_pcd_par_1 = {w: [] for w in PESOS_DISCURSIVA}
        nf_pcd_par_3 = {w: [] for w in PESOS_DISCURSIVA}
        nf_pcd_emp_1 = {w: [] for w in PESOS_DISCURSIVA}
        nf_pcd_emp_3 = {w: [] for w in PESOS_DISCURSIVA}
        pcd_hab_counts_par = []
        pcd_hab_counts_emp = []

        for _ in range(n_coh):
            # --- AMPLA ---
            m_tail = max(CORTE_DISCURSIVA_AMPLA, binom_all(rng))
            idxs = sorted(randrange(k_tail) for _ in range(m_tail))
            i48 = idxs[CORTE_DISCURSIVA_AMPLA - 1]
            c48_list.append(tail_sobj[i48])
            c48_ag.append(tail_ag[i48])
            c48_ae.append(tail_ae[i48])

            top47 = [ix for ix in idxs[:CORTE_DISCURSIVA_AMPLA - 1] if tail_disc[ix] >= MIN_DISCURSIVA_2026]
            for w in PESOS_DISCURSIVA:
                nfs = sorted((tail_sobj[ix] + w * tail_disc[ix] for ix in top47), reverse=True)
                nf_ampla7[w].append(nfs[VAGAS_AMPLA - 1] if len(nfs) >= VAGAS_AMPLA else 0.0)
                nf_ampla10[w].append(nfs[VAGAS_TOTAIS - 1] if len(nfs) >= VAGAS_TOTAIS else 0.0)

            # --- PCD PARIDADE (208 concorrentes da mesma distribuição geral, TODOS habilitados obj >= 150 corrigem disc!) ---
            pcd_p_elig = []
            for _j in range(n_comp_pcd):
                k = randrange(N_POP)
                if s_obj[k] >= CORTE_HABILITACAO_OBJ and disc[k] >= MIN_DISCURSIVA_2026:
                    pcd_p_elig.append((s_obj[k], disc[k]))
            pcd_hab_counts_par.append(len(pcd_p_elig))
            for w in PESOS_DISCURSIVA:
                nfs = sorted((so + w * dd for so, dd in pcd_p_elig), reverse=True)
                nf_pcd_par_1[w].append(nfs[0] if len(nfs) >= 1 else 0.0)
                nf_pcd_par_3[w].append(nfs[2] if len(nfs) >= 3 else 0.0)

            # --- PCD EMPÍRICO (calibrado em A01/D04 2022) ---
            pcd_e_elig = []
            for _j in range(n_comp_pcd):
                k = randrange(n_pcd_pool)
                if pcd_emp_sobj[k] >= CORTE_HABILITACAO_OBJ and pcd_emp_disc[k] >= MIN_DISCURSIVA_2026:
                    pcd_e_elig.append((pcd_emp_sobj[k], pcd_emp_disc[k]))
            pcd_hab_counts_emp.append(len(pcd_e_elig))
            for w in PESOS_DISCURSIVA:
                nfs = sorted((so + w * dd for so, dd in pcd_e_elig), reverse=True)
                nf_pcd_emp_1[w].append(nfs[0] if len(nfs) >= 1 else 0.0)
                nf_pcd_emp_3[w].append(nfs[2] if len(nfs) >= 3 else 0.0)

        abst_results[f"{int(round(abst * 100))}%"] = {
            "abstencao": abst,
            "presentes": n_pres_all,
            "presentes_pcd": n_pres_pcd,
            "n_coortes": n_coh,
            "corte_top48_S_obj": summarize_dist(c48_list),
            "media_raw_G_no_corte48": round(math.fsum(c48_ag) / n_coh, 2),
            "media_raw_E_no_corte48": round(math.fsum(c48_ae) / n_coh, 2),
            "corte_top7_Ampla_NF": {str(w): summarize_dist(nf_ampla7[w]) for w in PESOS_DISCURSIVA},
            "corte_top10_Nota_Final": {str(w): summarize_dist(nf_ampla10[w]) for w in PESOS_DISCURSIVA},
            "pcd_habilitados_medios_paridade": round(math.fsum(pcd_hab_counts_par) / n_coh, 1),
            "pcd_habilitados_medios_empirico": round(math.fsum(pcd_hab_counts_emp) / n_coh, 1),
            "corte_1o_PcD_Paridade_NF": {str(w): summarize_dist(nf_pcd_par_1[w]) for w in PESOS_DISCURSIVA},
            "corte_top3_PcD_Paridade_NF": {str(w): summarize_dist(nf_pcd_par_3[w]) for w in PESOS_DISCURSIVA},
            "corte_1o_PcD_Empirico_NF": {str(w): summarize_dist(nf_pcd_emp_1[w]) for w in PESOS_DISCURSIVA},
            "corte_top3_PcD_Empirico_NF": {str(w): summarize_dist(nf_pcd_emp_3[w]) for w in PESOS_DISCURSIVA},
        }
        if abs(abst - ABSTENCAO_PRINCIPAL) < 1e-9:
            cohorts_main = {
                "mean_g": mean_g, "sd_g": sd_g, "mean_e": mean_e, "sd_e": sd_e,
                "disc_cap": d_cap,
                "s48": c48_list,
                "nf_ampla7": nf_ampla7,
                "nf_ampla10": nf_ampla10,
                "nf_pcd_par_1": nf_pcd_par_1,
                "nf_pcd_par_3": nf_pcd_par_3,
                "nf_pcd_emp_1": nf_pcd_emp_1,
                "nf_pcd_emp_3": nf_pcd_emp_3,
            }

    dS_dAG = 10.0 / sd_g
    dS_dAE = 20.0 / sd_e
    regime_summary = {
        "id": cfg["id"],
        "nome": cfg["nome"],
        "descricao": cfg["descricao"],
        "peso_prior": cfg["peso_prior"],
        "estatisticas_realizadas_N100k": {
            "mean_G": round(mean_g, 4),
            "sigma_G": round(sd_g, 4),
            "mean_E": round(mean_e, 4),
            "sigma_E": round(sd_e, 4),
            "rho_GE": round(rho_emp, 4),
            "mean_S_obj": round(mean_sobj, 4),
            "sigma_S_obj": round(sd_sobj, 4),
            "pct_hab_obj_150": round(len(hab_obj) / N_POP, 4),
            "pct_hab_obj_e_disc50": round(len(hab_both) / N_POP, 4),
            "disc_p99_5_pop": round(percentile(disc_sorted_all, 99.5), 2),
            "disc_max_pop": round(disc_sorted_all[-1], 2),
            "disc_media_hab50": round(math.fsum(disc_hab_vals) / len(disc_hab_vals), 2),
        },
        "sensibilidade_marginal": {
            "dS_dAG": round(dS_dAG, 4),
            "dS_dAE": round(dS_dAE, 4),
            "razao_E_sobre_G": round(dS_dAE / dS_dAG, 4),
        },
        "abstencao_sensibilidade": abst_results,
    }
    return regime_summary, cohorts_main


def evaluate_profiles(cohorts_by_regime: dict, rng: random.Random) -> list[dict]:
    """Avalia os 5 perfis do candidato em N=100.000 realizações Monte Carlo (PcD e Ampla)."""
    gauss = rng.gauss
    randrange = rng.randrange
    out = []

    for p in PERFIS_CONFIG:
        por_regime = {}
        for rid, coh in cohorts_by_regime.items():
            mg, sg = coh["mean_g"], coh["sd_g"]
            me, se = coh["mean_e"], coh["sd_e"]
            d_cap = coh["disc_cap"]
            s48 = coh["s48"]
            n_c = len(s48)

            c_hab_obj = 0
            c_cr_pcd = 0
            c_top48 = 0
            c_ampla7 = {w: 0 for w in PESOS_DISCURSIVA}
            c_ampla10 = {w: 0 for w in PESOS_DISCURSIVA}
            c_pcd_par_1 = {w: 0 for w in PESOS_DISCURSIVA}
            c_pcd_par_3 = {w: 0 for w in PESOS_DISCURSIVA}
            c_pcd_emp_1 = {w: 0 for w in PESOS_DISCURSIVA}
            c_pcd_emp_3 = {w: 0 for w in PESOS_DISCURSIVA}
            sum_sobj = 0.0
            sum_disc = 0.0

            for _ in range(N_USER_MC):
                ag = clamp(round(p["mu_G"] + gauss(0.0, p["sd_G"])), 0, Q_GERAIS)
                ae = clamp(round(p["mu_E"] + gauss(0.0, p["sd_E"])), 0, Q_ESPECIFICAS)
                dd = clamp(p["mu_Disc"] + gauss(0.0, p["sd_Disc"]), 0.0, d_cap)
                so = (50.0 + 10.0 * (ag - mg) / sg) + 2.0 * (50.0 + 10.0 * (ae - me) / se)
                sum_sobj += so
                sum_disc += dd

                ci = randrange(n_c)
                hab_obj = so >= CORTE_HABILITACAO_OBJ
                hab_disc = dd >= MIN_DISCURSIVA_2026
                in_48 = hab_obj and (so >= s48[ci])

                if hab_obj:
                    c_hab_obj += 1
                if hab_obj and hab_disc:
                    c_cr_pcd += 1
                    for w in PESOS_DISCURSIVA:
                        nf = so + w * dd
                        if nf >= coh["nf_pcd_par_1"][w][ci]:
                            c_pcd_par_1[w] += 1
                        if nf >= coh["nf_pcd_par_3"][w][ci]:
                            c_pcd_par_3[w] += 1
                        if nf >= coh["nf_pcd_emp_1"][w][ci]:
                            c_pcd_emp_1[w] += 1
                        if nf >= coh["nf_pcd_emp_3"][w][ci]:
                            c_pcd_emp_3[w] += 1
                if in_48:
                    c_top48 += 1
                    if hab_disc:
                        for w in PESOS_DISCURSIVA:
                            nf = so + w * dd
                            if nf >= coh["nf_ampla7"][w][ci]:
                                c_ampla7[w] += 1
                            if nf >= coh["nf_ampla10"][w][ci]:
                                c_ampla10[w] += 1

            por_regime[rid] = {
                "S_obj_medio": round(sum_sobj / N_USER_MC, 2),
                "Disc_media_realizada": round(sum_disc / N_USER_MC, 2),
                "P_hab_obj_corrige_disc_PcD": round(c_hab_obj / N_USER_MC, 4),
                "P_CR_PcD": round(c_cr_pcd / N_USER_MC, 4),
                "P_1o_PcD_Paridade_w1_0": round(c_pcd_par_1[1.0] / N_USER_MC, 4),
                "P_1o_PcD_Paridade_w2_0": round(c_pcd_par_1[2.0] / N_USER_MC, 4),
                "P_top3_PcD_Paridade_w1_0": round(c_pcd_par_3[1.0] / N_USER_MC, 4),
                "P_1o_PcD_Empirico_w1_0": round(c_pcd_emp_1[1.0] / N_USER_MC, 4),
                "P_1o_PcD_Empirico_w2_0": round(c_pcd_emp_1[2.0] / N_USER_MC, 4),
                "P_top3_PcD_Empirico_w1_0": round(c_pcd_emp_3[1.0] / N_USER_MC, 4),
                "P_top48": round(c_top48 / N_USER_MC, 4),
                "P_top7_Ampla_w1_0": round(c_ampla7[1.0] / N_USER_MC, 4),
                "P_top10_w1_0": round(c_ampla10[1.0] / N_USER_MC, 4),
                "P_top10_w2_0": round(c_ampla10[2.0] / N_USER_MC, 4),
            }

        # Média bayesiana ponderada pelos priors (0.30, 0.50, 0.20)
        def wavg(key: str) -> float:
            return round(sum(cfg["peso_prior"] * por_regime[cfg["id"]][key] for cfg in REGIMES_CONFIG), 4)

        out.append({
            "id": p["id"],
            "nome": p["nome"],
            "descricao": p["descricao"],
            "parametros_prova": {
                "mu_G": p["mu_G"], "sd_G": p["sd_G"],
                "mu_E": p["mu_E"], "sd_E": p["sd_E"],
                "mu_Disc": p["mu_Disc"], "sd_Disc": p["sd_Disc"],
            },
            "por_regime": por_regime,
            "bayesiano": {
                "P_hab_obj_corrige_disc_PcD": wavg("P_hab_obj_corrige_disc_PcD"),
                "P_CR_PcD": wavg("P_CR_PcD"),
                "P_1o_PcD_Paridade_w1_0": wavg("P_1o_PcD_Paridade_w1_0"),
                "P_1o_PcD_Paridade_w2_0": wavg("P_1o_PcD_Paridade_w2_0"),
                "P_top3_PcD_Paridade_w1_0": wavg("P_top3_PcD_Paridade_w1_0"),
                "P_1o_PcD_Empirico_w1_0": wavg("P_1o_PcD_Empirico_w1_0"),
                "P_1o_PcD_Empirico_w2_0": wavg("P_1o_PcD_Empirico_w2_0"),
                "P_top3_PcD_Empirico_w1_0": wavg("P_top3_PcD_Empirico_w1_0"),
                "P_top48": wavg("P_top48"),
                "P_top7_Ampla_w1_0": wavg("P_top7_Ampla_w1_0"),
                "P_top10_w1_0": wavg("P_top10_w1_0"),
            },
        })
    return out


def generate_svgs(study: dict, regimes: list[dict], perfis: list[dict], coh_media: dict) -> None:
    os.makedirs(GRAFICOS_DIR, exist_ok=True)

    # 1. curva_retencao_metodos.svg
    W, H = 920, 480
    padL, padR, padT, padB = 72, 260, 58, 60
    cw, ch = W - padL - padR, H - padT - padB
    days = study["dias"]
    colors = {
        "releitura_passiva": ("#ef4444", "Releitura Passiva"),
        "marcar_x_isolado": ("#f59e0b", "Questões 'Marcar X' Isoladas"),
        "pomodoro_50_10_isolado": ("#8b5cf6", "Pomodoro 50/10 Isolado"),
        "anki_sm2_fsrs": ("#06b6d4", "Anki SM-2 / FSRS"),
        "protocolo_combinado_otimo": ("#22c55e", "Protocolo Combinado Ótimo"),
    }
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" fill="#0f172a" rx="12"/>',
        '<text x="36" y="34" fill="#f8fafc" font-size="18" font-weight="700">Curva de Retenção em 22 Dias — Métodos de Estudo (TCE-GO TI)</text>',
    ]
    for pct in (0, 20, 40, 60, 80, 100):
        y = padT + ch * (1 - pct / 100)
        lines.append(f'<line x1="{padL}" y1="{y:.1f}" x2="{padL+cw}" y2="{y:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{padL-10}" y="{y+4:.1f}" fill="#94a3b8" font-size="12" text-anchor="end">{pct}%</text>')
    for d in (0, 3, 7, 11, 14, 18, 22):
        x = padL + cw * (d / 22)
        lines.append(f'<line x1="{x:.1f}" y1="{padT}" x2="{x:.1f}" y2="{padT+ch}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{x:.1f}" y="{padT+ch+22}" fill="#94a3b8" font-size="12" text-anchor="middle">D{d}</text>')
    ly = padT + 20
    for key, (col, label) in colors.items():
        pts = " ".join(f"{padL + cw*(d/22):.1f},{padT + ch*(1 - v):.1f}" for d, v in zip(days, study["series"][key]))
        sw = "3.2" if key == "protocolo_combinado_otimo" else "2.2"
        lines.append(f'<polyline fill="none" stroke="{col}" stroke-width="{sw}" points="{pts}"/>')
        val22 = study["series"][key][-1] * 100
        lines.append(f'<rect x="{padL+cw+18}" y="{ly-10}" width="14" height="14" fill="{col}" rx="3"/>')
        lines.append(f'<text x="{padL+cw+40}" y="{ly+2}" fill="#e2e8f0" font-size="12.5" font-weight="600">{label}</text>')
        lines.append(f'<text x="{padL+cw+40}" y="{ly+18}" fill="#94a3b8" font-size="11">D22: {val22:.1f}%</text>')
        ly += 44
    lines.append('</svg>')
    with open(os.path.join(GRAFICOS_DIR, "curva_retencao_metodos.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # 2. monte_carlo_probabilidades.svg (PcD Empírico vs PcD Paridade vs Ampla Top 7)
    W2, H2 = 960, 500
    padL2, padR2, padT2, padB2 = 240, 48, 72, 60
    cw2, ch2 = W2 - padL2 - padR2, H2 - padT2 - padB2
    lines2 = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" font-family="Segoe UI, Arial, sans-serif">',
        f'<rect width="{W2}" height="{H2}" fill="#0f172a" rx="12"/>',
        '<text x="32" y="34" fill="#f8fafc" font-size="17" font-weight="700">Probabilidade de Aprovação (Monte Carlo 100k — Calibrado D04/2022 + Cota PcD)</text>',
        '<rect x="32" y="46" width="12" height="12" fill="#22c55e" rx="2"/><text x="50" y="56" fill="#cbd5e1" font-size="12">1º PcD (Empírico D04/A01)</text>',
        '<rect x="235" y="46" width="12" height="12" fill="#06b6d4" rx="2"/><text x="253" y="56" fill="#cbd5e1" font-size="12">1º PcD (Paridade Conservadora)</text>',
        '<rect x="465" y="46" width="12" height="12" fill="#a855f7" rx="2"/><text x="483" y="56" fill="#cbd5e1" font-size="12">Top 3 PcD (CR Prioritário)</text>',
        '<rect x="665" y="46" width="12" height="12" fill="#f59e0b" rx="2"/><text x="683" y="56" fill="#cbd5e1" font-size="12">Top 7 Ampla (w=1,0)</text>',
    ]
    for pct in (0, 20, 40, 60, 80, 100):
        x = padL2 + cw2 * (pct / 100)
        lines2.append(f'<line x1="{x:.1f}" y1="{padT2}" x2="{x:.1f}" y2="{padT2+ch2}" stroke="#1e293b" stroke-width="1"/>')
        lines2.append(f'<text x="{x:.1f}" y="{padT2+ch2+22}" fill="#94a3b8" font-size="12" text-anchor="middle">{pct}%</text>')
    row_h = ch2 / len(perfis)
    for idx, p in enumerate(perfis):
        y0 = padT2 + idx * row_h + 10
        b = p["bayesiano"]
        lines2.append(f'<text x="{padL2-12}" y="{y0+28}" fill="#f1f5f9" font-size="12.5" font-weight="600" text-anchor="end">{p["nome"]}</text>')
        bars = [
            (b["P_1o_PcD_Empirico_w1_0"] * 100, "#22c55e"),
            (b["P_1o_PcD_Paridade_w1_0"] * 100, "#06b6d4"),
            (b["P_top3_PcD_Paridade_w1_0"] * 100, "#a855f7"),
            (b["P_top7_Ampla_w1_0"] * 100, "#f59e0b"),
        ]
        for bi, (val, col) in enumerate(bars):
            by = y0 + bi * 13
            bw = max(2.0, cw2 * (val / 100))
            lines2.append(f'<rect x="{padL2}" y="{by:.1f}" width="{bw:.1f}" height="10" fill="{col}" rx="2"/>')
            lines2.append(f'<text x="{padL2+bw+6:.1f}" y="{by+9:.1f}" fill="#e2e8f0" font-size="10.5">{val:.1f}%</text>')
    lines2.append('</svg>')
    with open(os.path.join(GRAFICOS_DIR, "monte_carlo_probabilidades.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines2))

    # 3. metas_especificas_vs_discursiva.svg (Iso-curvas para 1º PcD Empírico, 1º PcD Paridade e Top 7 Ampla no Regime Médio)
    W3, H3 = 920, 500
    padL3, padR3, padT3, padB3 = 76, 48, 66, 66
    cw3, ch3 = W3 - padL3 - padR3, H3 - padT3 - padB3
    e_min, e_max = 28.0, 42.0
    d_min, d_max = 50.0, 85.0
    # Calcula cortes no Regime Médio (30% abstenção, w=1.0, G fixo em 23/25)
    reg_m = [r for r in regimes if r["id"] == "media"][0]
    c30 = reg_m["abstencao_sensibilidade"]["30%"]
    cut_pcd_emp = c30["corte_1o_PcD_Empirico_NF"]["1.0"]["media"]
    cut_pcd_par = c30["corte_1o_PcD_Paridade_NF"]["1.0"]["media"]
    cut_ampla7 = c30["corte_top7_Ampla_NF"]["1.0"]["media"]
    np_g_23 = 50.0 + 10.0 * (23.0 - coh_media["mean_g"]) / coh_media["sd_g"]

    def x_e(e_val: float) -> float:
        return padL3 + cw3 * ((e_val - e_min) / (e_max - e_min))

    def y_d(d_val: float) -> float:
        return padT3 + ch3 * (1.0 - (d_val - d_min) / (d_max - d_min))

    lines3 = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W3} {H3}" font-family="Segoe UI, Arial, sans-serif">',
        f'<rect width="{W3}" height="{H3}" fill="#0f172a" rx="12"/>',
        '<text x="32" y="34" fill="#f8fafc" font-size="17" font-weight="700">Fronteira Específicas × Discursiva (G = 23/25, Regime Médio, Teto Empírico TI = 81 pts)</text>',
    ]
    # Faixa proibida / improvável acima do teto empírico de 81 pts
    y81 = y_d(81.0)
    lines3.append(f'<rect x="{padL3}" y="{padT3}" width="{cw3}" height="{y81-padT3:.1f}" fill="#ef4444" fill-opacity="0.16"/>')
    lines3.append(f'<line x1="{padL3}" y1="{y81:.1f}" x2="{padL3+cw3}" y2="{y81:.1f}" stroke="#ef4444" stroke-width="2" stroke-dasharray="6,4"/>')
    lines3.append(f'<text x="{padL3+10}" y="{y81-6:.1f}" fill="#fca5a5" font-size="11.5" font-weight="600">Teto empírico FCC em TI (D04/2022 = 81,00 pts — acima disto é praticamente inalcançável)</text>')

    for e_tick in range(28, 43, 2):
        x = x_e(e_tick)
        lines3.append(f'<line x1="{x:.1f}" y1="{padT3}" x2="{x:.1f}" y2="{padT3+ch3}" stroke="#1e293b" stroke-width="1"/>')
        lines3.append(f'<text x="{x:.1f}" y="{padT3+ch3+22}" fill="#94a3b8" font-size="12" text-anchor="middle">{e_tick}/45</text>')
    for d_tick in range(50, 86, 5):
        y = y_d(d_tick)
        lines3.append(f'<line x1="{padL3}" y1="{y:.1f}" x2="{padL3+cw3}" y2="{y:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines3.append(f'<text x="{padL3-10}" y="{y+4:.1f}" fill="#94a3b8" font-size="12" text-anchor="end">{d_tick}</text>')

    for label, cut, col in [
        (f"1º PcD Empírico ({cut_pcd_emp:.1f})", cut_pcd_emp, "#22c55e"),
        (f"1º PcD Paridade ({cut_pcd_par:.1f})", cut_pcd_par, "#06b6d4"),
        (f"Top 7 Ampla ({cut_ampla7:.1f})", cut_ampla7, "#f59e0b"),
    ]:
        pts = []
        for step in range(0, 141):
            ev = e_min + (e_max - e_min) * step / 140
            np_e = 2.0 * (50.0 + 10.0 * (ev - coh_media["mean_e"]) / coh_media["sd_e"])
            dv = cut - (np_g_23 + np_e)
            if d_min <= dv <= d_max:
                pts.append(f"{x_e(ev):.1f},{y_d(dv):.1f}")
        if pts:
            lines3.append(f'<polyline fill="none" stroke="{col}" stroke-width="2.6" points="{" ".join(pts)}"/>')
            lx, ly = pts[len(pts) // 2].split(",")
            lines3.append(f'<text x="{float(lx)+6:.1f}" y="{float(ly)-6:.1f}" fill="{col}" font-size="11.5" font-weight="700">{label}</text>')

    # Plota os 5 perfis do candidato
    for p in perfis:
        pe = p["parametros_prova"]["mu_E"]
        pd = p["parametros_prova"]["mu_Disc"]
        cx, cy = x_e(pe), y_d(pd)
        col = "#22c55e" if p["id"] == "D_otimo" else "#f8fafc"
        lines3.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{col}" stroke="#0f172a" stroke-width="2"/>')
        tag = p["nome"].split("—")[0].strip()
        lines3.append(f'<text x="{cx+9:.1f}" y="{cy+4:.1f}" fill="#f8fafc" font-size="11.5" font-weight="700">{tag} ({pe:.1f}q, {pd:.0f}pts)</text>')

    lines3.append(f'<text x="{padL3+cw3/2:.1f}" y="{H3-16}" fill="#cbd5e1" font-size="12.5" text-anchor="middle">Acertos em Conhecimentos Específicos (Peso 2, de 45 questões)</text>')
    lines3.append(f'<text x="20" y="{padT3+ch3/2:.1f}" fill="#cbd5e1" font-size="12.5" text-anchor="middle" transform="rotate(-90 20 {padT3+ch3/2:.1f})">Nota Discursiva — Estudo de Caso TI (0–100)</text>')
    lines3.append('</svg>')
    with open(os.path.join(GRAFICOS_DIR, "metas_especificas_vs_discursiva.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines3))


def main() -> None:
    rng = random.Random(SEED)
    edital_2022 = analyze_edital_2022()
    study = simulate_study_methods()

    regimes_out = []
    cohorts_by_regime = {}
    for cfg in REGIMES_CONFIG:
        reg_sum, coh = simulate_regime(cfg, rng)
        regimes_out.append(reg_sum)
        cohorts_by_regime[cfg["id"]] = coh

    perfis_out = evaluate_profiles(cohorts_by_regime, rng)
    generate_svgs(study, regimes_out, perfis_out, cohorts_by_regime["media"])

    payload = {
        "versao": "V2_Empirica_D04_2022_PcD",
        "gerado_em": datetime.now(timezone.utc).isoformat(),
        "seed": SEED,
        "parametros_edital_2026": {
            "inscritos_totais": INSCRITOS_TOTAIS,
            "inscritos_pcd": INSCRITOS_PCD,
            "vagas_totais": VAGAS_TOTAIS,
            "vagas_ampla": VAGAS_AMPLA,
            "vagas_negros": VAGAS_NEGROS,
            "vagas_pcd": VAGAS_PCD,
            "regra_discursiva_pcd": "Todos os candidatos PcD habilitados na objetiva (S_obj >= 150) têm o Estudo de Caso corrigido.",
            "minimo_discursiva": MIN_DISCURSIVA_2026,
            "corte_discursiva_ampla": CORTE_DISCURSIVA_AMPLA,
        },
        "calibracao_empirica_2022": edital_2022,
        "metodos_estudo": study,
        "regimes": regimes_out,
        "perfis": perfis_out,
    }

    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print("=== RESUMO V2 (CALIBRADO EM D04/2022 + COTA PCD) ===")
    for r in regimes_out:
        c30 = r["abstencao_sensibilidade"]["30%"]
        e = r["estatisticas_realizadas_N100k"]
        print(
            f"[{r['id']}] sigma_E={e['sigma_E']:.2f}, disc_p99.5={e['disc_p99_5_pop']:.1f} | "
            f"1o PcD Emp(w=1)={c30['corte_1o_PcD_Empirico_NF']['1.0']['media']:.2f}, "
            f"1o PcD Par(w=1)={c30['corte_1o_PcD_Paridade_NF']['1.0']['media']:.2f}, "
            f"Top7 Ampla(w=1)={c30['corte_top7_Ampla_NF']['1.0']['media']:.2f} | "
            f"PcD hab medios: emp={c30['pcd_habilitados_medios_empirico']}, par={c30['pcd_habilitados_medios_paridade']}"
        )
    print("--- PERFIS (MÉDIA BAYESIANA) ---")
    for p in perfis_out:
        b = p["bayesiano"]
        print(
            f"{p['nome']}: "
            f"HabObjPcD={b['P_hab_obj_corrige_disc_PcD']*100:.1f}% | "
            f"CR_PcD={b['P_CR_PcD']*100:.1f}% | "
            f"Top3_PcD_Par={b['P_top3_PcD_Paridade_w1_0']*100:.1f}% | "
            f"1o_PcD_Par(w1)={b['P_1o_PcD_Paridade_w1_0']*100:.1f}% | "
            f"1o_PcD_Emp(w1)={b['P_1o_PcD_Empirico_w1_0']*100:.1f}% | "
            f"Top7_Ampla(w1)={b['P_top7_Ampla_w1_0']*100:.1f}%"
        )


if __name__ == "__main__":
    main()
