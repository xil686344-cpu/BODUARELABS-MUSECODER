#!/usr/bin/env python3
"""Interactive CLI for the personal MuseCoder agent."""
import argparse
import sys
from musecoder.agent import load_config, run, setup_github_auth


def main() -> int:
    parser = argparse.ArgumentParser(description="MuseCoder: agente di coding personale con Ollama locale")
    parser.add_argument("goal", nargs="?", help="modifica richiesta in linguaggio naturale")
    parser.add_argument("--config", default="config.json", help="percorso configurazione JSON")
    parser.add_argument("--github-login", action="store_true", help="configura GitHub CLI con token inserito in input nascosto")
    args = parser.parse_args()
    try:
        if args.github_login:
            setup_github_auth()
            return 0
        cfg = load_config(args.config)
        goal = args.goal or input("Cosa vuoi cambiare nel repository? ").strip()
        if not goal:
            raise ValueError("Scrivi una richiesta non vuota")
        run(cfg, goal)
        return 0
    except KeyboardInterrupt:
        print("\nInterrotto.", file=sys.stderr)
        return 130
    except Exception as exc:
        print("Errore: %s" % exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
