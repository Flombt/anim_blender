#!/usr/bin/env python3
"""Vérifier la mémoire et quelques méthodes locales. Aucune installation ni publication."""
import argparse
from fractions import Fraction
from hashlib import file_digest
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MEM = ROOT / "memoire"
CONTROL_COUNTS = {"BASE": 2, "DIA": 3, "CHU": 6, "CAM": 4, "GES": 5, "REG": 3,
                  "FPS": 3, "SON": 2, "FIN": 3, "TEM": 3, "LUM": 5}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def grid(a, b):
    require(1 <= a <= b, "Bornes incohérentes")
    return 4*a - 3, 4*b


def original(a, b):
    require(1 <= a <= b, "Bornes incohérentes")
    return (a - 1) // 4 + 1, (b - 1) // 4 + 1


def check_state():
    state = json.loads((MEM / "ETAT.json").read_text(encoding="utf-8"))
    clock = state["cadence"]
    require(clock["cible_native"] == 120 and clock["base_historique"] == 30
            and clock["images_historiques"] == 1728
            and clock["images_cibles_si_duree_confirmee"] == 6912
            and Fraction(str(clock["duree_historique_secondes"])) == Fraction(1728, 30),
            "Horloges incohérentes. Revoir D01.")
    for key in ("phase", "objectif_immediat", "prochaine_action", "dernier_jalon"):
        require(isinstance(state[key], str) and state[key].strip(), "Champ requis — " + key)
    version = state["derniere_version_saine"]
    require(isinstance(version, dict) and all(isinstance(version[k], str) and version[k].strip()
            for k in ("alias", "statut", "preuve", "motif")), "Dernière version incomplète.")
    journal = (MEM / "JOURNAL.md").read_text(encoding="utf-8")
    headings = re.findall(r"^## (M\d+) · ", journal, re.M)
    require(headings and headings[0] == state["dernier_jalon"]
            and len(headings) == len(set(headings)), "Vérifier le dernier jalon.")
    decisions = (MEM / "DECISIONS.md").read_text(encoding="utf-8")
    known = re.findall(r"^\| (D\d+) \|", decisions, re.M)
    active = state["actifs"]
    require(isinstance(active, list) and active and len(active) == len(set(active))
            and all(known.count(d) == 1 for d in active), "Décisions actives absentes ou ambiguës.")


def check_plans(controls):
    plans = (MEM / "PLANS.md").read_text(encoding="utf-8")
    rows = [line.split("|") for line in plans.splitlines() if line.startswith("| **SH")]
    require(len(rows) == 32, "Vérifier les 32 fenêtres de conception.")
    first = 1
    windows = {}
    for i, row in enumerate(rows, 1):
        a, b = map(int, row[3].strip().split("–"))
        x, y = map(int, row[4].strip().split("–"))
        seconds = tuple(Fraction(t) for t in row[2].strip().replace(",", ".").split("–"))
        name = f"SH{i*10:03d}"
        require(row[1].startswith(f" **{name}** · ") and first == a and grid(a, b) == (x, y)
                and seconds == (Fraction(a-1, 30), Fraction(b, 30)), "Horloge de " + name)
        windows[name] = (a, b)
        first = b + 1
    require(first == 1729 and grid(1, 1728) == (1, 6912), "Durée de conception incohérente.")
    cuts = [line.split("|") for line in plans.splitlines() if line.startswith("| SH")]
    extra = {"SH095", "SH135", "SH145", "SH175", "SH205", "SH265", "SH325"}
    require([row[1].strip() for row in cuts] == sorted(set(windows) | extra),
            "Vérifier la liste ordonnée des segments Accord.")
    first = 1
    for row in cuts:
        name, bounds, alias, shared = (cell.strip() for cell in row[1:5])
        a, b = map(int, bounds.split("–"))
        overlap = [k for k, (x, y) in windows.items() if x <= b and a <= y]
        require(alias == "C" + name[2:] and len(row) == 7
                and set(row[5].strip().split(", ")) <= controls
                and a == first and b >= a and shared.split(", ") == overlap, "Segment " + name)
        first = b + 1
    require(first == 1729, "Couverture de la base Accord incomplète.")
    return len(windows), len(cuts)


def check_docs():
    for filename in ["README.md", "AGENTS.md", "memoire/ACQUIS.md",
                     "outils/test_blender.py", ".gitignore"]:
        require((ROOT / filename).stat().st_size > 0, "Fichier vide ou absent — " + filename)
    check_state()
    require(grid(56, 80) == (221, 320) and original(221, 320) == (56, 80)
            and original(56, 80) == (14, 20), "Échec de la conversion de contrôle.")
    ids = re.findall(r"^\| ([A-Z]{3,4}\d{2}) \|", (MEM / "CONTROLES.md").read_text(encoding="utf-8"), re.M)
    required = {f"{key}{n:02d}" for key, count in CONTROL_COUNTS.items() for n in range(1, count+1)}
    require(len(ids) == len(set(ids)) and required <= set(ids), "Registre ambigu ou incomplet.")
    windows, cuts = check_plans(set(ids))
    cat = (ROOT / "outils/CATALOGUE.md").read_text(encoding="utf-8")
    tools = re.findall(r"^### (T\d+) · ", cat, re.M)
    require(len(tools) == len(set(tools)) and {f"T{i:02d}" for i in range(1, 58)} <= set(tools),
            "Catalogue incomplet ou ambigu.")
    return {"fenetres_historiques": windows, "segments_accord": cuts,
            "controles": len(ids), "outils_catalogues": len(tools),
            "source_56_80_vers_120": grid(56, 80), "cible_56_80_vers_source": original(56, 80)}


def run(args, timeout=90):
    binary = shutil.which(str(args[0]))
    require(binary is not None, "Exécutable absent — " + str(args[0]))
    env = os.environ.copy()
    env.pop("FFREPORT", None)
    env.pop("VOL_LIBRE_REF_SHA256", None)
    proc = subprocess.run([binary, *args[1:]], capture_output=True, timeout=timeout, env=env)
    if proc.returncode:
        raise ValueError(f"{Path(binary).name} a échoué avec le code {proc.returncode}. "
                         + proc.stderr.decode("utf-8", "replace")[-350:])
    return proc.stdout.decode("utf-8", "replace")


def check_frames(text):
    require(re.search(r"^#tb 0:\s*1/30\s*$", text, re.M), "Base de temps inattendue.")
    rows = [line.split(",") for line in text.splitlines() if line and not line.startswith("#")]
    require(len(rows) == 31, "Marge de décodage incorrecte.")
    digests = []
    for expected, row in enumerate(rows, 52):
        require(len(row) == 6 and int(row[0]) == 0 and int(row[2]) == expected
                and int(row[3]) == 1 and int(row[4]) > 0 and re.fullmatch("[0-9a-f]{64}", row[5].strip()),
                "Trame inattendue à l’image " + str(expected + 1))
        digests.append(row[5].strip())
    return [[i, i+1] for i, (a, b) in enumerate(zip(digests, digests[1:]), 53) if a == b]


def check_video(path):
    expected = os.environ.get("VOL_LIBRE_REF_SHA256", "").strip().lower()
    require(re.fullmatch("[a-f0-9]{64}", expected), "Renseigner VOL_LIBRE_REF_SHA256 depuis la fiche privée.")
    path = path.resolve(strict=True)
    require(path.is_file(), "Renseigner le fichier de référence local.")
    with path.open("rb") as stream:
        require(file_digest(stream, "sha256").hexdigest() == expected,
                "Autre version du média. Refaire le relevé des temps et conserver les résultats séparément.")
    raw = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames", "-show_streams",
               "-show_entries", "stream=time_base:frame=pts", "-of", "json", str(path)])
    data = json.loads(raw)
    tb = Fraction(data["streams"][0]["time_base"])
    times = [int(f["pts"])*tb for f in data["frames"]]
    require(len(times) == 1853 and all(t == Fraction(i, 30) for i, t in enumerate(times)),
            "La grille des temps du média a changé.")
    text = run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-map", "0:v:0", "-an",
                "-vf", "trim=start_frame=52:end_frame=83",
                "-fps_mode", "passthrough", "-f", "framehash", "-hash", "sha256", "pipe:1"])
    return {"images_decodees": len(times), "pas_exact_s": str(times[1]-times[0]),
            "plage_avec_marge": [53, 83], "nombre_avec_marge": 31, "utiles": 25,
            "paires_identiques": check_frames(text),
            "limite": "Contrôle de présentation et de décodage, sans verdict artistique."}


def check_blender(binary):
    log = run([binary, "--background", "--factory-startup", "--offline-mode", "--disable-autoexec",
               "--python-exit-code", "1", "--python", str(ROOT / "outils/test_blender.py"),
               "--", "--test-vol-libre"])
    lines = [line for line in log.splitlines() if line.startswith("VOL_LIBRE_TEST=")]
    require(len(lines) == 1, "Blender n’a pas confirmé le test. Vérifier les options de cette version.")
    report = json.loads(lines[0].split("=", 1)[1])
    require(isinstance(report, dict) and re.fullmatch(r"\d+\.\d+\.\d+(?: (?:Alpha|Beta|Release Candidate))?", report["blender"])
            and report["type"] == "synthétique en mémoire uniquement"
            and report["instants"] == 5 and report["palier_detecte_et_retabli"] is True
            and report["action_et_contrainte"] is True
            and report["projection_centre_et_direction"] is True, "Rapport Blender incomplet.")
    for key, target in (("derive_locale", 0), ("erreur_courbe", 0), ("glissement_detecte_unites_scene", 0.05)):
        value = report[key]
        require(type(value) in (float, int) and math.isfinite(value) and value >= 0
                and abs(value - target) < 1e-5, "Mesure synthétique incorrecte — " + key)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, help="Fichier MP4 original. Utilise ffprobe et FFmpeg.")
    parser.add_argument("--blender", help="Nom ou chemin du binaire pour le test isolé en mémoire.")
    args = parser.parse_args()
    checks = [("documents", check_docs)]
    if args.reference:
        checks.append(("reference", lambda: check_video(args.reference)))
    if args.blender:
        checks.append(("blender", lambda: check_blender(args.blender)))
    report = {}
    failed = False
    for name, check in checks:
        try:
            report[name] = {"etat": "réussi", "preuves": check()}
        except (ValueError, KeyError, TypeError, OSError, IndexError, ZeroDivisionError, subprocess.SubprocessError) as exc:
            failed = True
            report[name] = {"etat": "à vérifier", "raison_locale": str(exc)}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
