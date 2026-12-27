#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera 3 pacotes Anki (.apkg) válidos e 1 backup .tsv a partir de dados/flashcards_tce_go.json.
100% Python stdlib (sqlite3 + zipfile + json + hashlib).
"""
from __future__ import annotations

import hashlib
import html
import json
import os
import sqlite3
import tempfile
import time
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "dados" / "flashcards_tce_go.json"
OUT_DIR = BASE_DIR / "anki"

ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!#$%&()*+,-./:;<=>?@[]^_`{|}~"

MODEL_ID = 1766793600001
DECK_ROOT_ID = 1766793601000
DCONF_ID = 1


def make_guid(seed: str) -> str:
    digest = hashlib.sha256(seed.encode("utf-8")).digest()
    num = int.from_bytes(digest[:8], "big")
    chars = []
    for _ in range(10):
        num, rem = divmod(num, len(ALPHABET))
        chars.append(ALPHABET[rem])
    return "".join(chars)


def field_checksum(text: str) -> int:
    # Anki checksum: first 8 hex digits of sha1 of first field (stripped of HTML tags), as uint32
    digest = hashlib.sha1(text.strip().encode("utf-8")).hexdigest()[:8]
    return int(digest, 16)


def text_to_html(text: str) -> str:
    return html.escape(text).replace("\n", "<br>")


CSS = """
.card {
  font-family: 'Segoe UI', Inter, Arial, sans-serif;
  font-size: 17px;
  line-height: 1.5;
  text-align: left;
  color: #e6edf3;
  background-color: #0d1117;
  padding: 20px;
}
.nightMode .card, .card.night_mode {
  background-color: #0d1117;
  color: #e6edf3;
}
.badge {
  display: inline-block;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  padding: 3px 10px;
  border-radius: 999px;
  background: rgba(56, 189, 248, 0.16);
  color: #38bdf8;
  border: 1px solid rgba(56, 189, 248, 0.35);
  margin-bottom: 12px;
}
.badge-disc {
  background: rgba(245, 158, 11, 0.18);
  color: #fbbf24;
  border-color: rgba(245, 158, 11, 0.4);
}
.question {
  font-size: 19px;
  font-weight: 600;
  color: #f8fafc;
  line-height: 1.45;
}
hr#answer {
  border: none;
  border-top: 1px solid #30363d;
  margin: 18px 0;
}
.answer {
  font-size: 16px;
  color: #dbeafe;
  background: #161b22;
  border-left: 4px solid #22c55e;
  padding: 12px 14px;
  border-radius: 6px;
  margin-bottom: 14px;
}
.trap {
  font-size: 14.5px;
  color: #fde68a;
  background: rgba(245, 158, 11, 0.1);
  border: 1px solid rgba(245, 158, 11, 0.35);
  border-left: 4px solid #f59e0b;
  padding: 10px 14px;
  border-radius: 6px;
}
.trap-label {
  font-weight: 700;
  color: #fbbf24;
  text-transform: uppercase;
  font-size: 11px;
  letter-spacing: 0.05em;
  display: block;
  margin-bottom: 4px;
}
.meta {
  margin-top: 12px;
  font-size: 11.5px;
  color: #8b949e;
}
"""

QFMT = """
<div class="badge">{{Subdeck}}</div>
<div class="question">{{Frente}}</div>
"""

AFMT = """
{{FrontSide}}
<hr id="answer">
<div class="answer">{{Verso}}</div>
{{#PegadinhaFCC}}
<div class="trap">
  <span class="trap-label">Pegadinha / Dica FCC</span>
  {{PegadinhaFCC}}
</div>
{{/PegadinhaFCC}}
<div class="meta">TCE-GO TI 2027 • ID: {{CardID}}</div>
"""


def build_apkg(cards: list[dict], out_path: Path, deck_root_name: str) -> None:
    now_sec = int(time.time())
    now_ms = int(time.time() * 1000)

    # Map subdecks to deterministic deck IDs
    deck_names = sorted({f"{deck_root_name}::{c['subdeck']}" for c in cards})
    decks_dict = {
        "1": {
            "id": 1,
            "name": "Default",
            "mod": now_sec,
            "usn": -1,
            "lrnToday": [0, 0],
            "revToday": [0, 0],
            "newToday": [0, 0],
            "timeToday": [0, 0],
            "collapsed": False,
            "browserCollapsed": False,
            "desc": "",
            "dyn": 0,
            "conf": DCONF_ID,
            "extendNew": 0,
            "extendRev": 0,
        },
        str(DECK_ROOT_ID): {
            "id": DECK_ROOT_ID,
            "name": deck_root_name,
            "mod": now_sec,
            "usn": -1,
            "lrnToday": [0, 0],
            "revToday": [0, 0],
            "newToday": [0, 0],
            "timeToday": [0, 0],
            "collapsed": False,
            "browserCollapsed": False,
            "desc": "Baralho de alta incidência para TCE-GO (Edital 01/2026 - Banca FCC) — Especialidade TI.",
            "dyn": 0,
            "conf": DCONF_ID,
            "extendNew": 0,
            "extendRev": 0,
        },
    }
    deck_id_map: dict[str, int] = {}
    for idx, dname in enumerate(deck_names, start=1):
        did = DECK_ROOT_ID + idx
        deck_id_map[dname] = did
        decks_dict[str(did)] = {
            "id": did,
            "name": dname,
            "mod": now_sec,
            "usn": -1,
            "lrnToday": [0, 0],
            "revToday": [0, 0],
            "newToday": [0, 0],
            "timeToday": [0, 0],
            "collapsed": False,
            "browserCollapsed": False,
            "desc": f"Sub-baralho {dname} — TCE-GO TI 2027 (FCC).",
            "dyn": 0,
            "conf": DCONF_ID,
            "extendNew": 0,
            "extendRev": 0,
        }

    models_dict = {
        str(MODEL_ID): {
            "id": MODEL_ID,
            "name": "TCE-GO TI 2027 (FCC)",
            "type": 0,
            "mod": now_sec,
            "usn": -1,
            "sortf": 0,
            "did": DECK_ROOT_ID,
            "tmpls": [
                {
                    "name": "Card TCE-GO",
                    "ord": 0,
                    "qfmt": QFMT,
                    "afmt": AFMT,
                    "bqfmt": "",
                    "bafmt": "",
                    "did": None,
                    "bfont": "",
                    "bsize": 0,
                }
            ],
            "flds": [
                {"name": "Frente", "ord": 0, "sticky": False, "rtl": False, "font": "Arial", "size": 18, "media": []},
                {"name": "Verso", "ord": 1, "sticky": False, "rtl": False, "font": "Arial", "size": 16, "media": []},
                {"name": "PegadinhaFCC", "ord": 2, "sticky": False, "rtl": False, "font": "Arial", "size": 14, "media": []},
                {"name": "Subdeck", "ord": 3, "sticky": False, "rtl": False, "font": "Arial", "size": 12, "media": []},
                {"name": "CardID", "ord": 4, "sticky": False, "rtl": False, "font": "Arial", "size": 12, "media": []},
            ],
            "css": CSS,
            "latexPre": "",
            "latexPost": "",
            "latexsvg": False,
            "req": [[0, "any", [0]]],
        }
    }

    conf_dict = {
        "activeDecks": [1],
        "curDeck": 1,
        "newSpread": 0,
        "collapseTime": 1200,
        "timeLim": 0,
        "estTimes": True,
        "dueCounts": True,
        "curModel": str(MODEL_ID),
        "nextPos": 1,
        "sortType": "noteFld",
        "sortBackwards": False,
        "addToCur": True,
    }

    dconf_dict = {
        "1": {
            "id": 1,
            "name": "Default",
            "mod": now_sec,
            "usn": 0,
            "maxTaken": 60,
            "autoplay": True,
            "timer": 0,
            "replayq": True,
            "new": {
                "bury": False,
                "delays": [1, 10],
                "initialFactor": 2500,
                "ints": [1, 4, 7],
                "order": 1,
                "perDay": 35,
            },
            "rev": {
                "bury": False,
                "ease4": 1.3,
                "ivlFct": 1,
                "maxIvl": 21,
                "perDay": 200,
                "hardFactor": 1.2,
            },
            "lapse": {
                "delays": [10],
                "leechAction": 0,
                "leechFails": 6,
                "minInt": 1,
                "mult": 0.5,
            },
        }
    }

    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = Path(tmpdir) / "collection.anki2"
        conn = sqlite3.connect(str(db_path))
        cur = conn.cursor()

        cur.executescript(
            """
            CREATE TABLE col (
                id              integer primary key,
                crt             integer not null,
                mod             integer not null,
                scm             integer not null,
                ver             integer not null,
                dty             integer not null,
                usn             integer not null,
                ls              integer not null,
                conf            text not null,
                models          text not null,
                decks           text not null,
                dconf           text not null,
                tags            text not null
            );
            CREATE TABLE notes (
                id              integer primary key,
                guid            text not null,
                mid             integer not null,
                mod             integer not null,
                usn             integer not null,
                tags            text not null,
                flds            text not null,
                sfld            integer not null,
                csum            integer not null,
                flags           integer not null,
                data            text not null
            );
            CREATE TABLE cards (
                id              integer primary key,
                nid             integer not null,
                did             integer not null,
                ord             integer not null,
                mod             integer not null,
                usn             integer not null,
                type            integer not null,
                queue           integer not null,
                due             integer not null,
                ivl             integer not null,
                factor          integer not null,
                reps            integer not null,
                lapses          integer not null,
                left            integer not null,
                odue            integer not null,
                odid            integer not null,
                flags           integer not null,
                data            text not null
            );
            CREATE TABLE revlog (
                id              integer primary key,
                cid             integer not null,
                usn             integer not null,
                ease            integer not null,
                ivl             integer not null,
                lastIvl         integer not null,
                factor          integer not null,
                time            integer not null,
                type            integer not null
            );
            CREATE TABLE graves (
                usn             integer not null,
                oid             integer not null,
                type            integer not null
            );
            CREATE INDEX ix_notes_usn on notes (usn);
            CREATE INDEX ix_cards_usn on cards (usn);
            CREATE INDEX ix_revlog_usn on revlog (usn);
            CREATE INDEX ix_cards_nid on cards (nid);
            CREATE INDEX ix_cards_sched on cards (did, queue, due);
            CREATE INDEX ix_revlog_cid on revlog (cid);
            CREATE INDEX ix_notes_csum on notes (csum);
            """
        )

        cur.execute(
            "INSERT INTO col VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                1,
                now_sec,
                now_ms,
                now_ms,
                11,
                0,
                0,
                0,
                json.dumps(conf_dict, ensure_ascii=False),
                json.dumps(models_dict, ensure_ascii=False),
                json.dumps(decks_dict, ensure_ascii=False),
                json.dumps(dconf_dict, ensure_ascii=False),
                "{}",
            ),
        )

        for idx, c in enumerate(cards, start=1):
            nid = now_ms + idx * 2
            cid = nid + 1
            full_deck = f"{deck_root_name}::{c['subdeck']}"
            did = deck_id_map[full_deck]
            frente_html = text_to_html(c["frente"])
            verso_html = text_to_html(c["verso"])
            trap_html = text_to_html(c.get("pegadinha_fcc", ""))
            subdeck_html = html.escape(c["subdeck"])
            card_id_txt = html.escape(c["id"])
            flds = "\x1f".join([frente_html, verso_html, trap_html, subdeck_html, card_id_txt])
            tags_str = " " + " ".join(c.get("tags", [])) + " " if c.get("tags") else ""
            guid = make_guid(f"{deck_root_name}:{c['id']}")
            csum = field_checksum(frente_html)

            cur.execute(
                "INSERT INTO notes VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (nid, guid, MODEL_ID, now_sec, -1, tags_str, flds, frente_html, csum, 0, ""),
            )
            cur.execute(
                "INSERT INTO cards VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (cid, nid, did, 0, now_sec, -1, 0, 0, idx, 0, 0, 0, 0, 0, 0, 0, 0, ""),
            )

        conn.commit()
        conn.close()

        out_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(str(out_path), "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.write(str(db_path), arcname="collection.anki2")
            zf.writestr("media", "{}")


def write_tsv(cards: list[dict], out_path: Path) -> None:
    lines = [
        "#separator:tab",
        "#html:true",
        "#deck column:1",
        "#tags column:5",
    ]
    for c in cards:
        deck_name = f"TCE-GO TI 2027::{c['subdeck']}"
        frente = text_to_html(c["frente"]).replace("\t", " ")
        verso = text_to_html(c["verso"]).replace("\t", " ")
        trap = text_to_html(c.get("pegadinha_fcc", "")).replace("\t", " ")
        verso_full = f"{verso}<br><br><b>[Pegadinha FCC]</b> {trap}" if trap else verso
        tags = " ".join(c.get("tags", []))
        lines.append(f"{deck_name}\t{frente}\t{verso_full}\t{html.escape(c['subdeck'])}\t{tags}")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def validate_apkg(path: Path, expected_count: int) -> dict:
    with zipfile.ZipFile(str(path), "r") as zf:
        names = zf.namelist()
        assert "collection.anki2" in names and "media" in names, f"Arquivos faltando em {path}: {names}"
        with tempfile.TemporaryDirectory() as tmpdir:
            extracted = zf.extract("collection.anki2", tmpdir)
            conn = sqlite3.connect(extracted)
            cur = conn.cursor()
            n_notes = cur.execute("SELECT count(*) FROM notes").fetchone()[0]
            n_cards = cur.execute("SELECT count(*) FROM cards").fetchone()[0]
            decks_json = cur.execute("SELECT decks FROM col").fetchone()[0]
            models_json = cur.execute("SELECT models FROM col").fetchone()[0]
            decks = json.loads(decks_json)
            models = json.loads(models_json)
            conn.close()
    assert n_notes == expected_count and n_cards == expected_count, (
        f"Contagem divergente em {path.name}: notes={n_notes}, cards={n_cards}, esperado={expected_count}"
    )
    return {"file": path.name, "notes": n_notes, "cards": n_cards, "decks": len(decks), "models": len(models)}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cards = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    especificas = [c for c in cards if "Discursiva" not in c["subdeck"]]
    discursivas = [c for c in cards if "Discursiva" in c["subdeck"]]

    p_esp = OUT_DIR / "TCE_GO_TI_2027_Especificas.apkg"
    p_disc = OUT_DIR / "TCE_GO_TI_2027_Discursiva_EstudoDeCaso.apkg"
    p_full = OUT_DIR / "TCE_GO_TI_2027_Completo.apkg"
    p_tsv = OUT_DIR / "TCE_GO_TI_2027_Backup.tsv"

    build_apkg(especificas, p_esp, "TCE-GO TI 2027")
    build_apkg(discursivas, p_disc, "TCE-GO TI 2027")
    build_apkg(cards, p_full, "TCE-GO TI 2027")
    write_tsv(cards, p_tsv)

    report = [
        validate_apkg(p_esp, len(especificas)),
        validate_apkg(p_disc, len(discursivas)),
        validate_apkg(p_full, len(cards)),
    ]
    print("OK — Pacotes Anki gerados e validados:")
    for r in report:
        print(f"  {r['file']}: {r['notes']} notas / {r['cards']} cards / {r['decks']} decks")
    print(f"  {p_tsv.name}: {len(cards)} linhas + cabeçalho")


if __name__ == "__main__":
    main()
