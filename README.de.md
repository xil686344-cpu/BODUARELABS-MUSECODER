[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · 🇩🇪 **Deutsch**

# MuseCoder

Persönlicher, local-first Coding-Agent für macOS Monterey und neuer. Er arbeitet auf einem Repository, das bereits auf deinem Mac liegt, bittet ein lokales Ollama-Modell um Planung und Änderungsvorschläge, zeigt einen Diff vor dem Anwenden, führt nur ausdrücklich freigegebene Befehle aus und kann nach Bestätigung Git-Commits erstellen und pushen.

> **Frühes MVP:** Dieses Repository ist auf Wunsch des Eigentümers öffentlich, während es gebaut wird. Lege keine Zugangsdaten, privaten Code, persönliche Daten oder Modell-Logs in dieses Repository. Die App ist für lokale Repositories gedacht; sie lädt keine Projektdateien zu GitHub hoch, außer bei ausdrücklichem Push.

## Demo

![demo](docs/demo-de.gif)

![screenshot](docs/screenshot-de.png)

*Echte Ausführung: `musecoder.py --help` und die 6 Sicherheitstests, wirklich
in einer Test-Sandbox ausgeführt. Der komplette Ablauf (Plan → Patch → Test →
Commit → Push) braucht Ollama und dein Repository auf einem Mac.*

## Was er tut

- Spricht mit Ollama unter `http://127.0.0.1:11434` über dessen lokale Chat-API.
- Liest Textdateien im gewählten Workspace und schließt gängige Secrets, Binärdateien, Abhängigkeiten und Build-Ordner aus.
- Bittet das Modell um einen JSON-Plan und Änderungsvorschläge; validiert jeden Pfad und verlangt Freigabe vor dem Schreiben.
- Zeigt einen Unified-Diff und erstellt vor dem Anwenden ein Backup mit Zeitstempel.
- Führt eine kleine Allowlist von Testbefehlen nur nach Bestätigung aus.
- Erstellt Commits und Pushes nur nach separater Bestätigung. Push nutzt den bereits konfigurierten Git-Credential-Helper deines Macs oder die GitHub-CLI; in diesem MVP speichert MuseCoder keinen Token.
- Hält Einstellungen und Logs auf dem Mac; keine Analytics, kein Cloud-Fallback.

## Monterey-Kompatibilität

Der Kern ist reines Stdlib-Python und zielt auf Python 3.9+ unter macOS 12 Monterey. Ollama muss separat installiert und gestartet werden. Die App setzt nicht voraus, dass die FirePro D500 für Inferenz taugt; nutze CPU-Inferenz, sofern dein Ollama-Setup nichts anderes bestätigt. Die tatsächliche Kompatibilität hängt von deinem macOS- und Python-Build ab.

## Schnellstart

```bash
git clone https://github.com/xil686344-cpu/BODUARELABS-MUSECODER.git
cd BODUARELABS-MUSECODER
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m unittest discover -s tests -v
```

Installiere und starte Ollama separat, lade dann ein Code-Modell, das zu deiner Maschine passt. Prüfe Modelle mit `ollama list`. Richte einen Workspace ein, indem du das Beispiel kopierst:

```bash
cp config.example.json config.json
```

Setze `workspace` auf den absoluten Pfad eines **Test**-Repositorys und `model` auf ein Modell aus `ollama list`. Starte den Agenten:

```bash
python musecoder.py
```

Lasse beim ersten Lauf Git-Push deaktiviert und teste den Ablauf auf einem Wegwerf-Repository. Niemals `--yes` auf wichtigen Projekten.

## Ablauf und Sicherheit

1. Coding-Wunsch eingeben.
2. MuseCoder liest relevante Workspace-Dateien und bittet Ollama um Plan und Patch-Vorschlag.
3. Plan und vorgeschlagene Änderungen prüfen.
4. Anwenden freigeben; vorher wird ein Backup erstellt.
5. Testausführung separat freigeben.
6. `git diff` prüfen; Commit und Push separat freigeben.

MuseCoder führt keine beliebigen, vom Modell erzeugten Shell-Befehle aus. Die erste Version nutzt ein Terminal-Interface, statt einen Editor über Bildschirmkoordinaten zu steuern. GUI-/Editor-Integration kann später folgen, ohne Screenshot-Automatisierung zur Quelle der Wahrheit zu machen.

## GitHub-Authentifizierung

Dieses MVP nutzt den bereits konfigurierten Git-Credential-Helper deines Macs oder die `gh`-CLI. Es fragt bewusst keinen Personal Access Token im Chat ab und speichert keinen in Projektdateien. Richte die GitHub-Authentifizierung selbst ein und verifiziere sie (z. B. `gh auth login`) und beschränke den Zugriff auf das eine Repository, auf das du pushen willst. Pushes werden immer interaktiv bestätigt.

## Konfiguration

Siehe `config.example.json`. Der lokale Workspace-Pfad ist Pflicht. Die Defaults sind konservativ: kleiner Kontext, ausdrückliche Freigaben, kein automatischer Push, nur Ollama. `config.json` wird von Git ignoriert.

## Grenzen

- Terminal-MVP; kein grafischer Editor, keine visuelle Steuerung, keine Mehrbenutzerfunktionen, keine Abrechnung, kein Cloud-Fallback.
- Ein lokales Modell kann fehlerhafte Edits machen. Diffs und Tests vor dem Commit prüfen.
- Testbefehls-Support ist absichtlich eng; Befehle erst nach Prüfung der Sicherheitsfolgen hinzufügen.
- Dieses Projekt lief noch nicht auf dem Mac Pro des Eigentümers. Prüfe Monterey-, Python- und Ollama-Kompatibilität auf dieser Maschine, bevor du dich darauf verlässt.

## Monterey auf Mac Pro 2013 (Trashcan): TIPPS und WORKAROUNDS

Gedacht für diesen Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-Kern-Xeon, 64 GB RAM, doppelte AMD FirePro D500 — mit macOS Monterey (12.x)**, dem letzten offiziellen macOS für dieses Gerät. Catalina wird weiterhin unterstützt: unten zusätzliche Hinweise für Monterey.

- **Lokales Ollama**: `ollama pull qwen2.5-coder:7b` — mit 64 GB läuft es problemlos auf CPU; Endpoint bleibt `http://127.0.0.1:11434`. Die erste Antwort ist langsam, das ist normal.
- **Python/venv**: `python3 -m venv .venv && source .venv/bin/activate` mit Intel-Python von python.org (nicht System-Python).
- **Schlüssel und Rechte**: nur in lokaler `config` oder env, nie im Repo; GitHub-Dateien verlieren das Ausführungsrecht → ggf. `chmod +x *.sh`.

## Lizenz

MIT. Siehe `LICENSE`.

<p align="center">BoduareLabs ©</p>
