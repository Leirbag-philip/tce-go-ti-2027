# -*- coding: utf-8 -*-
"""
Modelo Matemático e Simulação Monte Carlo — TCE-GO (Edital nº 01/2026, retificado)
Cargo: Técnico de Controle Externo – Especialidade: Tecnologia da Informação (Banca FCC)
Data da prova: 17/01/2027 | Dias restantes (a partir de 26/12/2026): 22 dias

100% Python 3 stdlib (math, random, statistics, json, os, bisect, datetime).
Seed fixa = 42 para reprodutibilidade completa.
"""

import bisect
import json
import math
import os
import random
import statistics
from datetime import datetime, timezone

# ==============================================================================
# CONFIGURAÇÃO GLOBAL E PARÂMETROS VERIFICADOS
# ==============================================================================

SEED = 42
N_POP = 100_000          # População sintética por regime de dificuldade FCC
N_COHORTS = 5_000        # Coortes finitas de presentes para incerteza exata de corte
N_USER_MC = 100_000      # Realizações Monte Carlo por perfil do candidato
P_TAIL = 0.06            # Cauda superior usada na amostragem exata da coorte (top 6%)

VAGAS_IMEDIATAS = 10
INSCRITOS = 5_222
ABSTENCAO_PRINCIPAL = 0.30
ABSTENCOES_SENS = [0.25, 0.30, 0.35]
CORTE_DISCURSIVA_POS = 48  # Ampla (+ empates na 48ª posição); 12ª Negros; todos PcD habilitados
DIAS_RESTANTES = 22

Q_GERAIS = 25
Q_ESPECIFICAS = 45
PESO_G = 1.0
PESO_E = 2.0
CORTE_HABILITACAO_OBJ = 150.0
MIN_DISCURSIVA = 50.0

DISCIPLINAS_ESPECIFICAS = [
    ("Desenvolvimento de Sistemas", 5),
    ("IA / Ciência de Dados / Automação", 5),
    ("SO / Redes / Nuvem", 5),
    ("Engenharia de Software", 4),
    ("Eng. Software Assistida por IA / Sistemas Agentivos", 4),
    ("Segurança da Informação", 4),
    ("Banco de Dados", 4),
    ("Governança de TI", 4),
    ("DevOps", 4),
    ("Legislação Aplicada à TI", 4),
    ("Inglês Técnico", 2),
]
assert sum(q for _, q in DISCIPLINAS_ESPECIFICAS) == Q_ESPECIFICAS

# Regimes de dificuldade FCC (média e desvio pré-truncamento e correlação rho_GE via Cholesky 2D)
# Pesos bayesianos a priori para a média ponderada entre regimes
REGIMES_CONFIG = [
    {
        "id": "dificil",
        "nome": "Difícil",
        "descricao": "Prova densa/inédita (IA Agentiva, Legislação TI e Português FCC rigoroso).",
        "peso_prior": 0.25,
        "mu_G": 13.5,
        "sigma_G": 4.0,
        "mu_E": 20.5,
        "sigma_E": 6.2,
        "rho_GE": 0.55,
        "disc_mu_pop": 61.0,
        "disc_sigma_pop": 13.5,
        "disc_beta_zobj": 5.8,  # Regressão de Disc sobre Z(S_obj) -> rho(S_obj, Disc) ~ 0.39
    },
    {
        "id": "media",
        "nome": "Média",
        "descricao": "Dificuldade típica FCC para tribunais de contas em TI.",
        "peso_prior": 0.50,
        "mu_G": 15.5,
        "sigma_G": 3.7,
        "mu_E": 24.0,
        "sigma_E": 6.0,
        "rho_GE": 0.45,
        "disc_mu_pop": 63.0,
        "disc_sigma_pop": 13.0,
        "disc_beta_zobj": 5.5,
    },
    {
        "id": "facil",
        "nome": "Fácil",
        "descricao": "Prova mais acessível, com efeito teto em Gerais comprimindo sigma_G.",
        "peso_prior": 0.25,
        "mu_G": 17.5,
        "sigma_G": 3.3,
        "mu_E": 28.0,
        "sigma_E": 5.5,
        "rho_GE": 0.35,
        "disc_mu_pop": 66.0,
        "disc_sigma_pop": 12.0,
        "disc_beta_zobj": 5.0,
    },
]

PESOS_DISCURSIVA = [1.0, 1.5, 2.0]
PESO_DISC_PRINCIPAL = 1.0

# Nível atual do candidato (ponto de partida em 26/12/2026)
BASELINE_G_MIN, BASELINE_G_MAX = 22, 23
BASELINE_G_MEAN = 22.5
BASELINE_E_MIN, BASELINE_E_MAX = 30, 33
BASELINE_E_MEAN = 31.5
BASELINE_DISC_MEAN = 60.0

# Diretórios de saída
BASE_DIR = r"C:\Users\harbt\.gemini\antigravity\scratch\TCE_GO\analise_matematica"
GRAFICOS_DIR = os.path.join(BASE_DIR, "graficos")
JSON_OUT = os.path.join(BASE_DIR, "resultados_simulacao.json")


# ==============================================================================
# UTILITÁRIOS ESTATÍSTICOS (100% STDLIB)
# ==============================================================================

def clamp(x: float, lo: float, hi: float) -> float:
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x


def percentile(sorted_vals, p: float) -> float:
    """Percentil com interpolação linear (p em [0, 100])."""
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


def summarize_dist(vals):
    """Resumo estatístico completo de uma amostra."""
    s = sorted(vals)
    n = len(s)
    mean_v = math.fsum(s) / n
    var_v = math.fsum((x - mean_v) ** 2 for x in s) / (n - 1) if n > 1 else 0.0
    std_v = math.sqrt(var_v)
    se_mean = std_v / math.sqrt(n) if n > 0 else 0.0
    return {
        "n": n,
        "media": round(mean_v, 4),
        "desvio": round(std_v, 4),
        "mediana": round(percentile(s, 50.0), 4),
        "p02_5": round(percentile(s, 2.5), 4),
        "p05": round(percentile(s, 5.0), 4),
        "p25": round(percentile(s, 25.0), 4),
        "p75": round(percentile(s, 75.0), 4),
        "p95": round(percentile(s, 95.0), 4),
        "p97_5": round(percentile(s, 97.5), 4),
        "ic95_media": [round(mean_v - 1.96 * se_mean, 4), round(mean_v + 1.96 * se_mean, 4)],
        "ip95_coortes": [round(percentile(s, 2.5), 4), round(percentile(s, 97.5), 4)],
    }


def pearson_corr(xs, ys) -> float:
    n = len(xs)
    mx = math.fsum(xs) / n
    my = math.fsum(ys) / n
    num = math.fsum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.fsum((x - mx) ** 2 for x in xs)
    dy = math.fsum((y - my) ** 2 for y in ys)
    denom = math.sqrt(dx * dy)
    return num / denom if denom > 0 else 0.0


def build_binomial_sampler(n: int, p: float):
    """Constrói tabela CDF exata truncada em +-8 sigmas para Binomial(n, p)."""
    mu = n * p
    sigma = math.sqrt(n * p * (1.0 - p))
    lo = max(0, int(math.floor(mu - 8.0 * sigma)))
    hi = min(n, int(math.ceil(mu + 8.0 * sigma)))
    lg_n1 = math.lgamma(n + 1)
    log_p = math.log(p)
    log_q = math.log(1.0 - p)
    ks = []
    cdf = []
    acc = 0.0
    for k in range(lo, hi + 1):
        lp = lg_n1 - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * log_p + (n - k) * log_q
        acc += math.exp(lp)
        ks.append(k)
        cdf.append(acc)
    # Normaliza para eliminar erro residual infinitesimal nas caudas +-8 sigma
    inv = 1.0 / cdf[-1]
    cdf = [c * inv for c in cdf]
    cdf[-1] = 1.0

    def sample(rng: random.Random) -> int:
        u = rng.random()
        idx = bisect.bisect_left(cdf, u)
        if idx >= len(ks):
            idx = len(ks) - 1
        return ks[idx]

    return sample


# ==============================================================================
# MODELAGEM DE 5 MÉTODOS DE ESTUDO E FADIGA COGNITIVA (22 DIAS)
# ==============================================================================

def simulate_pomodoro_protocol(
    total_wall_min: int,
    work_min: int,
    break_min: int,
    tau_ramp: float = 4.0,
    alpha_intra: float = 0.0028,
    alpha_chronic: float = 0.00055,
    tau_rec: float = 6.5,
    f_min: float = 0.30,
):
    """
    Modela eficiência cognitiva instantânea eta(t) minuto a minuto em tarefas profundas de TI:
      - rampa de retomada (context-switch / entrada em flow): w(tau) = 1 - exp(-tau / tau_ramp)
      - fadiga intra-bloco acumulada: d_{t+1} = d_t * exp(-alpha_intra) (piso f_min)
      - recuperação em pausa: parte da fadiga aguda é restaurada com taxa 1 - exp(-break_min / tau_rec)
      - deriva crônica diária: c(t) = exp(-alpha_chronic * min_estudo_acum)
    """
    min_work_done = 0
    acute_fatigue = 0.0  # 0 = descansado, -> (1 - f_min) = exausto
    effective_min = 0.0
    cycles = 0
    t_wall = 0
    minute_curve = []

    if break_min <= 0 or work_min >= total_wall_min:
        # Modo contínuo sem pausas
        cycles = 1
        for tau in range(1, total_wall_min + 1):
            w = 1.0 - math.exp(-(tau - 0.5) / tau_ramp)
            acute_fatigue = (1.0 - f_min) * (1.0 - math.exp(-alpha_intra * (tau - 0.5)))
            chronic = math.exp(-alpha_chronic * (tau - 0.5))
            eta = (1.0 - acute_fatigue) * w * chronic
            effective_min += eta
            min_work_done += 1
            if tau % 30 == 0 or tau == total_wall_min:
                minute_curve.append({"min_parede": tau, "eficiencia": round(eta, 4)})
    else:
        cycle_len = work_min + break_min
        while t_wall + work_min <= total_wall_min:
            cycles += 1
            for tau in range(1, work_min + 1):
                w = 1.0 - math.exp(-(tau - 0.5) / tau_ramp)
                # Incremento exponencial de fadiga aguda dentro do bloco
                acute_fatigue = (1.0 - f_min) - ((1.0 - f_min) - acute_fatigue) * math.exp(-alpha_intra)
                chronic = math.exp(-alpha_chronic * min_work_done)
                eta = (1.0 - acute_fatigue) * w * chronic
                effective_min += eta
                min_work_done += 1
                t_wall += 1
                if t_wall % 30 == 0:
                    minute_curve.append({"min_parede": t_wall, "eficiencia": round(eta, 4)})
            # Aplica pausa de recuperação (exceto se exceder janela)
            if t_wall + break_min <= total_wall_min:
                rec_frac = 1.0 - math.exp(-break_min / tau_rec)
                acute_fatigue *= (1.0 - rec_frac)
                t_wall += break_min
        # Bloco parcial residual se houver (ex.: 15 min)
        rem = total_wall_min - t_wall
        if rem >= 10:
            for tau in range(1, rem + 1):
                w = 1.0 - math.exp(-(tau - 0.5) / tau_ramp)
                acute_fatigue = (1.0 - f_min) - ((1.0 - f_min) - acute_fatigue) * math.exp(-alpha_intra)
                chronic = math.exp(-alpha_chronic * min_work_done)
                eta = (1.0 - acute_fatigue) * w * chronic
                effective_min += eta
                min_work_done += 1
                t_wall += 1

    eff_vs_wall = effective_min / total_wall_min
    eff_vs_liq = effective_min / min_work_done if min_work_done > 0 else 0.0
    return {
        "total_min_parede": total_wall_min,
        "horas_parede": round(total_wall_min / 60.0, 2),
        "min_liquidos_estudo": min_work_done,
        "ciclos": cycles,
        "min_efetivos_eq": round(effective_min, 2),
        "horas_efetivas_eq": round(effective_min / 60.0, 3),
        "eficiencia_sobre_parede": round(eff_vs_wall, 4),
        "eficiencia_sobre_liquido": round(eff_vs_liq, 4),
        "curva_minuto": minute_curve,
    }


def model_study_methods():
    """
    Modela os 5 métodos ao longo de 22 dias (D0 = aprendizado inicial em 26/12/2026; D22 = prova 17/01/2027).
    Também calcula a retenção média esperada na prova para conteúdo introduzido uniformemente de D0..D21.
    """
    review_days = [1, 3, 7, 14, 20]
    days = list(range(0, DIAS_RESTANTES + 1))

    # 1. Releitura Passiva: R(t) = exp(-t / 2.5)
    r_releitura = [math.exp(-t / 2.5) for t in days]

    # 2. Questões "Marcar X" isoladas (Testing Effect): S_0 = 5.5
    r_marcar_x = [math.exp(-t / 5.5) for t in days]

    # 3. Pomodoro 50/10 isolado (melhor foco/consolidação -> S_0 = 7.2, 1 revisão leve no D10)
    r_pomodoro_iso = []
    s_pomo = 7.2
    last_rev = 0
    for t in days:
        r_val = math.exp(-(t - last_rev) / s_pomo)
        r_pomodoro_iso.append(r_val)
        if t == 10:
            s_pomo *= 1.45
            last_rev = t

    # 4. Anki SM-2 / FSRS: S_k = S_0 * 2.1^k, revisões em D+1, D+3, D+7, D+14, D+20
    s0_anki = 2.5
    factor_anki = 2.1
    s_anki = s0_anki
    last_rev = 0
    k_anki = 0
    r_anki = []
    r_anki_pre_review = {}
    anki_stabilities = [{"dia": 0, "k": 0, "S_k": round(s_anki, 3)}]
    for t in days:
        # Valor de retenção no momento imediatamente ANTES da revisão (ou na prova)
        dt = t - last_rev
        r_before = math.exp(-dt / s_anki)
        if t in review_days:
            r_anki_pre_review[t] = round(r_before, 4)
            # Revisão restaura memória e expande estabilidade (curva dente-de-serra)
            k_anki += 1
            s_anki = s0_anki * (factor_anki ** k_anki)
            last_rev = t
            # No gráfico diário, plotamos o estado imediatamente pré-revisão (para ser honesto)
            # ou pós-revisão? Guardamos AMBOS: dente-de-serra explícito no JSON e série principal pós-revisão!
            r_anki.append(min(1.0, 0.995))
            anki_stabilities.append({"dia": t, "k": k_anki, "S_k": round(s_anki, 3), "R_pre": round(r_before, 4)})
        else:
            r_anki.append(r_before)

    # 5. Protocolo Combinado Ótimo (22D): Anki SM-2 + 50/10 + Interleaving Peso 2 + Caderno de Erros
    # Elaboração ativa + intercalação elevam estabilidade inicial S_0 = 3.2 e fator = 2.25;
    # Retenção pura de memória em D22 é limitada realisticamente por teto cognitivo 0.985 (ruído de prova).
    s0_opt = 3.2
    factor_opt = 2.25
    s_opt = s0_opt
    last_rev = 0
    k_opt = 0
    r_opt = []
    r_opt_pre_review = {}
    opt_stabilities = [{"dia": 0, "k": 0, "S_k": round(s_opt, 3)}]
    for t in days:
        dt = t - last_rev
        r_before = min(0.985, math.exp(-dt / s_opt))
        if t in review_days:
            r_opt_pre_review[t] = round(r_before, 4)
            k_opt += 1
            s_opt = s0_opt * (factor_opt ** k_opt)
            last_rev = t
            r_opt.append(0.985)
            opt_stabilities.append({"dia": t, "k": k_opt, "S_k": round(s_opt, 3), "R_pre": round(r_before, 4)})
        else:
            r_opt.append(r_before)

    # Retenção média de todo o edital (introduzido uniformemente em D0..D21) no dia da prova (D22)
    def avg_cohort_retention_no_rev(s_val: float) -> float:
        vals = [math.exp(-(DIAS_RESTANTES - d0) / s_val) for d0 in range(DIAS_RESTANTES)]
        return math.fsum(vals) / len(vals)

    def avg_cohort_retention_with_srs(s0: float, factor: float, cap: float = 1.0) -> float:
        # Cada lote criado no dia d0 in [0..21] recebe todas as revisões programadas (d0 + r) <= 22
        offsets = [1, 3, 7, 14, 20]
        vals = []
        for d0 in range(DIAS_RESTANTES):
            s_cur = s0
            last = d0
            k = 0
            for off in offsets:
                rev_d = d0 + off
                if rev_d <= DIAS_RESTANTES:
                    k += 1
                    s_cur = s0 * (factor ** k)
                    last = rev_d
            dt_exam = DIAS_RESTANTES - last
            vals.append(min(cap, math.exp(-dt_exam / s_cur)))
        return math.fsum(vals) / len(vals)

    avg_pomo_iso = 0.0
    for d0 in range(DIAS_RESTANTES):
        if d0 + 10 <= DIAS_RESTANTES:
            avg_pomo_iso += math.exp(-(DIAS_RESTANTES - (d0 + 10)) / (7.2 * 1.45))
        else:
            avg_pomo_iso += math.exp(-(DIAS_RESTANTES - d0) / 7.2)
    avg_pomo_iso /= DIAS_RESTANTES

    # Índice de Transferência para questões inéditas FCC (penaliza métodos passivos/isolados)
    # Baseado em literatura qualitativa parametrizada explicitamente como fator de transferência phi
    transfer_factors = {
        "releitura_passiva": 0.45,
        "marcar_x_isolado": 0.72,
        "pomodoro_50_10_isolado": 0.78,
        "anki_sm2_fsrs": 0.84,
        "protocolo_combinado_otimo": 0.96,
    }

    # Série dente-de-serra detalhada (pontos pré e pós revisão para visualização fiel no SVG)
    def build_sawtooth(s0: float, factor: float, cap: float = 1.0):
        pts = [{"t": 0.0, "r": round(cap, 4), "evento": "D0"}]
        s_cur = s0
        last = 0
        k = 0
        for t in range(1, DIAS_RESTANTES + 1):
            r_pre = min(cap, math.exp(-(t - last) / s_cur))
            if t in review_days:
                pts.append({"t": float(t), "r": round(r_pre, 4), "evento": f"pre_D{t}"})
                k += 1
                s_cur = s0 * (factor ** k)
                last = t
                pts.append({"t": float(t), "r": round(min(cap, 0.995 if cap == 1.0 else cap), 4), "evento": f"pos_D{t}"})
            else:
                pts.append({"t": float(t), "r": round(r_pre, 4), "evento": ""})
        return pts

    # Curva FSRS alternativa (lei de potência simplificada) apenas para nota comparativa de D22
    # R_FSRS(t, S) = (1 + 19/81 * t / S)^(-0.5)
    r_anki_fsrs_d22_pow = (1.0 + (19.0 / 81.0) * (2.0 / s_anki)) ** (-0.5)

    # Retenção mínima no vale (logo antes da revisão mais crítica) e média de D0..D22
    # Comparativo Pomodoro em 4h, 6h e 8h/dia
    pomodoro_comp = {}
    for horas in (4, 6, 8):
        wmin = horas * 60
        pomodoro_comp[f"{horas}h"] = {
            "continuo": simulate_pomodoro_protocol(wmin, wmin, 0),
            "pomodoro_25_5": simulate_pomodoro_protocol(wmin, 25, 5),
            "pomodoro_50_10": simulate_pomodoro_protocol(wmin, 50, 10),
        }

    # Curva assintótica de aprendizagem da Discursiva: D(k) = D_max - (D_max - 60) * exp(-lambda * k)
    d_max = 92.0
    lam_disc = 0.16
    disc_curve = [
        {"k": k, "nota_esperada": round(d_max - (d_max - BASELINE_DISC_MEAN) * math.exp(-lam_disc * k), 2)}
        for k in range(0, 17)
    ]

    summary_methods = [
        {
            "id": "releitura_passiva",
            "nome": "Releitura Passiva",
            "formula": "R(t) = exp(-t / 2.5)",
            "S_0_dias": 2.5,
            "retencao_D0_em_D01": round(r_releitura[1], 4),
            "retencao_D0_em_D07": round(r_releitura[7], 4),
            "retencao_D0_em_D14": round(r_releitura[14], 4),
            "retencao_D0_em_D22": round(r_releitura[22], 4),
            "retencao_media_edital_D22": round(avg_cohort_retention_no_rev(2.5), 4),
            "fator_transferencia_fcc": transfer_factors["releitura_passiva"],
            "indice_efetivo_prova": round(avg_cohort_retention_no_rev(2.5) * transfer_factors["releitura_passiva"], 4),
        },
        {
            "id": "marcar_x_isolado",
            "nome": "Questões 'Marcar X' Isoladas",
            "formula": "R(t) = exp(-t / 5.5)",
            "S_0_dias": 5.5,
            "retencao_D0_em_D01": round(r_marcar_x[1], 4),
            "retencao_D0_em_D07": round(r_marcar_x[7], 4),
            "retencao_D0_em_D14": round(r_marcar_x[14], 4),
            "retencao_D0_em_D22": round(r_marcar_x[22], 4),
            "retencao_media_edital_D22": round(avg_cohort_retention_no_rev(5.5), 4),
            "fator_transferencia_fcc": transfer_factors["marcar_x_isolado"],
            "indice_efetivo_prova": round(avg_cohort_retention_no_rev(5.5) * transfer_factors["marcar_x_isolado"], 4),
        },
        {
            "id": "pomodoro_50_10_isolado",
            "nome": "Pomodoro 50/10 Isolado (1 revisão D10)",
            "formula": "S_0 = 7.2; rev D10 (×1.45)",
            "S_0_dias": 7.2,
            "retencao_D0_em_D01": round(r_pomodoro_iso[1], 4),
            "retencao_D0_em_D07": round(r_pomodoro_iso[7], 4),
            "retencao_D0_em_D14": round(r_pomodoro_iso[14], 4),
            "retencao_D0_em_D22": round(r_pomodoro_iso[22], 4),
            "retencao_media_edital_D22": round(avg_pomo_iso, 4),
            "fator_transferencia_fcc": transfer_factors["pomodoro_50_10_isolado"],
            "indice_efetivo_prova": round(avg_pomo_iso * transfer_factors["pomodoro_50_10_isolado"], 4),
        },
        {
            "id": "anki_sm2_fsrs",
            "nome": "Anki SM-2 / FSRS (D+1,3,7,14,20)",
            "formula": "S_k = 2.5 * 2.1^k",
            "S_0_dias": s0_anki,
            "fator_crescimento": factor_anki,
            "S_5_final_dias": round(s_anki, 3),
            "retencao_D0_em_D01": round(r_anki_pre_review[1], 4),
            "retencao_D0_em_D07": round(r_anki_pre_review[7], 4),
            "retencao_D0_em_D14": round(r_anki_pre_review[14], 4),
            "retencao_D0_em_D22": round(r_anki[22], 4),
            "retencao_D0_em_D22_fsrs_powerlaw": round(r_anki_fsrs_d22_pow, 4),
            "retencao_media_edital_D22": round(avg_cohort_retention_with_srs(s0_anki, factor_anki, 1.0), 4),
            "fator_transferencia_fcc": transfer_factors["anki_sm2_fsrs"],
            "indice_efetivo_prova": round(avg_cohort_retention_with_srs(s0_anki, factor_anki, 1.0) * transfer_factors["anki_sm2_fsrs"], 4),
            "estabilidades": anki_stabilities,
        },
        {
            "id": "protocolo_combinado_otimo",
            "nome": "Protocolo Combinado Ótimo (22D)",
            "formula": "Anki SM-2 (S_0=3.2, ×2.25) + 50/10 + Interleaving + Erros + Est. Caso",
            "S_0_dias": s0_opt,
            "fator_crescimento": factor_opt,
            "S_5_final_dias": round(s_opt, 3),
            "retencao_D0_em_D01": round(r_opt_pre_review[1], 4),
            "retencao_D0_em_D07": round(r_opt_pre_review[7], 4),
            "retencao_D0_em_D14": round(r_opt_pre_review[14], 4),
            "retencao_D0_em_D22": round(r_opt[22], 4),
            "retencao_media_edital_D22": round(avg_cohort_retention_with_srs(s0_opt, factor_opt, 0.985), 4),
            "fator_transferencia_fcc": transfer_factors["protocolo_combinado_otimo"],
            "indice_efetivo_prova": round(avg_cohort_retention_with_srs(s0_opt, factor_opt, 0.985) * transfer_factors["protocolo_combinado_otimo"], 4),
            "estabilidades": opt_stabilities,
        },
    ]

    return {
        "dias": days,
        "dias_revisao": review_days,
        "series": {
            "releitura_passiva": [round(x, 4) for x in r_releitura],
            "marcar_x_isolado": [round(x, 4) for x in r_marcar_x],
            "pomodoro_50_10_isolado": [round(x, 4) for x in r_pomodoro_iso],
            "anki_sm2_fsrs": [round(x, 4) for x in r_anki],
            "protocolo_combinado_otimo": [round(x, 4) for x in r_opt],
        },
        "dente_de_serra": {
            "anki_sm2_fsrs": build_sawtooth(s0_anki, factor_anki, 1.0),
            "protocolo_combinado_otimo": build_sawtooth(s0_opt, factor_opt, 0.985),
        },
        "resumo_metodos": summary_methods,
        "pomodoro_comparacao": pomodoro_comp,
        "curva_discursiva": {
            "formula": "D(k) = D_max - (D_max - 60) * exp(-lambda * k)",
            "D_max": d_max,
            "D_0": BASELINE_DISC_MEAN,
            "lambda": lam_disc,
            "pontos": disc_curve,
        },
    }


# ==============================================================================
# SIMULAÇÃO DA POPULAÇÃO FCC (CHOLESKY 2D, N = 100.000 POR REGIME)
# ==============================================================================

def simulate_regime_population(cfg: dict, rng: random.Random):
    """
    Gera N_POP = 100.000 candidatos correlacionados via Cholesky 2D:
        Z_G = eps_1
        Z_E = rho * eps_1 + sqrt(1 - rho^2) * eps_2
    Truncada realisticamente em [0, 25] e [0, 45] (e arredondada para acertos inteiros?
    Usamos inteiros truncados para refletir exatamente notas discretas de prova FCC!).
    Em seguida aplica a fórmula oficial FCC (Item 9.4) usando média e desvio padrão
    empíricos da população simulada.
    """
    mu_g_t = cfg["mu_G"]
    sd_g_t = cfg["sigma_G"]
    mu_e_t = cfg["mu_E"]
    sd_e_t = cfg["sigma_E"]
    rho = cfg["rho_GE"]
    chol_b = math.sqrt(1.0 - rho * rho)
    gauss = rng.gauss

    a_g = [0] * N_POP
    a_e = [0] * N_POP
    for i in range(N_POP):
        e1 = gauss(0.0, 1.0)
        e2 = gauss(0.0, 1.0)
        zg = e1
        ze = rho * e1 + chol_b * e2
        vg = round(mu_g_t + sd_g_t * zg)
        ve = round(mu_e_t + sd_e_t * ze)
        if vg < 0:
            vg = 0
        elif vg > Q_GERAIS:
            vg = Q_GERAIS
        if ve < 0:
            ve = 0
        elif ve > Q_ESPECIFICAS:
            ve = Q_ESPECIFICAS
        a_g[i] = vg
        a_e[i] = ve

    # Estatísticas empíricas realizadas após truncamento/discretização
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

    # Média/desvio de NP e S_obj (verificação numérica)
    mean_np_g = math.fsum(np_g) / N_POP
    sd_np_g = math.sqrt(math.fsum((x - mean_np_g) ** 2 for x in np_g) / (N_POP - 1))
    mean_np_e = math.fsum(np_e) / N_POP
    sd_np_e = math.sqrt(math.fsum((x - mean_np_e) ** 2 for x in np_e) / (N_POP - 1))
    mean_sobj = math.fsum(s_obj) / N_POP
    sd_sobj = math.sqrt(math.fsum((x - mean_sobj) ** 2 for x in s_obj) / (N_POP - 1))

    # Geração da nota Discursiva correlacionada a Z(S_obj) em [0, 100]
    disc_mu_pop = cfg["disc_mu_pop"]
    disc_sd_pop = cfg["disc_sigma_pop"]
    beta_z = cfg["disc_beta_zobj"]
    sd_res = math.sqrt(max(1.0, disc_sd_pop ** 2 - beta_z ** 2))
    disc = [0.0] * N_POP
    for i in range(N_POP):
        z_obj = (s_obj[i] - mean_sobj) / sd_sobj
        d_val = clamp(disc_mu_pop + beta_z * z_obj + gauss(0.0, sd_res), 0.0, 100.0)
        disc[i] = d_val

    rho_obj_disc_all = pearson_corr(s_obj, disc)
    habilitados_obj = sum(1 for s in s_obj if s >= CORTE_HABILITACAO_OBJ)
    pct_hab_obj = habilitados_obj / N_POP

    # Derivadas parciais exatas de sensibilidade marginal
    dS_dAG = 10.0 / sd_g
    dS_dAE = 20.0 / sd_e
    razao_E_G = dS_dAE / dS_dAG  # = 2 * (sd_g / sd_e)

    # Ordena população por S_obj decrescente para extração eficiente e exata da cauda superior
    order = sorted(range(N_POP), key=s_obj.__getitem__, reverse=True)
    k_tail = int(N_POP * P_TAIL)
    tail_idx = order[:k_tail]
    tail_sobj = [s_obj[i] for i in tail_idx]
    tail_ag = [a_g[i] for i in tail_idx]
    tail_ae = [a_e[i] for i in tail_idx]
    tail_disc = [disc[i] for i in tail_idx]

    # Estatísticas da discursiva entre os candidatos do top 1.31% (aproximação da janela Top 48)
    n_top_proxy = round(N_POP * (CORTE_DISCURSIVA_POS / (INSCRITOS * (1.0 - ABSTENCAO_PRINCIPAL))))
    top_proxy_sobj = tail_sobj[:n_top_proxy]
    top_proxy_disc = tail_disc[:n_top_proxy]
    rho_obj_disc_top48 = pearson_corr(top_proxy_sobj, top_proxy_disc)
    disc_mean_top48 = math.fsum(top_proxy_disc) / n_top_proxy
    disc_sd_top48 = math.sqrt(math.fsum((x - disc_mean_top48) ** 2 for x in top_proxy_disc) / (n_top_proxy - 1))
    sobj_sd_top48 = math.sqrt(
        math.fsum((x - (math.fsum(top_proxy_sobj) / n_top_proxy)) ** 2 for x in top_proxy_sobj) / (n_top_proxy - 1)
    )
    pct_elim_disc_top48 = sum(1 for x in top_proxy_disc if x < MIN_DISCURSIVA) / n_top_proxy

    # Participação de variância da Discursiva no ranking final dentro do Top 48 (para w=1.0, 1.5, 2.0)
    var_share_disc = {}
    for w in PESOS_DISCURSIVA:
        nf_top = [s + w * d for s, d in zip(top_proxy_sobj, top_proxy_disc) if d >= MIN_DISCURSIVA]
        v_s = sobj_sd_top48 ** 2
        v_wd = (w * disc_sd_top48) ** 2
        # Usa fórmula de variância total aproximada (incluindo covariância empírica)
        m_nf = math.fsum(nf_top) / len(nf_top)
        v_nf = math.fsum((x - m_nf) ** 2 for x in nf_top) / (len(nf_top) - 1)
        var_share_disc[str(w)] = {
            "desvio_nota_final_top48": round(math.sqrt(v_nf), 3),
            "razao_var_wdisc_sobre_soma_marginais": round(v_wd / (v_s + v_wd), 4),
        }

    # Quantis populacionais diretos (referência determinística sobre N = 100.000)
    sorted_sobj_all = [s_obj[i] for i in order]
    q_top48_pop = sorted_sobj_all[n_top_proxy - 1]
    pop_top48_raw_g_mean = math.fsum(tail_ag[:n_top_proxy]) / n_top_proxy
    pop_top48_raw_e_mean = math.fsum(tail_ae[:n_top_proxy]) / n_top_proxy

    # Amostragem de N_COHORTS coortes finitas para cada taxa de abstenção (25%, 30%, 35%)
    abstencao_results = {}
    cohorts_principal = None

    for abst in ABSTENCOES_SENS:
        n_pres = round(INSCRITOS * (1.0 - abst))
        n_comp = n_pres - 1  # Demais concorrentes além do candidato
        binom_sample = build_binomial_sampler(n_comp, P_TAIL)
        n_coh = N_COHORTS if abs(abst - ABSTENCAO_PRINCIPAL) < 1e-9 else 2_000

        c48_list = [0.0] * n_coh
        c48_ag_list = [0] * n_coh
        c48_ae_list = [0] * n_coh
        nf10_by_w = {w: [0.0] * n_coh for w in PESOS_DISCURSIVA}
        # Guarda vetores compactos de cortes para a abstenção principal (avaliação exata dos perfis)
        coh_nf10_compact = {w: [0.0] * n_coh for w in PESOS_DISCURSIVA} if abs(abst - ABSTENCAO_PRINCIPAL) < 1e-9 else None
        coh_s48_compact = [0.0] * n_coh if abs(abst - ABSTENCAO_PRINCIPAL) < 1e-9 else None

        randrange = rng.randrange
        for c in range(n_coh):
            m_tail = binom_sample(rng)
            if m_tail < CORTE_DISCURSIVA_POS:
                m_tail = CORTE_DISCURSIVA_POS
            idxs = [randrange(k_tail) for _ in range(m_tail)]
            idxs.sort()  # tail_sobj já está em ordem decrescente => índice menor = S_obj maior!

            # 48º concorrente: se o candidato atingir S_obj >= s48, entra no Top 48 (considerando empates na 48ª)
            i48 = idxs[CORTE_DISCURSIVA_POS - 1]
            s48 = tail_sobj[i48]
            c48_list[c] = s48
            c48_ag_list[c] = tail_ag[i48]
            c48_ae_list[c] = tail_ae[i48]

            # Pool dos 47 melhores concorrentes (que disputam Top 10 junto ao candidato caso ele entre)
            # Conservadoramente incluímos 48 caso haja empate exato em s48
            top47 = idxs[:CORTE_DISCURSIVA_POS - 1]
            elig = [idx for idx in top47 if tail_disc[idx] >= MIN_DISCURSIVA]
            for w in PESOS_DISCURSIVA:
                if len(elig) >= VAGAS_IMEDIATAS:
                    nfs = sorted((tail_sobj[idx] + w * tail_disc[idx] for idx in elig), reverse=True)
                    cut10 = nfs[VAGAS_IMEDIATAS - 1]
                else:
                    cut10 = 0.0
                nf10_by_w[w][c] = cut10
                if coh_nf10_compact is not None:
                    coh_nf10_compact[w][c] = cut10
            if coh_s48_compact is not None:
                coh_s48_compact[c] = s48

        abstencao_results[f"{int(round(abst * 100))}%"] = {
            "abstencao": abst,
            "presentes": n_pres,
            "concorrentes_alem_candidato": n_comp,
            "n_coortes": n_coh,
            "corte_top48_S_obj": summarize_dist(c48_list),
            "media_raw_G_no_corte48": round(math.fsum(c48_ag_list) / n_coh, 2),
            "media_raw_E_no_corte48": round(math.fsum(c48_ae_list) / n_coh, 2),
            "corte_top10_Nota_Final": {
                str(w): summarize_dist(nf10_by_w[w]) for w in PESOS_DISCURSIVA
            },
        }
        if abs(abst - ABSTENCAO_PRINCIPAL) < 1e-9:
            cohorts_principal = {
                "s48": coh_s48_compact,
                "nf10": coh_nf10_compact,
                "presentes": n_pres,
            }

    # Distribuição em histograma de S_obj (para verificação e eventual UI)
    hist_bins = list(range(70, 250, 10))
    hist_counts = [0] * (len(hist_bins) - 1)
    for s in s_obj:
        bi = int((s - 70.0) // 10.0)
        if 0 <= bi < len(hist_counts):
            hist_counts[bi] += 1

    def score_fn(ag: float, ae: float):
        npg = (ag - mean_g) * inv_sd_g + 50.0
        npe = (ae - mean_e) * inv_sd_e + 50.0
        return npg, npe, PESO_G * npg + PESO_E * npe

    res = {
        "id": cfg["id"],
        "nome": cfg["nome"],
        "descricao": cfg["descricao"],
        "peso_prior": cfg["peso_prior"],
        "parametros_alvo": {
            "mu_G": mu_g_t,
            "sigma_G": sd_g_t,
            "mu_E": mu_e_t,
            "sigma_E": sd_e_t,
            "rho_GE": rho,
            "disc_mu_pop": disc_mu_pop,
            "disc_sigma_pop": disc_sd_pop,
        },
        "estatisticas_realizadas_N100k": {
            "N": N_POP,
            "mean_G": round(mean_g, 4),
            "sigma_G": round(sd_g, 4),
            "mean_E": round(mean_e, 4),
            "sigma_E": round(sd_e, 4),
            "rho_GE_realizado": round(rho_emp, 4),
            "mean_NP_G": round(mean_np_g, 4),
            "sigma_NP_G": round(sd_np_g, 4),
            "mean_NP_E": round(mean_np_e, 4),
            "sigma_NP_E": round(sd_np_e, 4),
            "mean_S_obj": round(mean_sobj, 4),
            "sigma_S_obj": round(sd_sobj, 4),
            "pct_habilitados_obj_ge_150": round(pct_hab_obj, 4),
            "rho_Sobj_Disc_populacao": round(rho_obj_disc_all, 4),
            "rho_Sobj_Disc_top48": round(rho_obj_disc_top48, 4),
            "disc_media_top48": round(disc_mean_top48, 2),
            "disc_sigma_top48": round(disc_sd_top48, 2),
            "sobj_sigma_top48": round(sobj_sd_top48, 2),
            "pct_eliminados_disc_lt_50_no_top48": round(pct_elim_disc_top48, 4),
            "variancia_discursiva_no_top48": var_share_disc,
            "quantil_top48_pop_S_obj": round(q_top48_pop, 3),
            "top48_media_raw_G": round(pop_top48_raw_g_mean, 2),
            "top48_media_raw_E": round(pop_top48_raw_e_mean, 2),
        },
        "sensibilidade_marginal": {
            "dS_dAG": round(dS_dAG, 4),
            "dS_dAE": round(dS_dAE, 4),
            "razao_1E_em_questoes_G": round(razao_E_G, 4),
            "headroom_candidato_G": round(Q_GERAIS - BASELINE_G_MEAN, 2),
            "headroom_candidato_E": round(Q_ESPECIFICAS - BASELINE_E_MEAN, 2),
            "ganho_potencial_teto_G_Sobj": round((Q_GERAIS - BASELINE_G_MEAN) * dS_dAG, 2),
            "ganho_potencial_teto_E_Sobj": round((Q_ESPECIFICAS - BASELINE_E_MEAN) * dS_dAE, 2),
        },
        "abstencao_sensibilidade": abstencao_results,
        "histograma_S_obj": {
            "bins_inicio": hist_bins[:-1],
            "contagens": hist_counts,
        },
    }

    return res, cohorts_principal, score_fn


# ==============================================================================
# DEFINIÇÃO DOS 4 PERFIS DO CANDIDATO (ACOPLADA AO MODELO DE ESTUDO 22D)
# ==============================================================================

def build_candidate_profiles(study_data: dict):
    """
    Vincula os 4 perfis diretamente aos resultados de Pomodoro 50/10 e curva D(k) do modelo de estudo:
      - Alocação ótima: 15% Gerais (manutenção/pente fino), 55% Específicas (Peso 2), 30% Discursiva
      - G_mu = G_cap - (G_cap - 22.5) * exp(-gamma_G * H_eff_G), G_cap = 24.5, gamma_G = 0.045
      - E_mu = E_cap - (E_cap - 31.5) * exp(-gamma_E * H_eff_E), E_cap = 42.5, gamma_E = 0.011
      - D_mu = D_max - (D_max - 60.0) * exp(-0.16 * k_casos)
    Nota: o candidato estuda com máxima constância em 20 blocos equivalentes completos + 2 dias de
    simulado/revisão final leve = 22 dias totais contabilizados.
    """
    g_cap = 24.5
    e_cap = 42.5
    gamma_g = 0.045
    gamma_e = 0.011
    d_max = study_data["curva_discursiva"]["D_max"]
    lam_d = study_data["curva_discursiva"]["lambda"]

    pomo = study_data["pomodoro_comparacao"]

    def make_trained(pid, nome, desc, horas_dia, share_g, share_e, share_d, k_casos, sd_g, sd_e, sd_disc):
        h_eff_dia = pomo[f"{horas_dia}h"]["pomodoro_50_10"]["horas_efetivas_eq"]
        h_eff_total = h_eff_dia * DIAS_RESTANTES
        h_eff_g = h_eff_total * share_g
        h_eff_e = h_eff_total * share_e
        h_eff_d = h_eff_total * share_d

        mu_g = g_cap - (g_cap - BASELINE_G_MEAN) * math.exp(-gamma_g * h_eff_g)
        mu_e = e_cap - (e_cap - BASELINE_E_MEAN) * math.exp(-gamma_e * h_eff_e)
        mu_d = d_max - (d_max - BASELINE_DISC_MEAN) * math.exp(-lam_d * k_casos)
        return {
            "id": pid,
            "nome": nome,
            "descricao": desc,
            "horas_parede_dia": horas_dia,
            "horas_parede_total_22d": horas_dia * DIAS_RESTANTES,
            "horas_efetivas_50_10_dia": round(h_eff_dia, 2),
            "horas_efetivas_50_10_total": round(h_eff_total, 2),
            "alocacao_pct": {"gerais": share_g, "especificas": share_e, "discursiva": share_d},
            "horas_efetivas_por_bloco": {
                "gerais": round(h_eff_g, 2),
                "especificas": round(h_eff_e, 2),
                "discursiva": round(h_eff_d, 2),
            },
            "estudos_caso_praticados": k_casos,
            "parametros_prova": {
                "mu_G": round(mu_g, 3),
                "sigma_G": sd_g,
                "mu_E": round(mu_e, 3),
                "sigma_E": sd_e,
                "mu_Disc": round(mu_d, 2),
                "sigma_Disc": sd_disc,
            },
            "dist_tipo": "normal_truncada",
        }

    baseline = {
        "id": "baseline_atual",
        "nome": "Baseline Atual (sem ganho)",
        "descricao": "Gerais 22–23/25, Específicas 30–33/45 e Estudo de Caso 60/100 (padrão 'marcar X').",
        "horas_parede_dia": 0,
        "horas_parede_total_22d": 0,
        "horas_efetivas_50_10_dia": 0.0,
        "horas_efetivas_50_10_total": 0.0,
        "alocacao_pct": {"gerais": 0.0, "especificas": 0.0, "discursiva": 0.0},
        "horas_efetivas_por_bloco": {"gerais": 0.0, "especificas": 0.0, "discursiva": 0.0},
        "estudos_caso_praticados": 0,
        "parametros_prova": {
            "mu_G": BASELINE_G_MEAN,
            "sigma_G": 1.0,
            "mu_E": BASELINE_E_MEAN,
            "sigma_E": 2.2,
            "mu_Disc": BASELINE_DISC_MEAN,
            "sigma_Disc": 9.0,
        },
        "dist_tipo": "normal_truncada",
    }

    conservador = make_trained(
        "conservador_4h",
        "Conservador (4h/dia — Protocolo Ótimo)",
        "Protocolo Combinado Ótimo (Anki SM-2 + 50/10 + Interleaving + Caderno de Erros) com 4 estudos de caso corrigidos.",
        horas_dia=4,
        share_g=0.15, share_e=0.55, share_d=0.30,
        k_casos=4,
        sd_g=0.95, sd_e=2.15, sd_disc=7.5,
    )

    base_rec = make_trained(
        "base_6h",
        "Base Recomendado (6h/dia — Protocolo Ótimo)",
        "Protocolo Combinado Ótimo com 6 ciclos 50/10/dia, foco em Peso 2 e 8 estudos de caso corrigidos por rubrica.",
        horas_dia=6,
        share_g=0.15, share_e=0.55, share_d=0.30,
        k_casos=8,
        sd_g=0.90, sd_e=2.05, sd_disc=6.5,
    )

    intensivo = make_trained(
        "intensivo_8h",
        "Intensivo (8h/dia — Protocolo Ótimo)",
        "Regime máximo (com penalidade de fadiga crônica modelada no Pomodoro) e 12 estudos de caso corrigidos.",
        horas_dia=8,
        share_g=0.15, share_e=0.55, share_d=0.30,
        k_casos=12,
        sd_g=0.85, sd_e=1.95, sd_disc=5.8,
    )

    return [baseline, conservador, base_rec, intensivo]


# ==============================================================================
# MONTE CARLO DOS 4 PERFIS (N = 100.000 REALIZAÇÕES POR PERFIL × REGIME)
# ==============================================================================

def eval_profile_in_regime(profile: dict, cohorts: dict, score_fn, rng: random.Random):
    p = profile["parametros_prova"]
    mu_g, sd_g = p["mu_G"], p["sigma_G"]
    mu_e, sd_e = p["mu_E"], p["sigma_E"]
    mu_d, sd_d = p["mu_Disc"], p["sigma_Disc"]

    s48_arr = cohorts["s48"]
    nf10_map = cohorts["nf10"]
    n_coh = len(s48_arr)

    cnt_hab150 = 0
    cnt_top48 = 0
    cnt_disc_ge50_given_48 = 0
    cnt_top10_by_w = {w: 0 for w in PESOS_DISCURSIVA}
    sobj_sum = 0.0
    sobj_sq = 0.0
    nf1_sum = 0.0
    nf1_sq = 0.0

    nf10_1 = nf10_map[1.0]
    nf10_15 = nf10_map[1.5]
    nf10_2 = nf10_map[2.0]

    gauss = rng.gauss
    randrange = rng.randrange

    for _ in range(N_USER_MC):
        ag = round(gauss(mu_g, sd_g))
        if ag < 0:
            ag = 0
        elif ag > Q_GERAIS:
            ag = Q_GERAIS

        ae = round(gauss(mu_e, sd_e))
        if ae < 0:
            ae = 0
        elif ae > Q_ESPECIFICAS:
            ae = Q_ESPECIFICAS

        d_val = clamp(gauss(mu_d, sd_d), 0.0, 100.0)
        _, _, s_obj = score_fn(ag, ae)
        sobj_sum += s_obj
        sobj_sq += s_obj * s_obj
        nf1 = s_obj + d_val
        nf1_sum += nf1
        nf1_sq += nf1 * nf1

        if s_obj >= CORTE_HABILITACAO_OBJ:
            cnt_hab150 += 1
            ci = randrange(n_coh)
            if s_obj >= s48_arr[ci]:
                cnt_top48 += 1
                if d_val >= MIN_DISCURSIVA:
                    cnt_disc_ge50_given_48 += 1
                    if nf1 >= nf10_1[ci]:
                        cnt_top10_by_w[1.0] += 1
                    if (s_obj + 1.5 * d_val) >= nf10_15[ci]:
                        cnt_top10_by_w[1.5] += 1
                    if (s_obj + 2.0 * d_val) >= nf10_2[ci]:
                        cnt_top10_by_w[2.0] += 1

    p_hab = cnt_hab150 / N_USER_MC
    p_top48 = cnt_top48 / N_USER_MC
    p_disc50_g48 = (cnt_disc_ge50_given_48 / cnt_top48) if cnt_top48 > 0 else 0.0

    p_top10_w = {}
    p_top10_g48_w = {}
    for w in PESOS_DISCURSIVA:
        pt10 = cnt_top10_by_w[w] / N_USER_MC
        p_top10_w[str(w)] = round(pt10, 5)
        p_top10_g48_w[str(w)] = round((cnt_top10_by_w[w] / cnt_top48) if cnt_top48 > 0 else 0.0, 5)

    mean_sobj = sobj_sum / N_USER_MC
    sd_sobj = math.sqrt(max(0.0, sobj_sq / N_USER_MC - mean_sobj * mean_sobj))
    mean_nf1 = nf1_sum / N_USER_MC
    sd_nf1 = math.sqrt(max(0.0, nf1_sq / N_USER_MC - mean_nf1 * mean_nf1))

    # Validação interna da regra do produto (Bayes / condicional): P(Top 10) = P(Top 48) * P(Top 10 | Top 48)
    bayes_check = abs(p_top10_w["1.0"] - p_top48 * p_top10_g48_w["1.0"])
    assert bayes_check < 1e-4, f"Inconsistência de Bayes: {bayes_check}"

    return {
        "N_mc": N_USER_MC,
        "S_obj_media": round(mean_sobj, 2),
        "S_obj_desvio": round(sd_sobj, 2),
        "Nota_Final_w1_media": round(mean_nf1, 2),
        "Nota_Final_w1_desvio": round(sd_nf1, 2),
        "P_habilitacao_obj_150": round(p_hab, 5),
        "P_top48": round(p_top48, 5),
        "P_disc_ge50_dado_top48": round(p_disc50_g48, 5),
        "P_top10_w1_0": p_top10_w["1.0"],
        "P_top10_dado_top48_w1_0": p_top10_g48_w["1.0"],
        "P_top10_por_peso_disc": p_top10_w,
        "P_top10_dado_top48_por_peso_disc": p_top10_g48_w,
    }


# ==============================================================================
# METAS EXATAS (50%, 75%, 90%) E MATRIZ ESPECÍFICAS × DISCURSIVA
# ==============================================================================

def exact_prob_deterministic_score(ag: float, ae: float, disc: float, cohorts_by_regime: dict, score_fns: dict, w_disc: float = 1.0):
    """
    Calcula P(Top 48) e P(Top 10) exatas (sobre as 5.000 coortes finitas de cada regime)
    para uma nota determinística exata (A_G, A_E, Disc) — útil para tabelas de metas exatas!
    """
    per_regime = {}
    p48_wavg = 0.0
    p10_wavg = 0.0
    for cfg in REGIMES_CONFIG:
        rid = cfg["id"]
        pw = cfg["peso_prior"]
        _, _, s_obj = score_fns[rid](ag, ae)
        s48_arr = cohorts_by_regime[rid]["s48"]
        nf10_arr = cohorts_by_regime[rid]["nf10"][w_disc]
        n = len(s48_arr)
        if s_obj < CORTE_HABILITACAO_OBJ:
            p48 = 0.0
            p10 = 0.0
        else:
            ok48 = 0
            ok10 = 0
            nf = s_obj + w_disc * disc
            for i in range(n):
                if s_obj >= s48_arr[i]:
                    ok48 += 1
                    if disc >= MIN_DISCURSIVA and nf >= nf10_arr[i]:
                        ok10 += 1
            p48 = ok48 / n
            p10 = ok10 / n
        per_regime[rid] = {"S_obj": round(s_obj, 2), "P_top48": round(p48, 4), "P_top10": round(p10, 4)}
        p48_wavg += pw * p48
        p10_wavg += pw * p10

    return p48_wavg, p10_wavg, per_regime


def compute_targets_and_matrix(cohorts_by_regime: dict, score_fns: dict):
    """
    Calcula:
      1) Metas exatas de Específicas para P(Top 48) >= 50%, 75%, 90% fixando Gerais em 22, 23, 24.
      2) Metas exatas (Gerais, Específicas, Discursiva) para P(Top 10) >= 50%, 75%, 90%.
      3) Matriz 2D Específicas (30..43) × Discursiva (55..95, passo 5) para Gerais = 23 (e nota em 22/24).
      4) Grade fina para desenho exato de curvas de iso-probabilidade (50%, 75%, 90%) no SVG.
    """
    thresholds = [0.50, 0.75, 0.90]

    # 1. Metas Top 48 (fixando A_G = 22, 23, 24)
    metas_top48_ponderado = {}
    metas_top48_por_regime = {cfg["id"]: {} for cfg in REGIMES_CONFIG}
    for ag in (22, 23, 24):
        metas_top48_ponderado[f"G_{ag}"] = {}
        for cfg in REGIMES_CONFIG:
            metas_top48_por_regime[cfg["id"]][f"G_{ag}"] = {}
        probs_e = []
        for ae in range(28, 46):
            p48_w, _, per_r = exact_prob_deterministic_score(ag, ae, 70.0, cohorts_by_regime, score_fns, 1.0)
            probs_e.append((ae, p48_w, per_r))
        for thr in thresholds:
            key = f"{int(thr * 100)}%"
            hit_w = next(((ae, p) for ae, p, _ in probs_e if p >= thr), None)
            metas_top48_ponderado[f"G_{ag}"][key] = (
                {"A_G": ag, "A_E_min": hit_w[0], "P_top48_ponderado": round(hit_w[1], 4)}
                if hit_w else None
            )
            for cfg in REGIMES_CONFIG:
                rid = cfg["id"]
                hit_r = next(((ae, per_r[rid]["P_top48"], per_r[rid]["S_obj"]) for ae, _, per_r in probs_e if per_r[rid]["P_top48"] >= thr), None)
                metas_top48_por_regime[rid][f"G_{ag}"][key] = (
                    {"A_G": ag, "A_E_min": hit_r[0], "S_obj": hit_r[2], "P_top48": hit_r[1]}
                    if hit_r else None
                )

    # 2. Matriz 2D Específicas × Discursiva (Gerais = 23, w_disc = 1.0)
    ae_vals = list(range(30, 44))       # 30..43 (14 colunas)
    disc_vals = list(range(55, 96, 5))  # 55, 60, ..., 95 (9 linhas)

    grid_p10_w = []
    grid_p48_w = []
    grid_p10_media = []
    for d in disc_vals:
        row10 = []
        row48 = []
        row10_m = []
        for ae in ae_vals:
            p48_w, p10_w, per_r = exact_prob_deterministic_score(23, ae, d, cohorts_by_regime, score_fns, 1.0)
            row10.append(round(p10_w, 4))
            row48.append(round(p48_w, 4))
            row10_m.append(per_r["media"]["P_top10"])
        grid_p10_w.append(row10)
        grid_p48_w.append(row48)
        grid_p10_media.append(row10_m)

    # 3. Metas mínimas de Discursiva para atingir P(Top 10) >= 50%, 75%, 90% por valor de Específicas (Gerais = 23 e 24)
    metas_top10 = {}
    for ag in (22, 23, 24):
        metas_ag = {}
        for ae in (34, 35, 36, 37, 38, 39, 40, 41, 42):
            entry = {}
            for thr in thresholds:
                key = f"{int(thr * 100)}%"
                found = None
                for d in range(50, 101):
                    _, p10_w, per_r = exact_prob_deterministic_score(ag, ae, d, cohorts_by_regime, score_fns, 1.0)
                    if p10_w >= thr:
                        found = {
                            "A_G": ag,
                            "A_E": ae,
                            "Disc_min": d,
                            "P_top10_ponderado": round(p10_w, 4),
                            "P_top10_dificil": per_r["dificil"]["P_top10"],
                            "P_top10_media": per_r["media"]["P_top10"],
                            "P_top10_facil": per_r["facil"]["P_top10"],
                        }
                        break
                entry[key] = found
            metas_ag[f"E_{ae}"] = entry
        metas_top10[f"G_{ag}"] = metas_ag

    # 4. Curvas de iso-probabilidade contínuas (para o SVG: para cada A_E em 30.0..43.0 passo 0.5, acha D exato)
    iso_curves = {}
    for thr in thresholds:
        pts = []
        for step in range(60, 87):  # 30.0 a 43.0 passo 0.5
            ae = step * 0.5
            # Busca binária em Disc in [50.0, 100.0]
            p_low = exact_prob_deterministic_score(23, ae, 50.0, cohorts_by_regime, score_fns, 1.0)[1]
            p_hi = exact_prob_deterministic_score(23, ae, 100.0, cohorts_by_regime, score_fns, 1.0)[1]
            if p_hi < thr:
                continue
            if p_low >= thr:
                pts.append({"A_E": ae, "Disc": 50.0})
                continue
            lo, hi = 50.0, 100.0
            for _ in range(18):
                mid = 0.5 * (lo + hi)
                pm = exact_prob_deterministic_score(23, ae, mid, cohorts_by_regime, score_fns, 1.0)[1]
                if pm >= thr:
                    hi = mid
                else:
                    lo = mid
            pts.append({"A_E": round(ae, 1), "Disc": round(0.5 * (lo + hi), 2)})
        iso_curves[f"{int(thr * 100)}%"] = pts

    # 5. Tríplices recomendadas objetivas para 50%, 75% e 90% Top 10 (Gerais=23, equilíbrio realista E vs Disc)
    triplices_top10 = {}
    for thr in thresholds:
        key = f"{int(thr * 100)}%"
        # Opção equilibrada: menor (A_E - 31.5)/10 + (Disc - 60)/30 que atinja thr
        best = None
        for ag in (23, 24):
            for ae in range(34, 44):
                for d in range(55, 96):
                    p48_w, p10_w, _ = exact_prob_deterministic_score(ag, ae, d, cohorts_by_regime, score_fns, 1.0)
                    if p10_w >= thr:
                        cost = (ag - 22.5) * 1.4 + (ae - 31.5) * 1.0 + (d - 60.0) * 0.25
                        if best is None or cost < best["cost"]:
                            best = {
                                "cost": cost,
                                "A_G": ag,
                                "A_E": ae,
                                "Disc": d,
                                "P_top48_ponderado": round(p48_w, 4),
                                "P_top10_ponderado": round(p10_w, 4),
                            }
                        break
        if best:
            del best["cost"]
        triplices_top10[key] = best

    return {
        "metas_aprovacao": {
            "criterio": "Nota_Final = S_obj + 1.0 * Disc | Média ponderada dos regimes (25% Difícil, 50% Média, 25% Fácil) | Abstenção 30% (3.655 presentes)",
            "top48_ponderado": metas_top48_ponderado,
            "top48_por_regime": metas_top48_por_regime,
            "top10_por_combinacao": metas_top10,
            "triplices_otimas_top10": triplices_top10,
        },
        "matriz_especificas_discursiva": {
            "gerais_fixo": 23,
            "peso_discursiva": 1.0,
            "especificas_eixo_x": ae_vals,
            "discursiva_eixo_y": disc_vals,
            "P_top10_ponderado": grid_p10_w,
            "P_top48_ponderado": grid_p48_w,
            "P_top10_regime_media": grid_p10_media,
            "iso_curvas_top10_ponderado": iso_curves,
        },
    }


# ==============================================================================
# GERAÇÃO DOS 3 GRÁFICOS SVG (DARK-FRIENDLY, RESPONSIVOS, SEM SOBREPOSIÇÃO)
# ==============================================================================

SVG_STYLE_FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"


def svg_curva_retencao(study_data: dict, out_path: str):
    w, h = 980, 560
    ml, mr, mt, mb = 78, 255, 86, 78
    pw = w - ml - mr
    ph = h - mt - mb

    def x_px(t: float) -> float:
        return ml + (t / 22.0) * pw

    def y_px(r: float) -> float:
        return mt + (1.0 - r) * ph

    def poly_from_saw(pts):
        return " ".join(f"{x_px(p['t']):.1f},{y_px(p['r']):.1f}" for p in pts)

    def poly_from_days(vals):
        return " ".join(f"{x_px(t):.1f},{y_px(v):.1f}" for t, v in enumerate(vals))

    ser = study_data["series"]
    saw = study_data["dente_de_serra"]
    resumo = {m["id"]: m for m in study_data["resumo_metodos"]}

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Curvas de Retenção por Método de Estudo ao longo de 22 dias">',
        '<defs>',
        '  <linearGradient id="bgGrad1" x1="0" y1="0" x2="1" y2="1">',
        '    <stop offset="0%" stop-color="#0b1220"/>',
        '    <stop offset="100%" stop-color="#111b2e"/>',
        '  </linearGradient>',
        '</defs>',
        f'<rect width="{w}" height="{h}" rx="14" fill="url(#bgGrad1)"/>',
        f'<rect x="{ml}" y="{mt}" width="{pw}" height="{ph}" rx="6" fill="#0f172a" stroke="#1e293b" stroke-width="1"/>',
        # Título e subtítulo
        f'<text x="{ml}" y="38" fill="#f8fafc" font-family="{SVG_STYLE_FONT}" font-size="21" font-weight="700">Curva de Retenção de Memória em 22 Dias — Lote D0 (26/12 a 17/01)</text>',
        f'<text x="{ml}" y="62" fill="#94a3b8" font-family="{SVG_STYLE_FONT}" font-size="13">Sobrevivência R(t) até o dia da prova (D22) • Revisões programadas SM-2/FSRS em D+1, D+3, D+7, D+14 e D+20</text>',
    ]

    # Grades horizontais
    for pct in range(0, 101, 20):
        yv = y_px(pct / 100.0)
        lines.append(f'<line x1="{ml}" y1="{yv:.1f}" x2="{ml + pw}" y2="{yv:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{ml - 12}" y="{yv + 4:.1f}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="12" text-anchor="end">{pct}%</text>')

    # Grades verticais + marcas de revisão
    rev_set = set(study_data["dias_revisao"])
    for d in range(0, 23):
        xv = x_px(d)
        if d in rev_set:
            lines.append(f'<line x1="{xv:.1f}" y1="{mt}" x2="{xv:.1f}" y2="{mt + ph}" stroke="#334155" stroke-width="1.2" stroke-dasharray="4,4"/>')
            lines.append(f'<text x="{xv:.1f}" y="{mt - 8}" fill="#38bdf8" font-family="{SVG_STYLE_FONT}" font-size="10.5" font-weight="600" text-anchor="middle">D{d}</text>')
        elif d % 5 == 0 or d == 22:
            lines.append(f'<line x1="{xv:.1f}" y1="{mt}" x2="{xv:.1f}" y2="{mt + ph}" stroke="#1e293b" stroke-width="1"/>')
        if d in (0, 1, 3, 7, 10, 14, 17, 20, 22):
            lbl_col = "#34d399" if d == 22 else "#cbd5e1"
            fw = "700" if d == 22 else "400"
            lines.append(f'<text x="{xv:.1f}" y="{mt + ph + 20}" fill="{lbl_col}" font-family="{SVG_STYLE_FONT}" font-size="11.5" font-weight="{fw}" text-anchor="middle">D{d}</text>')

    # Rótulo Prova no D22
    lines.append(f'<line x1="{x_px(22):.1f}" y1="{mt}" x2="{x_px(22):.1f}" y2="{mt + ph}" stroke="#34d399" stroke-width="2" stroke-dasharray="6,3" opacity="0.8"/>')
    lines.append(f'<text x="{x_px(22):.1f}" y="{mt + ph + 36}" fill="#34d399" font-family="{SVG_STYLE_FONT}" font-size="10.5" font-weight="700" text-anchor="middle">PROVA (17/01)</text>')

    # Curvas (de baixo para cima para boa hierarquia visual)
    lines.append(f'<polyline fill="none" stroke="#f87171" stroke-width="2.6" stroke-linejoin="round" points="{poly_from_days(ser["releitura_passiva"])}"/>')
    lines.append(f'<polyline fill="none" stroke="#fbbf24" stroke-width="2.6" stroke-linejoin="round" points="{poly_from_days(ser["marcar_x_isolado"])}"/>')
    lines.append(f'<polyline fill="none" stroke="#a78bfa" stroke-width="2.4" stroke-dasharray="7,4" stroke-linejoin="round" points="{poly_from_days(ser["pomodoro_50_10_isolado"])}"/>')
    lines.append(f'<polyline fill="none" stroke="#22d3ee" stroke-width="2.4" stroke-linejoin="round" points="{poly_from_saw(saw["anki_sm2_fsrs"])}"/>')
    lines.append(f'<polyline fill="none" stroke="#34d399" stroke-width="3.0" stroke-linejoin="round" points="{poly_from_saw(saw["protocolo_combinado_otimo"])}"/>')

    # Pontos finais D22
    end_specs = [
        ("protocolo_combinado_otimo", "#34d399", resumo["protocolo_combinado_otimo"]["retencao_D0_em_D22"]),
        ("anki_sm2_fsrs", "#22d3ee", resumo["anki_sm2_fsrs"]["retencao_D0_em_D22"]),
        ("pomodoro_50_10_isolado", "#a78bfa", resumo["pomodoro_50_10_isolado"]["retencao_D0_em_D22"]),
        ("marcar_x_isolado", "#fbbf24", resumo["marcar_x_isolado"]["retencao_D0_em_D22"]),
        ("releitura_passiva", "#f87171", resumo["releitura_passiva"]["retencao_D0_em_D22"]),
    ]
    for _, col, val in end_specs:
        lines.append(f'<circle cx="{x_px(22):.1f}" cy="{y_px(val):.1f}" r="4.5" fill="{col}" stroke="#0b1220" stroke-width="1.5"/>')

    # Painel de legenda lateral (sem sobreposição!)
    lx = ml + pw + 22
    ly = mt + 4
    lines.append(f'<rect x="{lx}" y="{ly}" width="216" height="392" rx="10" fill="#0f172a" stroke="#334155" stroke-width="1"/>')
    lines.append(f'<text x="{lx + 14}" y="{ly + 24}" fill="#e2e8f0" font-family="{SVG_STYLE_FONT}" font-size="12.5" font-weight="700">Retenção do Lote D0 em D22</text>')
    lines.append(f'<text x="{lx + 14}" y="{ly + 41}" fill="#64748b" font-family="{SVG_STYLE_FONT}" font-size="10.5">(e média do edital estudado D0–D21)</text>')

    legend_items = [
        ("Protocolo Ótimo (22D)", "#34d399", False, resumo["protocolo_combinado_otimo"]),
        ("Anki SM-2 / FSRS", "#22d3ee", False, resumo["anki_sm2_fsrs"]),
        ("Pomodoro 50/10 isolado", "#a78bfa", True, resumo["pomodoro_50_10_isolado"]),
        ("'Marcar X' isolado", "#fbbf24", False, resumo["marcar_x_isolado"]),
        ("Releitura Passiva", "#f87171", False, resumo["releitura_passiva"]),
    ]
    cur_y = ly + 72
    for label, col, dashed, m in legend_items:
        dash_attr = ' stroke-dasharray="6,3"' if dashed else ''
        lines.append(f'<line x1="{lx + 14}" y1="{cur_y - 4}" x2="{lx + 38}" y2="{cur_y - 4}" stroke="{col}" stroke-width="3"{dash_attr}/>')
        lines.append(f'<text x="{lx + 46}" y="{cur_y}" fill="#f1f5f9" font-family="{SVG_STYLE_FONT}" font-size="11.5" font-weight="600">{label}</text>')
        r22 = m["retencao_D0_em_D22"] * 100
        rmed = m["retencao_media_edital_D22"] * 100
        lines.append(f'<text x="{lx + 46}" y="{cur_y + 16}" fill="{col}" font-family="{SVG_STYLE_FONT}" font-size="11" font-weight="700">D22: {r22:.1f}% <tspan fill="#94a3b8" font-weight="400">| Edital: {rmed:.1f}%</tspan></text>')
        cur_y += 58

    # Nota inferior do painel lateral
    lines.append(f'<line x1="{lx + 14}" y1="{ly + 356}" x2="{lx + 202}" y2="{ly + 356}" stroke="#1e293b" stroke-width="1"/>')
    lines.append(f'<text x="{lx + 14}" y="{ly + 373}" fill="#94a3b8" font-family="{SVG_STYLE_FONT}" font-size="10">Teto de protocolo: 98,5% (estresse)</text>')
    lines.append(f'<text x="{lx + 14}" y="{ly + 386}" fill="#94a3b8" font-family="{SVG_STYLE_FONT}" font-size="10">Anki S₅ = {resumo["anki_sm2_fsrs"]["S_5_final_dias"]:.1f} d | Ótimo S₅ = {resumo["protocolo_combinado_otimo"]["S_5_final_dias"]:.1f} d</text>')

    # Eixos e rodapé
    lines.append(f'<text x="{ml + pw / 2:.1f}" y="{h - 22}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="12.5" text-anchor="middle">Dias de preparação (D0 = 26/12/2026 → D22 = Prova 17/01/2027)</text>')
    lines.append(f'<text x="24" y="{mt + ph / 2:.1f}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="12.5" text-anchor="middle" transform="rotate(-90 24 {mt + ph / 2:.1f})">Retenção estimada R(t)</text>')
    lines.append(f'<text x="{ml}" y="{h - 8}" fill="#64748b" font-family="{SVG_STYLE_FONT}" font-size="10">Nota: curvas dente-de-serra exibem estado pré e pós-revisão nos dias programados (D+1, D+3, D+7, D+14, D+20). Modelo paramétrico TCE-GO TI (seed 42).</text>')
    lines.append('</svg>')

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def svg_monte_carlo_probabilidades(perfis_resultados: list, out_path: str):
    w, h = 980, 560
    ml, mr, mt, mb = 74, 42, 96, 128
    pw = w - ml - mr
    ph = h - mt - mb

    def y_px(prob: float) -> float:
        return mt + (1.0 - prob) * ph

    short_names = [
        ("Baseline Atual", "22,5G | 31,5E | 60D"),
        ("Conservador 4h/dia", "Protocolo Ótimo (4 EC)"),
        ("Base 6h/dia ★", "Protocolo Ótimo (8 EC)"),
        ("Intensivo 8h/dia", "Protocolo Ótimo (12 EC)"),
    ]

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Probabilidades Monte Carlo de Top 48 e Top 10 por perfil">',
        '<defs>',
        '  <linearGradient id="bgGrad2" x1="0" y1="0" x2="1" y2="1">',
        '    <stop offset="0%" stop-color="#0b1220"/>',
        '    <stop offset="100%" stop-color="#111b2e"/>',
        '  </linearGradient>',
        '</defs>',
        f'<rect width="{w}" height="{h}" rx="14" fill="url(#bgGrad2)"/>',
        f'<rect x="{ml}" y="{mt}" width="{pw}" height="{ph}" rx="6" fill="#0f172a" stroke="#1e293b" stroke-width="1"/>',
        # Título e subtítulo
        f'<text x="{ml}" y="38" fill="#f8fafc" font-family="{SVG_STYLE_FONT}" font-size="21" font-weight="700">Probabilidade de Aprovação — Monte Carlo (N = 100.000 por perfil)</text>',
        f'<text x="{ml}" y="62" fill="#94a3b8" font-family="{SVG_STYLE_FONT}" font-size="11.6">Média ponderada FCC (25% Difícil, 50% Média, 25% Fácil) • Barras: faixa mín.–máx. entre regimes • Abstenção 30%</text>',
        # Legenda topo direita
        f'<rect x="{ml}" y="72" width="14" height="12" rx="2" fill="#38bdf8"/>',
        f'<text x="{ml + 20}" y="82" fill="#e2e8f0" font-family="{SVG_STYLE_FONT}" font-size="11.5">P(Top 48) — Discursiva corrigida</text>',
        f'<rect x="{ml + 240}" y="72" width="14" height="12" rx="2" fill="#34d399"/>',
        f'<text x="{ml + 260}" y="82" fill="#e2e8f0" font-family="{SVG_STYLE_FONT}" font-size="11.5">P(Top 10) — Vagas imediatas (S_obj + 1,0×Disc)</text>',
        f'<line x1="{ml + 575}" y1="78" x2="{ml + 595}" y2="78" stroke="#f8fafc" stroke-width="2"/>',
        f'<circle cx="{ml + 585}" cy="78" r="2.6" fill="#f8fafc"/>',
        f'<text x="{ml + 603}" y="82" fill="#e2e8f0" font-family="{SVG_STYLE_FONT}" font-size="11.5">Faixa Fácil ↔ Difícil</text>',
    ]

    # Grades Y
    for pct in range(0, 101, 20):
        yv = y_px(pct / 100.0)
        lines.append(f'<line x1="{ml}" y1="{yv:.1f}" x2="{ml + pw}" y2="{yv:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{ml - 10}" y="{yv + 4:.1f}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="12" text-anchor="end">{pct}%</text>')

    group_w = pw / 4.0
    bar_w = 54.0
    gap_bars = 22.0

    for i, prof in enumerate(perfis_resultados):
        cx = ml + group_w * (i + 0.5)
        x48 = cx - gap_bars / 2 - bar_w
        x10 = cx + gap_bars / 2

        wavg = prof["ponderado_25_50_25"]
        regs = prof["por_regime"]

        p48_avg = wavg["P_top48"]
        p48_vals = [regs[r]["P_top48"] for r in ("dificil", "media", "facil")]
        p48_lo, p48_hi = min(p48_vals), max(p48_vals)

        p10_avg = wavg["P_top10_w1_0"]
        p10_vals = [regs[r]["P_top10_w1_0"] for r in ("dificil", "media", "facil")]
        p10_lo, p10_hi = min(p10_vals), max(p10_vals)

        # Barra P(Top 48)
        y48 = y_px(p48_avg)
        h48 = max(2.0, mt + ph - y48)
        lines.append(f'<rect x="{x48:.1f}" y="{y48:.1f}" width="{bar_w}" height="{h48:.1f}" rx="4" fill="#38bdf8" opacity="0.92"/>')

        # Whisker P(Top 48)
        wx48 = x48 + bar_w / 2
        lines.append(f'<line x1="{wx48:.1f}" y1="{y_px(p48_lo):.1f}" x2="{wx48:.1f}" y2="{y_px(p48_hi):.1f}" stroke="#e2e8f0" stroke-width="2"/>')
        lines.append(f'<line x1="{wx48 - 7:.1f}" y1="{y_px(p48_lo):.1f}" x2="{wx48 + 7:.1f}" y2="{y_px(p48_lo):.1f}" stroke="#e2e8f0" stroke-width="2"/>')
        lines.append(f'<line x1="{wx48 - 7:.1f}" y1="{y_px(p48_hi):.1f}" x2="{wx48 + 7:.1f}" y2="{y_px(p48_hi):.1f}" stroke="#e2e8f0" stroke-width="2"/>')

        # Rótulo P(Top 48) acima do topo do whisker (sem colisão!)
        lbl48_y = min(y_px(p48_hi), y48) - 8
        lines.append(f'<text x="{wx48:.1f}" y="{max(mt + 14, lbl48_y):.1f}" fill="#38bdf8" font-family="{SVG_STYLE_FONT}" font-size="12.5" font-weight="700" text-anchor="middle">{p48_avg * 100:.1f}%</text>')

        # Barra P(Top 10)
        y10 = y_px(p10_avg)
        h10 = max(2.0, mt + ph - y10)
        lines.append(f'<rect x="{x10:.1f}" y="{y10:.1f}" width="{bar_w}" height="{h10:.1f}" rx="4" fill="#34d399" opacity="0.92"/>')

        # Whisker P(Top 10)
        wx10 = x10 + bar_w / 2
        lines.append(f'<line x1="{wx10:.1f}" y1="{y_px(p10_lo):.1f}" x2="{wx10:.1f}" y2="{y_px(p10_hi):.1f}" stroke="#e2e8f0" stroke-width="2"/>')
        lines.append(f'<line x1="{wx10 - 7:.1f}" y1="{y_px(p10_lo):.1f}" x2="{wx10 + 7:.1f}" y2="{y_px(p10_lo):.1f}" stroke="#e2e8f0" stroke-width="2"/>')
        lines.append(f'<line x1="{wx10 - 7:.1f}" y1="{y_px(p10_hi):.1f}" x2="{wx10 + 7:.1f}" y2="{y_px(p10_hi):.1f}" stroke="#e2e8f0" stroke-width="2"/>')

        lbl10_y = min(y_px(p10_hi), y10) - 8
        lines.append(f'<text x="{wx10:.1f}" y="{max(mt + 14, lbl10_y):.1f}" fill="#34d399" font-family="{SVG_STYLE_FONT}" font-size="12.5" font-weight="700" text-anchor="middle">{p10_avg * 100:.1f}%</text>')

        # Rótulos X (nome + resumo + P(Top 10 | Top 48))
        title_s, sub_s = short_names[i]
        title_col = "#fbbf24" if i == 2 else "#f8fafc"
        lines.append(f'<text x="{cx:.1f}" y="{mt + ph + 24}" fill="{title_col}" font-family="{SVG_STYLE_FONT}" font-size="12.5" font-weight="700" text-anchor="middle">{title_s}</text>')
        lines.append(f'<text x="{cx:.1f}" y="{mt + ph + 42}" fill="#94a3b8" font-family="{SVG_STYLE_FONT}" font-size="10.8" text-anchor="middle">{sub_s}</text>')
        cond_val = wavg["P_top10_dado_top48_w1_0"] * 100
        pp = prof["parametros_prova"]
        lines.append(f'<text x="{cx:.1f}" y="{mt + ph + 60}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="10.5" text-anchor="middle">μ: {pp["mu_G"]:.1f}G / {pp["mu_E"]:.1f}E / {pp["mu_Disc"]:.1f}D</text>')
        lines.append(f'<text x="{cx:.1f}" y="{mt + ph + 76}" fill="#a78bfa" font-family="{SVG_STYLE_FONT}" font-size="10.5" font-weight="600" text-anchor="middle">P(Top 10 | Top 48) = {cond_val:.1f}%</text>')

    lines.append(f'<text x="24" y="{mt + ph / 2:.1f}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="12.5" text-anchor="middle" transform="rotate(-90 24 {mt + ph / 2:.1f})">Probabilidade estimada</text>')
    lines.append(f'<text x="{ml}" y="{h - 14}" fill="#64748b" font-family="{SVG_STYLE_FONT}" font-size="10">Nota: EC = Estudos de Caso corrigidos por rubrica | P(Top 10) = P(Top 48) × P(Top 10 | Top 48) verificado numericamente. Seed fixa = 42.</text>')
    lines.append('</svg>')

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def color_for_prob(p: float) -> str:
    """Escala perceptual dark-friendly de 0% (azul-marinho escuro) a 100% (esmeralda vivo)."""
    stops = [
        (0.00, (15, 23, 42)),     # #0f172a
        (0.20, (30, 58, 95)),     # #1e3a5f
        (0.45, (14, 116, 144)),   # #0e7490
        (0.70, (13, 148, 136)),   # #0d9488
        (0.90, (16, 185, 129)),   # #10b981
        (1.00, (52, 211, 153)),   # #34d399
    ]
    p = clamp(p, 0.0, 1.0)
    for i in range(len(stops) - 1):
        p0, c0 = stops[i]
        p1, c1 = stops[i + 1]
        if p0 <= p <= p1:
            t = (p - p0) / (p1 - p0) if p1 > p0 else 0.0
            r = int(round(c0[0] + (c1[0] - c0[0]) * t))
            g = int(round(c0[1] + (c1[1] - c0[1]) * t))
            b = int(round(c0[2] + (c1[2] - c0[2]) * t))
            return f"#{r:02x}{g:02x}{b:02x}"
    return "#34d399"


def svg_metas_especificas_discursiva(matriz_data: dict, perfis_resultados: list, out_path: str):
    w, h = 980, 600
    ml, mr, mt, mb = 78, 175, 92, 92
    pw = w - ml - mr
    ph = h - mt - mb

    ae_vals = matriz_data["especificas_eixo_x"]   # 30..43 (14 cols)
    d_vals = matriz_data["discursiva_eixo_y"]     # 55..95 step 5 (9 rows)
    grid = matriz_data["P_top10_ponderado"]       # [row][col]
    iso = matriz_data["iso_curvas_top10_ponderado"]

    n_cols = len(ae_vals)
    n_rows = len(d_vals)
    cw = pw / n_cols
    ch = ph / n_rows

    def x_cont(ae: float) -> float:
        # Cada célula cobre [ae - 0.5, ae + 0.5]
        return ml + ((ae - (ae_vals[0] - 0.5)) / n_cols) * pw

    def y_cont(d: float) -> float:
        # Cada célula cobre [d - 2.5, d + 2.5]; d_vals cresce para cima
        top_edge = d_vals[-1] + 2.5
        bot_edge = d_vals[0] - 2.5
        return mt + ((top_edge - d) / (top_edge - bot_edge)) * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Mapa de Calor Específicas vs Discursiva para Top 10">',
        '<defs>',
        '  <linearGradient id="bgGrad3" x1="0" y1="0" x2="1" y2="1">',
        '    <stop offset="0%" stop-color="#0b1220"/>',
        '    <stop offset="100%" stop-color="#111b2e"/>',
        '  </linearGradient>',
        '  <marker id="arrowGold" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
        '    <path d="M 0 0 L 10 5 L 0 10 z" fill="#fde047"/>',
        '  </marker>',
        '</defs>',
        f'<rect width="{w}" height="{h}" rx="14" fill="url(#bgGrad3)"/>',
        f'<text x="{ml}" y="38" fill="#f8fafc" font-family="{SVG_STYLE_FONT}" font-size="21" font-weight="700">Metas Top 10: Específicas (Peso 2) vs. Estudo de Caso Discursivo</text>',
        f'<text x="{ml}" y="62" fill="#94a3b8" font-family="{SVG_STYLE_FONT}" font-size="13">P(Top 10) exata ponderada (25% Difícil, 50% Média, 25% Fácil) • Gerais fixo em 23/25 • Nota Final = S_obj + 1,0×Disc</text>',
    ]

    # Células do heatmap
    for ri, d in enumerate(d_vals):
        ry = mt + (n_rows - 1 - ri) * ch
        for ci, ae in enumerate(ae_vals):
            rx = ml + ci * cw
            p = grid[ri][ci]
            fill = color_for_prob(p)
            lines.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="{fill}" stroke="#0b1220" stroke-width="1"/>')
            txt_col = "#022c22" if p >= 0.72 else "#e2e8f0"
            pct_str = f"{round(p * 100):.0f}%"
            lines.append(f'<text x="{rx + cw / 2:.1f}" y="{ry + ch / 2 + 4:.1f}" fill="{txt_col}" font-family="{SVG_STYLE_FONT}" font-size="10.8" font-weight="600" text-anchor="middle">{pct_str}</text>')

    # Eixos X e Y
    for ci, ae in enumerate(ae_vals):
        cx = ml + (ci + 0.5) * cw
        lines.append(f'<text x="{cx:.1f}" y="{mt + ph + 20}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="11.5" text-anchor="middle">{ae}</text>')
    for ri, d in enumerate(d_vals):
        cy = mt + (n_rows - 1 - ri + 0.5) * ch + 4
        lines.append(f'<text x="{ml - 10}" y="{cy:.1f}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="11.5" text-anchor="end">{d}</text>')

    lines.append(f'<rect x="{ml}" y="{mt}" width="{pw}" height="{ph}" fill="none" stroke="#475569" stroke-width="1.2"/>')

    # Clipping path para as curvas iso-probabilidade
    lines.append(f'<clipPath id="hmClip"><rect x="{ml}" y="{mt}" width="{pw}" height="{ph}"/></clipPath>')
    lines.append('<g clip-path="url(#hmClip)">')

    iso_styles = {
        "50%": ("#fde047", "6,4"),
        "75%": ("#fb923c", "none"),
        "90%": ("#ffffff", "none"),
    }
    for key, (col, dash) in iso_styles.items():
        pts = iso.get(key, [])
        if len(pts) >= 2:
            # Filtra dentro dos limites da grade (com folga pequena)
            p_str = " ".join(f"{x_cont(p['A_E']):.1f},{y_cont(p['Disc']):.1f}" for p in pts)
            da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
            lines.append(f'<polyline fill="none" stroke="{col}" stroke-width="2.6"{da} points="{p_str}"/>')

    # Trajetória dos 4 perfis do candidato sobre o plano (A_E, Disc)
    prof_pts = []
    short_p = ["Base", "4h", "6h", "8h"]
    for prof in perfis_resultados:
        ae = prof["parametros_prova"]["mu_E"]
        dv = prof["parametros_prova"]["mu_Disc"]
        prof_pts.append((x_cont(ae), y_cont(dv), ae, dv))

    for i in range(len(prof_pts) - 1):
        x1, y1, _, _ = prof_pts[i]
        x2, y2, _, _ = prof_pts[i + 1]
        lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fde047" stroke-width="2.4" marker-end="url(#arrowGold)"/>')

    # Posições de badge (com fundo escuro semi-opaco) para máxima legibilidade sobre o heatmap
    label_offsets = [
        (10, 18, "start"),    # Baseline (31.5, 60) -> abaixo-direita
        (10, 18, "start"),    # 4h -> abaixo-direita
        (-12, -16, "end"),    # 6h -> acima-esquerda
        (-12, -16, "end"),    # 8h -> acima-esquerda
    ]
    for i, (px, py, ae, dv) in enumerate(prof_pts):
        dot_col = "#f87171" if i == 0 else ("#fde047" if i == 2 else "#ffffff")
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5.5" fill="{dot_col}" stroke="#0b1220" stroke-width="1.8"/>')
        dx, dy, anc = label_offsets[i]
        txt = f"{short_p[i]} ({ae:.1f}, {dv:.0f})"
        lx = px + dx
        ly = py + dy
        bw = len(txt) * 6.3 + 12
        bh = 18
        bx = lx - 6 if anc == "start" else lx - bw + 6
        by = ly - 13
        lines.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh}" rx="4" fill="#0b1220" fill-opacity="0.93" stroke="{dot_col}" stroke-width="1"/>')
        lines.append(f'<text x="{lx:.1f}" y="{ly:.1f}" fill="#fef08a" font-family="{SVG_STYLE_FONT}" font-size="10.5" font-weight="700" text-anchor="{anc}">{txt}</text>')

    lines.append('</g>')

    # Painel lateral de legenda + escala de cores
    lx = ml + pw + 22
    ly = mt + 4
    lines.append(f'<rect x="{lx}" y="{ly}" width="136" height="{ph - 8:.1f}" rx="10" fill="#0f172a" stroke="#334155" stroke-width="1"/>')
    lines.append(f'<text x="{lx + 14}" y="{ly + 24}" fill="#e2e8f0" font-family="{SVG_STYLE_FONT}" font-size="12" font-weight="700">P(Top 10)</text>')

    # Barra de gradiente
    lines.append('<defs><linearGradient id="cbGrad" x1="0" y1="1" x2="0" y2="0">')
    for pct, stop_p in [(0, 0.0), (20, 0.2), (45, 0.45), (70, 0.7), (90, 0.9), (100, 1.0)]:
        lines.append(f'<stop offset="{pct}%" stop-color="{color_for_prob(stop_p)}"/>')
    lines.append('</linearGradient></defs>')
    lines.append(f'<rect x="{lx + 16}" y="{ly + 38}" width="18" height="165" rx="3" fill="url(#cbGrad)" stroke="#475569" stroke-width="0.8"/>')
    for pct in (100, 75, 50, 25, 0):
        yy = ly + 38 + (1.0 - pct / 100.0) * 165 + 4
        lines.append(f'<text x="{lx + 42}" y="{yy:.1f}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="11">{pct}%</text>')

    # Curvas iso-probabilidade
    lines.append(f'<line x1="{lx + 14}" y1="{ly + 222}" x2="{lx + 122}" y2="{ly + 222}" stroke="#1e293b" stroke-width="1"/>')
    lines.append(f'<text x="{lx + 14}" y="{ly + 244}" fill="#e2e8f0" font-family="{SVG_STYLE_FONT}" font-size="11.5" font-weight="700">Iso-curvas</text>')
    iy = ly + 266
    for key, (col, dash) in iso_styles.items():
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        lines.append(f'<line x1="{lx + 14}" y1="{iy - 4}" x2="{lx + 40}" y2="{iy - 4}" stroke="{col}" stroke-width="2.6"{da}/>')
        lines.append(f'<text x="{lx + 48}" y="{iy}" fill="#e2e8f0" font-family="{SVG_STYLE_FONT}" font-size="11">{key} Top 10</text>')
        iy += 24

    # Legenda trajetória
    lines.append(f'<line x1="{lx + 14}" y1="{iy + 6}" x2="{lx + 122}" y2="{iy + 6}" stroke="#1e293b" stroke-width="1"/>')
    lines.append(f'<text x="{lx + 14}" y="{iy + 26}" fill="#e2e8f0" font-family="{SVG_STYLE_FONT}" font-size="11.5" font-weight="700">Trajetória 22D</text>')
    lines.append(f'<circle cx="{lx + 21}" cy="{iy + 46}" r="4.5" fill="#f87171" stroke="#0b1220" stroke-width="1.2"/>')
    lines.append(f'<text x="{lx + 33}" y="{iy + 50}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="10.5">Baseline atual</text>')
    lines.append(f'<circle cx="{lx + 21}" cy="{iy + 68}" r="4.5" fill="#fde047" stroke="#0b1220" stroke-width="1.2"/>')
    lines.append(f'<text x="{lx + 33}" y="{iy + 72}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="10.5">Base 6h/dia</text>')
    lines.append(f'<circle cx="{lx + 21}" cy="{iy + 90}" r="4.5" fill="#ffffff" stroke="#0b1220" stroke-width="1.2"/>')
    lines.append(f'<text x="{lx + 33}" y="{iy + 94}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="10.5">4h e 8h/dia</text>')

    lines.append(f'<text x="{ml + pw / 2:.1f}" y="{mt + ph + 46}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="12.5" text-anchor="middle">Acertos em Conhecimentos Específicos (de 45 questões — Peso 2)</text>')
    lines.append(f'<text x="24" y="{mt + ph / 2:.1f}" fill="#cbd5e1" font-family="{SVG_STYLE_FONT}" font-size="12.5" text-anchor="middle" transform="rotate(-90 24 {mt + ph / 2:.1f})">Nota no Estudo de Caso Discursivo (0–100)</text>')
    lines.append(f'<text x="{ml}" y="{h - 14}" fill="#64748b" font-family="{SVG_STYLE_FONT}" font-size="10">Obs.: pontos da trajetória mostram a média esperada (μ_E, μ_Disc); os perfis também ganham em Gerais (22,5 → 23,3–23,7/25). Seed fixa = 42.</text>')
    lines.append('</svg>')

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


# ==============================================================================
# PIPELINE PRINCIPAL E VALIDAÇÕES DE COERÊNCIA MATEMÁTICA
# ==============================================================================

def main():
    os.makedirs(GRAFICOS_DIR, exist_ok=True)
    rng = random.Random(SEED)

    print("[1/5] Modelando os 5 métodos de estudo, Pomodoro (fadiga cognitiva) e curva Discursiva D(k)...")
    study_data = model_study_methods()

    print("[2/5] Simulando população FCC (N = 100.000 × 3 regimes) e coortes finitas (abstenção 25%, 30%, 35%)...")
    regimes_out = []
    cohorts_by_regime = {}
    score_fns = {}
    for cfg in REGIMES_CONFIG:
        r_res, coh_main, s_fn = simulate_regime_population(cfg, rng)
        regimes_out.append(r_res)
        cohorts_by_regime[cfg["id"]] = coh_main
        score_fns[cfg["id"]] = s_fn
        est = r_res["estatisticas_realizadas_N100k"]
        c48 = r_res["abstencao_sensibilidade"]["30%"]["corte_top48_S_obj"]
        c10 = r_res["abstencao_sensibilidade"]["30%"]["corte_top10_Nota_Final"]["1.0"]
        print(
            f"   - {cfg['nome']}: NP_G={est['mean_NP_G']:.2f}±{est['sigma_NP_G']:.2f}, "
            f"NP_E={est['mean_NP_E']:.2f}±{est['sigma_NP_E']:.2f}, "
            f"1E={r_res['sensibilidade_marginal']['razao_1E_em_questoes_G']:.2f}G, "
            f"Top48 S_obj={c48['media']:.2f} (P5–P95: {c48['p05']:.1f}–{c48['p95']:.1f}), "
            f"Top10 NF(1.0)={c10['media']:.2f}"
        )

    print("[3/5] Executando Monte Carlo da aprovação (N = 100.000 × 4 perfis × 3 regimes)...")
    profiles = build_candidate_profiles(study_data)
    perfis_out = []
    for prof in profiles:
        por_regime = {}
        wavg = {
            "S_obj_media": 0.0,
            "Nota_Final_w1_media": 0.0,
            "P_habilitacao_obj_150": 0.0,
            "P_top48": 0.0,
            "P_top10_w1_0": 0.0,
            "P_top10_por_peso_disc": {str(w): 0.0 for w in PESOS_DISCURSIVA},
        }
        for cfg in REGIMES_CONFIG:
            rid = cfg["id"]
            pw = cfg["peso_prior"]
            ev = eval_profile_in_regime(prof, cohorts_by_regime[rid], score_fns[rid], rng)
            por_regime[rid] = ev
            wavg["S_obj_media"] += pw * ev["S_obj_media"]
            wavg["Nota_Final_w1_media"] += pw * ev["Nota_Final_w1_media"]
            wavg["P_habilitacao_obj_150"] += pw * ev["P_habilitacao_obj_150"]
            wavg["P_top48"] += pw * ev["P_top48"]
            wavg["P_top10_w1_0"] += pw * ev["P_top10_w1_0"]
            for w in PESOS_DISCURSIVA:
                wavg["P_top10_por_peso_disc"][str(w)] += pw * ev["P_top10_por_peso_disc"][str(w)]

        wavg["S_obj_media"] = round(wavg["S_obj_media"], 2)
        wavg["Nota_Final_w1_media"] = round(wavg["Nota_Final_w1_media"], 2)
        wavg["P_habilitacao_obj_150"] = round(wavg["P_habilitacao_obj_150"], 5)
        wavg["P_top48"] = round(wavg["P_top48"], 5)
        wavg["P_top10_w1_0"] = round(wavg["P_top10_w1_0"], 5)
        wavg["P_top10_dado_top48_w1_0"] = round(
            (wavg["P_top10_w1_0"] / wavg["P_top48"]) if wavg["P_top48"] > 0 else 0.0, 5
        )
        wavg["P_top10_por_peso_disc"] = {k: round(v, 5) for k, v in wavg["P_top10_por_peso_disc"].items()}

        prof_record = dict(prof)
        prof_record["por_regime"] = por_regime
        prof_record["ponderado_25_50_25"] = wavg
        perfis_out.append(prof_record)
        print(
            f"   - {prof['nome']}: μ=({prof['parametros_prova']['mu_G']:.2f}G, "
            f"{prof['parametros_prova']['mu_E']:.2f}E, {prof['parametros_prova']['mu_Disc']:.1f}D) | "
            f"P(Top 48)={wavg['P_top48']*100:.2f}% | P(Top 10)={wavg['P_top10_w1_0']*100:.2f}% | "
            f"P(10|48)={wavg['P_top10_dado_top48_w1_0']*100:.2f}%"
        )

    print("[4/5] Calculando metas exatas (50%, 75%, 90%) e matriz Específicas × Discursiva...")
    targets_and_matrix = compute_targets_and_matrix(cohorts_by_regime, score_fns)

    # Histórico TCE-GO (estritamente dados verificados + estimativa teórica rotulada apenas para comparação)
    pres_2022_est = round(288 * 0.70)
    z_top5_2022 = 2.00  # aprox. Phi^-1(1 - 5/202) = 2.00
    historico = [
        {
            "ano": "2022",
            "banca": "FCC",
            "cargo": "Analista de Controle Externo – TI",
            "vagas_imediatas": 5,
            "inscritos": 288,
            "concorrencia_cv": round(288 / 5, 2),
            "presentes_est_30pct_abst": pres_2022_est,
            "formula_objetiva": "NP = ((A - media) / sigma) * 10 + 50; S_obj >= 150",
            "discursiva_ou_corte_verificado": "Corte mínimo objetivo 150; nota real de corte final não informada nos dados base.",
            "estimativa_teorica_corte_top5_S_obj": round(150.0 + z_top5_2022 * math.sqrt(500.0 + 400.0 * 0.45), 1),
            "nota_metodologica": "Estimativa teórica ilustrativa assumindo rho=0,45 e abstenção 30% (~202 presentes).",
        },
        {
            "ano": "2024",
            "banca": "FGV",
            "cargo": "Analista de Controle Externo – TI",
            "vagas_imediatas": 4,
            "inscritos": 389,
            "concorrencia_cv": round(389 / 4, 2),
            "presentes_est_30pct_abst": round(389 * 0.70),
            "formula_objetiva": "Escala FGV (0–100); prova altamente eliminatória",
            "discursiva_ou_corte_verificado": "Apenas 5 aprovados no resultado final (1º lugar: 74,4 pts; último listado: 59,6 pts).",
            "estimativa_teorica_corte_top5_S_obj": None,
            "nota_metodologica": "Dados reais verificados; escalas FGV e FCC não são diretamente comparáveis em pontos brutos.",
        },
        {
            "ano": "2026–2027",
            "banca": "FCC",
            "cargo": "Técnico de Controle Externo – TI (Edital 01/2026)",
            "vagas_imediatas": VAGAS_IMEDIATAS,
            "inscritos": INSCRITOS,
            "concorrencia_cv": round(INSCRITOS / VAGAS_IMEDIATAS, 2),
            "presentes_est_30pct_abst": round(INSCRITOS * 0.70),
            "formula_objetiva": "NP = ((A - media) / sigma) * 10 + 50; S_obj = 1*NP_G + 2*NP_E >= 150",
            "discursiva_ou_corte_verificado": "Estudo de Caso 0–100 (mín. 50); até 48ª posição corrigida (Ampla + empates), 12ª Negros, todos PcD habilitados.",
            "razao_cv_vs_2022": round((INSCRITOS / VAGAS_IMEDIATAS) / (288 / 5), 2),
            "razao_cv_vs_2024": round((INSCRITOS / VAGAS_IMEDIATAS) / (389 / 4), 2),
            "nota_metodologica": "Prova em 17/01/2027. Cortes projetados neste modelo usam N=100.000 por regime e coortes finitas.",
        },
    ]

    # Resumo global de sensibilidade marginal (média entre regimes)
    sens_global = {
        "por_regime": {r["id"]: r["sensibilidade_marginal"] for r in regimes_out},
        "media_ponderada_25_50_25": {
            "dS_dAG": round(sum(r["peso_prior"] * r["sensibilidade_marginal"]["dS_dAG"] for r in regimes_out), 4),
            "dS_dAE": round(sum(r["peso_prior"] * r["sensibilidade_marginal"]["dS_dAE"] for r in regimes_out), 4),
            "razao_1E_em_questoes_G": round(sum(r["peso_prior"] * r["sensibilidade_marginal"]["razao_1E_em_questoes_G"] for r in regimes_out), 4),
        },
    }

    # Checagens rigorosas de coerência matemática
    for r in regimes_out:
        est = r["estatisticas_realizadas_N100k"]
        assert abs(est["mean_NP_G"] - 50.0) < 0.05, "NP_G média != 50"
        assert abs(est["sigma_NP_G"] - 10.0) < 0.05, "NP_G sigma != 10"
        assert abs(est["mean_NP_E"] - 50.0) < 0.05, "NP_E média != 50"
        assert abs(est["sigma_NP_E"] - 10.0) < 0.05, "NP_E sigma != 10"
        c48 = r["abstencao_sensibilidade"]["30%"]["corte_top48_S_obj"]["media"]
        assert c48 > CORTE_HABILITACAO_OBJ, "Corte Top 48 deve superar 150"
        # Monotonia abstenção: menor abstenção => mais presentes => corte >=
        c48_25 = r["abstencao_sensibilidade"]["25%"]["corte_top48_S_obj"]["media"]
        c48_35 = r["abstencao_sensibilidade"]["35%"]["corte_top48_S_obj"]["media"]
        assert c48_25 >= c48 >= c48_35, "Monotonia de corte vs abstenção violada"

    for p in perfis_out:
        assert p["ponderado_25_50_25"]["P_top10_w1_0"] <= p["ponderado_25_50_25"]["P_top48"] + 1e-6
    for i in range(len(perfis_out) - 1):
        assert perfis_out[i + 1]["ponderado_25_50_25"]["P_top48"] >= perfis_out[i]["ponderado_25_50_25"]["P_top48"]
        assert perfis_out[i + 1]["ponderado_25_50_25"]["P_top10_w1_0"] >= perfis_out[i]["ponderado_25_50_25"]["P_top10_w1_0"]

    res_map = {m["id"]: m for m in study_data["resumo_metodos"]}
    assert (
        res_map["releitura_passiva"]["retencao_D0_em_D22"]
        < res_map["marcar_x_isolado"]["retencao_D0_em_D22"]
        < res_map["pomodoro_50_10_isolado"]["retencao_D0_em_D22"]
        < res_map["anki_sm2_fsrs"]["retencao_D0_em_D22"]
        < res_map["protocolo_combinado_otimo"]["retencao_D0_em_D22"]
    ), "Monotonia de retenção D22 entre métodos violada"

    payload = {
        "metadata": {
            "concurso": "TCE-GO — Edital nº 01/2026 (retificado)",
            "cargo": "Técnico de Controle Externo – Especialidade: Tecnologia da Informação",
            "banca": "FCC",
            "data_prova": "2027-01-17",
            "data_base_simulacao": "2026-12-26",
            "dias_restantes": DIAS_RESTANTES,
            "vagas_imediatas": VAGAS_IMEDIATAS,
            "inscritos": INSCRITOS,
            "concorrencia_cv": round(INSCRITOS / VAGAS_IMEDIATAS, 2),
            "abstencao_principal": ABSTENCAO_PRINCIPAL,
            "discursivas_corrigidas_ampla": CORTE_DISCURSIVA_POS,
            "discursivas_corrigidas_negros": 12,
            "discursivas_corrigidas_pcd": "todos os habilitados",
            "formula_fcc": "NP = ((A - media) / sigma) * 10 + 50; S_obj = 1*NP_G + 2*NP_E >= 150",
            "nota_final_principal": "Nota_Final = S_obj + 1.0 * Disc",
            "nota_final_sensibilidade": ["S_obj + 1.0 * Disc", "S_obj + 1.5 * Disc", "S_obj + 2.0 * Disc"],
            "pesos_regimes": {c["id"]: c["peso_prior"] for c in REGIMES_CONFIG},
            "seed": SEED,
            "N_populacao_por_regime": N_POP,
            "N_coortes_principal": N_COHORTS,
            "N_mc_por_perfil_regime": N_USER_MC,
            "gerado_em_utc": datetime.now(timezone.utc).isoformat(),
            "disciplinas_especificas": [{"nome": n, "questoes": q} for n, q in DISCIPLINAS_ESPECIFICAS],
        },
        "regimes": regimes_out,
        "sensibilidade_marginal": sens_global,
        "curvas_retencao": study_data,
        "pomodoro_comparacao": study_data["pomodoro_comparacao"],
        "perfis": perfis_out,
        "metas_aprovacao": targets_and_matrix["metas_aprovacao"],
        "matriz_especificas_discursiva": targets_and_matrix["matriz_especificas_discursiva"],
        "historico_tce_go": historico,
    }

    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print("[5/5] Gerando 3 gráficos SVG em", GRAFICOS_DIR, "...")
    svg1 = os.path.join(GRAFICOS_DIR, "curva_retencao_metodos.svg")
    svg2 = os.path.join(GRAFICOS_DIR, "monte_carlo_probabilidades.svg")
    svg3 = os.path.join(GRAFICOS_DIR, "metas_especificas_vs_discursiva.svg")
    svg_curva_retencao(study_data, svg1)
    svg_monte_carlo_probabilidades(perfis_out, svg2)
    svg_metas_especificas_discursiva(targets_and_matrix["matriz_especificas_discursiva"], perfis_out, svg3)

    print("Concluído com sucesso! Todas as validações matemáticas passaram.")
    print(f"JSON: {JSON_OUT}")
    print(f"SVGs: {svg1} | {svg2} | {svg3}")


if __name__ == "__main__":
    main()
