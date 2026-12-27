#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera TCE_GO_22_Dias_Google_Agenda.ics (RFC 5545, America/Sao_Paulo) e
importar_google_agenda.html com instruções em 3 cliques + botões diretos para Google Agenda.
Cobre 27/12/2026 até 17/01/2027 (22 dias) em 3 fases de alta performance.
"""
from __future__ import annotations

import datetime as dt
import html
import urllib.parse
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

VTIMEZONE_SP = """BEGIN:VTIMEZONE
TZID:America/Sao_Paulo
BEGIN:STANDARD
TZOFFSETFROM:-0300
TZOFFSETTO:-0300
TZNAME:BRT
DTSTART:19700101T000000
END:STANDARD
END:VTIMEZONE"""


def esc_ics(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def fold_line(line: str, limit: int = 75) -> str:
    encoded = line.encode("utf-8")
    if len(encoded) <= limit:
        return line
    parts = []
    cur = ""
    cur_len = 0
    for ch in line:
        ch_len = len(ch.encode("utf-8"))
        if cur_len + ch_len > (limit if not parts else limit - 1):
            parts.append(cur)
            cur = " " + ch
            cur_len = 1 + ch_len
        else:
            cur += ch
            cur_len += ch_len
    if cur:
        parts.append(cur)
    return "\r\n".join(parts)


def make_gcal_url(title: str, start: dt.datetime, end: dt.datetime, details: str) -> str:
    # BRT = UTC-03:00 → convert to UTC for universal link compatibility
    start_utc = start + dt.timedelta(hours=3)
    end_utc = end + dt.timedelta(hours=3)
    dates = f"{start_utc.strftime('%Y%m%dT%H%M%SZ')}/{end_utc.strftime('%Y%m%dT%H%M%SZ')}"
    params = {
        "action": "TEMPLATE",
        "text": title,
        "dates": dates,
        "details": details,
        "ctz": "America/Sao_Paulo",
    }
    return "https://calendar.google.com/calendar/render?" + urllib.parse.urlencode(params)


PLAN_DAYS = [
    # (data, fase, foco_manha, bloco_especifica, caso_ou_simulado, revisao_noite)
    (dt.date(2026, 12, 27), "Fase 1 — Lacunas Peso 2", "Anki (35 novos + revisões): IA/RAG + Sistemas Agentivos", "IA/RAG, ML (métricas) e Eng. de Software Assistida por IA / MCP — 20 questões + erros", "Estudo de Caso #01 (IA com RAG e Agentes MCP) — 65 min, 30 linhas, método T-N-A-C", "Autoavaliação no Espelho FCC + 15 flashcards de Discursiva"),
    (dt.date(2026, 12, 28), "Fase 1 — Lacunas Peso 2", "Anki SM-2: revisões D+1 + Segurança da Informação", "Segurança da Info (CIDAN, Zero Trust, OWASP Top 10, ISO 27001/27002, Backup 3-2-1-1-0)", "Estudo de Caso #02 (Ransomware, PSI RA 17/2024 e LGPD) — 65 min", "Revisar Caderno de Erros + Mapa Mental Segurança/Legislação"),
    (dt.date(2026, 12, 29), "Fase 1 — Lacunas Peso 2", "Anki SM-2: revisões D+3 + Legislação Aplicada à TI", "LGPD (arts. 6º, 20, 23, 48), Lei 14.133/TIC (ETP/TR/SLA/lock-in), RA 17/2024, RN 13/2016", "Estudo de Caso #03 (Contratação TIC Lei 14.133 + COBIT/ITIL) — 65 min", "Flashcards das Resoluções TCE-GO (13/2016, 14/2024, 17/2024, 14/2025)"),
    (dt.date(2026, 12, 30), "Fase 1 — Lacunas Peso 2", "Anki SM-2: Engenharia de Software & Arquitetura", "Arquitetura (Camadas, SOA, Microsserviços, EDA), SOLID, GoF, UML/BPMN, Testes", "Estudo de Caso #04 (Monolito → Microsserviços + K8s + Observabilidade) — 65 min", "Mapa Mental Eng. Software & DevOps + correção de desvios gramaticais"),
    (dt.date(2026, 12, 31), "Fase 1 — Lacunas Peso 2", "Anki SM-2 (manhã mais leve): Banco de Dados", "Normalização, ACID/MVCC, PostgreSQL vs Oracle, Índices B-Tree/GIN, Redis/MongoDB, Vetoriais", "Estudo de Caso #05 (BD Híbrido + Tuning + HA + Embeddings) — 65 min", "Descanso parcial de réveillon — apenas revisão rápida Anki (20 min)"),
    (dt.date(2027, 1, 1), "Fase 1 — Lacunas Peso 2", "Anki SM-2 (tarde leve): DevOps & Entrega", "CI/CD, Git Flow vs Trunk-Based, Docker, Kubernetes (Probes/Secrets), OpenTelemetry, DORA", "Releitura ativa + reescrita do pior parágrafo dos Casos #01–#05", "Revisão leve de flashcards vencidos"),
    (dt.date(2027, 1, 2), "Fase 1 — Lacunas Peso 2", "Anki SM-2: SO, Redes e Nuvem", "PowerShell, AD/LDAP/Kerberos, HTTP/2 vs HTTP/3, Proxy/WAF/IDS/IPS, Nuvem Híbrida/FinOps", "Estudo de Caso #06 (APIs REST/GraphQL, OWASP e DevSecOps) — 65 min", "Caderno de Erros da semana + 2 questões Inglês Técnico"),
    (dt.date(2027, 1, 3), "Fase 1 — Lacunas Peso 2", "Anki SM-2: Desenvolvimento de Sistemas", "Big-O, POO/Funcional, Java, Python, TS/React/Node, GraphQL, REST, OpenAPI, Resiliência", "Estudo de Caso #07 (Lei Governo Digital 14.129 + ICP-Brasil + ISO 38500) — 65 min", "Balanço da Fase 1: checar evolução no App PWA (meta ≥ 35/45 e Disc ≥ 74)"),
    # Fase 2
    (dt.date(2027, 1, 4), "Fase 2 — Simulados & Choque Discursivo", "Anki SM-2: revisão diária (30 min)", "SIMULADO #1 (45q Específicas Peso 2 cronometrado — 2h00)", "Estudo de Caso #08 (Infra Híbrida + AD/LDAP + Redes + IaC) — 65 min", "Correção cirúrgica do Simulado #1 + alimentar Caderno de Erros"),
    (dt.date(2027, 1, 5), "Fase 2 — Simulados & Choque Discursivo", "Anki SM-2: erros do Simulado #1", "Reforço nos 3 tópicos com menor % no Simulado #1 (2 blocos 50/10)", "Reescrever quesitos < 75% do Caso #08 + Espelho FCC", "Leitura técnica de Inglês (15 min) + 25 cards Discursiva"),
    (dt.date(2027, 1, 6), "Fase 2 — Simulados & Choque Discursivo", "Anki SM-2: revisões D+7/D+14", "Governança de TI (COBIT 2019 40 obj., ITIL v4, ISO 38500:2024, PMBOK 8ª ed.)", "Estudo de Caso #09 (PMBOK 8 + Scrum/Kanban + Requisitos + Testes) — 65 min", "Simulado rápido Conhecimentos Gerais (25q — manter 22–23/25!)"),
    (dt.date(2027, 1, 7), "Fase 2 — Simulados & Choque Discursivo", "Anki SM-2: revisão diária (30 min)", "SIMULADO #2 REALISTA (45q + Estudo de Caso #10 em 3h30 contínuas!)", "Estudo de Caso #10 (Eng. Software Assistida por IA e Compliance) — dentro do simulado", "Autocorreção rigorosa (Espelho FCC + contagem de linhas + gramática)"),
    (dt.date(2027, 1, 8), "Fase 2 — Simulados & Choque Discursivo", "Anki SM-2: revisões + novos cards de erros", "Revisão ativa dos erros do Simulado #2 (foco em IA, Segurança, BD e DevOps)", "Análise das Resoluções TCE-GO + LC 205/2025 + PDTI 2025–2026", "Mapa Mental Legislação + Flashcards de Norma Culta FCC"),
    (dt.date(2027, 1, 9), "Fase 2 — Simulados & Choque Discursivo", "Anki SM-2: revisão diária (30 min)", "Ciência de Dados, ML/XAI (SHAP/LIME), RAG evals e Estatística Aplicada", "Estudo de Caso #11 (Auditoria com ML, Métricas, Viés e XAI) — 65 min", "Revisar todos os conectivos e aberturas T-N-A-C"),
    (dt.date(2027, 1, 10), "Fase 2 — Simulados & Choque Discursivo", "Anki SM-2: revisão pesada D+14", "SIMULADO #3 COMPLETO — MODO DIA D (4h30 manhã: Gerais + Específicas + Caso #12)", "Estudo de Caso #12 (CETI, RA 14/2024, RA 14/2025, PDTI, COBIT) — dentro das 4h30", "Análise estatística no Simulador FCC do App (meta: ≥ 38/45, Disc ≥ 84)"),
    (dt.date(2027, 1, 11), "Fase 2 — Simulados & Choque Discursivo", "Anki SM-2: erros do Simulado #3", "Fechamento final das lacunas apontadas pelos 3 simulados", "Revisar os 3 melhores e os 3 piores casos escritos (estrutura e crase/vírgula)", "Consolidar folha-cola mental de normas/números"),
    # Fase 3
    (dt.date(2027, 1, 12), "Fase 3 — Revisão Espaçada de Alta Incidência", "Anki SM-2: revisões totais (45 min)", "Revisão Expressa: IA/RAG + Sistemas Agentivos/MCP + Banco Vetorial", "Mini-treino Discursiva (1 quesito de 10 linhas cronometrado em 20 min)", "Caderno de Erros — rodar só questões erradas anteriormente"),
    (dt.date(2027, 1, 13), "Fase 3 — Revisão Espaçada de Alta Incidência", "Anki SM-2: revisões totais (45 min)", "Revisão Expressa: Segurança (OWASP, Zero Trust, ISO 27001/27002) + LGPD + RA 17/2024", "Mini-treino Discursiva (Incidentes / Lei 14.133 — 20 min)", "Revisão rápida de Conhecimentos Gerais (Português FCC + Leg. Institucional)"),
    (dt.date(2027, 1, 14), "Fase 3 — Revisão Espaçada de Alta Incidência", "Anki SM-2: revisões totais (45 min)", "Revisão Expressa: DevOps (K8s, CI/CD, Observabilidade) + Redes (HTTP/3, AD/Kerberos)", "Reescrita rápida de 1 Estudo de Caso inédito / revisão de espelhos (55 min)", "Reforçar pegadinhas clássicas FCC (sigma/pi, include/extend, RPO/RTO)"),
    (dt.date(2027, 1, 15), "Fase 3 — Revisão Espaçada de Alta Incidência", "Anki SM-2: só cards difíceis/erros", "Revisão Expressa: COBIT 2019 (40 obj.), ITIL v4, ISO 38500:2024, PMBOK 8, Lei 14.129", "Revisão dos Mapas Mentais (8 mapas em voz alta — active recall)", "Checklist de documentos/caneta preta transparente/logística em Goiânia"),
    (dt.date(2027, 1, 16), "Véspera — Tapering Cognitivo", "Anki LEVE (máx. 30 min — só cards fáceis/normativos)", "Leitura leve dos 4 esqueletos T-N-A-C e do quarteto TCE-GO (13/16, 14/24, 17/24, 14/25)", "PARAR ESTUDOS ÀS 15H — descanso, hidratação e sono cedo!", "Dormir cedo (≥ 7h30–8h consolidam memória procedural e foco)"),
]


def build_events() -> list[dict]:
    events = []
    idx = 1
    for date_val, fase, manha, esp, caso, noite in PLAN_DAYS:
        # Bloco 1: Anki Manhã (08:00 - 09:00)
        events.append({
            "uid": f"tce-go-2027-{idx:03d}@antigravity.local",
            "title": f"[Anki] {manha[:55]}",
            "start": dt.datetime.combine(date_val, dt.time(8, 0)),
            "end": dt.datetime.combine(date_val, dt.time(8, 50)),
            "desc": f"{fase}\nProtocolo 50/10 — Revisão Espaçada SM-2.\n{manha}",
        })
        idx += 1
        # Bloco 2: Específicas Peso 2 (09:00 - 11:40) -> 3x Pomodoro 50/10
        end_h, end_m = (12, 30) if "SIMULADO #3" in esp else (11, 40)
        events.append({
            "uid": f"tce-go-2027-{idx:03d}@antigravity.local",
            "title": f"[Peso 2] {esp[:55]}",
            "start": dt.datetime.combine(date_val, dt.time(9, 0)),
            "end": dt.datetime.combine(date_val, dt.time(end_h, end_m)),
            "desc": f"{fase}\nFoco: Conhecimentos Específicos (Peso 2).\nUse blocos Pomodoro 50/10.\n{esp}",
        })
        idx += 1
        # Bloco 3: Estudo de Caso Discursivo (14:00 - 15:20) — exceto véspera após 15h e Simulado #3
        if date_val == dt.date(2027, 1, 16):
            events.append({
                "uid": f"tce-go-2027-{idx:03d}@antigravity.local",
                "title": "[Véspera] Revisão Leve + Parada às 15h",
                "start": dt.datetime.combine(date_val, dt.time(13, 30)),
                "end": dt.datetime.combine(date_val, dt.time(15, 0)),
                "desc": f"{fase}\n{caso}\n{noite}",
            })
            idx += 1
            continue
        if "SIMULADO #3" not in esp:
            events.append({
                "uid": f"tce-go-2027-{idx:03d}@antigravity.local",
                "title": f"[Discursiva] {caso[:52]}",
                "start": dt.datetime.combine(date_val, dt.time(14, 0)),
                "end": dt.datetime.combine(date_val, dt.time(15, 20)),
                "desc": f"{fase}\nPrática Deliberada — Método T-N-A-C (Anti-Marcar-X).\n{caso}",
            })
            idx += 1
        # Bloco 4: Caderno de Erros & Revisão Noite (18:30 - 19:50)
        if date_val != dt.date(2026, 12, 31):
            events.append({
                "uid": f"tce-go-2027-{idx:03d}@antigravity.local",
                "title": f"[Revisão] {noite[:55]}",
                "start": dt.datetime.combine(date_val, dt.time(18, 30)),
                "end": dt.datetime.combine(date_val, dt.time(19, 40)),
                "desc": f"{fase}\nFechamento diário e consolidação pré-sono.\n{noite}",
            })
            idx += 1

    # Dia D: 17/01/2027
    events.append({
        "uid": f"tce-go-2027-{idx:03d}@antigravity.local",
        "title": "DIA D — Prova TCE-GO TI (FCC) — Chegada e Checklist",
        "start": dt.datetime(2027, 1, 17, 6, 45),
        "end": dt.datetime(2027, 1, 17, 13, 0),
        "desc": (
            "PROVA TCE-GO — Técnico de Controle Externo (TI) — FCC\n"
            "• Duração: 4h30 unificadas (70 objetivas + 1 Estudo de Caso).\n"
            "• Gestão de tempo: 10 min leitura do caso → 2h10 objetivas (foco Peso 2!) → "
            "65 min rascunho + texto definitivo (25–30 linhas) → 30 min cartão-resposta → 35 min revisão.\n"
            "• Levar: documento oficial com foto, caneta esferográfica transparente preta, água sem rótulo, lanche leve.\n"
            "• Conferir local e horário exato de abertura dos portões no cartão de convocação oficial da FCC!"
        ),
    })
    return events


def write_ics(events: list[dict], out_path: Path) -> None:
    dtstamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Antigravity//TCE-GO TI 2027 Study Plan//PT-BR",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:TCE-GO TI 2027 (22 Dias)",
        "X-WR-TIMEZONE:America/Sao_Paulo",
        VTIMEZONE_SP,
    ]
    for ev in events:
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:{ev['uid']}",
            f"DTSTAMP:{dtstamp}",
            f"DTSTART;TZID=America/Sao_Paulo:{ev['start'].strftime('%Y%m%dT%H%M%S')}",
            f"DTEND;TZID=America/Sao_Paulo:{ev['end'].strftime('%Y%m%dT%H%M%S')}",
            fold_line(f"SUMMARY:{esc_ics(ev['title'])}"),
            fold_line(f"DESCRIPTION:{esc_ics(ev['desc'])}"),
            "STATUS:CONFIRMED",
            "BEGIN:VALARM",
            "TRIGGER:-PT15M",
            "ACTION:DISPLAY",
            fold_line(f"DESCRIPTION:Iniciando em 15 min: {esc_ics(ev['title'])}"),
            "END:VALARM",
            "END:VEVENT",
        ])
    lines.append("END:VCALENDAR")
    content = "\r\n".join(lines) + "\r\n"
    out_path.write_text(content, encoding="utf-8", newline="")


def write_import_html(events: list[dict], out_path: Path) -> None:
    rows = []
    # Highlight key events (Dia D + every day's Discursiva / Simulado)
    featured = [
        ev for ev in events
        if "DIA D" in ev["title"] or "[Discursiva]" in ev["title"] or "SIMULADO" in ev["title"] or "[Véspera]" in ev["title"]
    ]
    for ev in featured:
        gcal_url = make_gcal_url(ev["title"], ev["start"], ev["end"], ev["desc"])
        date_str = ev["start"].strftime("%d/%m/%Y %H:%M")
        end_str = ev["end"].strftime("%H:%M")
        rows.append(f"""
        <tr>
          <td><strong>{date_str}–{end_str}</strong></td>
          <td>{html.escape(ev['title'])}</td>
          <td><a class="btn" href="{html.escape(gcal_url)}" target="_blank" rel="noopener">Adicionar ao Google Agenda</a></td>
        </tr>""")

    page = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Importar Cronograma TCE-GO TI 2027 no Google Agenda</title>
<style>
  body {{ font-family: 'Segoe UI', Inter, sans-serif; background:#0d1117; color:#e6edf3; max-width:960px; margin:0 auto; padding:28px 18px; line-height:1.55; }}
  h1 {{ color:#38bdf8; margin-top:0; }}
  .card {{ background:#161b22; border:1px solid #30363d; border-radius:12px; padding:18px 22px; margin-bottom:20px; }}
  ol {{ padding-left:20px; }}
  li {{ margin-bottom:8px; }}
  .btn {{ display:inline-block; background:#0ea5e9; color:#fff; text-decoration:none; padding:6px 12px; border-radius:8px; font-weight:600; font-size:13px; }}
  .btn:hover {{ background:#0284c7; }}
  .btn-big {{ font-size:15px; padding:10px 18px; background:#22c55e; color:#052e16; }}
  table {{ width:100%; border-collapse:collapse; margin-top:10px; }}
  th, td {{ border-bottom:1px solid #30363d; padding:10px 8px; text-align:left; font-size:14px; }}
  th {{ color:#94a3b8; text-transform:uppercase; font-size:11px; letter-spacing:.05em; }}
  code {{ background:#0b1220; padding:2px 6px; border-radius:5px; color:#fbbf24; }}
</style>
</head>
<body>
  <h1>Importar Cronograma TCE-GO TI (22 Dias) no Google Agenda</h1>
  <div class="card">
    <h2>Opção 1 — Importar TUDO de uma vez (3 cliques — {len(events)} blocos com alarmes)</h2>
    <ol>
      <li>Abra <a class="btn" href="https://calendar.google.com/calendar/u/0/r/settings/export" target="_blank" rel="noopener">Google Agenda → Importar e Exportar</a>.</li>
      <li>Clique em <strong>Selecionar arquivo do computador</strong> e escolha <code>TCE_GO_22_Dias_Google_Agenda.ics</code> (nesta mesma pasta).</li>
      <li>Recomendado: crie antes uma agenda separada chamada <strong>"TCE-GO TI 2027"</strong> para poder ativar/desativar as cores, selecione-a e clique em <strong>Importar</strong>.</li>
    </ol>
    <p><a class="btn btn-big" href="TCE_GO_22_Dias_Google_Agenda.ics" download>Baixar TCE_GO_22_Dias_Google_Agenda.ics</a></p>
  </div>
  <div class="card">
    <h2>Opção 2 — Adicionar eventos-chave individualmente (Simulados, Discursivas e Dia D)</h2>
    <table>
      <thead><tr><th>Data / Horário (BRT)</th><th>Sessão</th><th>Ação</th></tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
  </div>
</body>
</html>"""
    out_path.write_text(page, encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    events = build_events()
    ics_path = OUT_DIR / "TCE_GO_22_Dias_Google_Agenda.ics"
    html_path = OUT_DIR / "importar_google_agenda.html"
    write_ics(events, ics_path)
    write_import_html(events, html_path)
    print(f"OK — {ics_path.name}: {len(events)} eventos gerados (27/12/2026 a 17/01/2027)")
    print(f"OK — {html_path.name} gerado")


if __name__ == "__main__":
    main()
