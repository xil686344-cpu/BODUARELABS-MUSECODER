[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](README.de.md)

# MuseCoder

Agent de coding personnel, local-first, pour macOS Monterey et versions suivantes. Il travaille sur un dépôt déjà présent sur ton Mac, demande à un modèle Ollama local de planifier et proposer des modifications, montre un diff avant d'appliquer, n'exécute que des commandes explicitement approuvées, et peut créer des commits Git et pousser après confirmation.

> **MVP initial :** ce dépôt est public pendant sa construction, à la demande du propriétaire. N'y mets ni identifiants, ni code privé, ni données personnelles, ni logs de modèles. L'app est pensée pour des dépôts locaux ; elle ne téléverse aucun fichier projet vers GitHub sauf push explicite.

## Démo

![demo](docs/demo-fr.gif)

![screenshot](docs/screenshot-fr.png)

*Exécution réelle : `musecoder.py --help` et les 6 tests de sécurité,
vraiment exécutés dans un sandbox de test. Le flux complet (plan → patch →
test → commit → push) exige Ollama et ton dépôt sur un Mac.*

## Ce qu'il fait

- Parle à Ollama sur `http://127.0.0.1:11434` via son API chat locale.
- Lit les fichiers texte du workspace choisi et exclut secrets courants, binaires, dépendances et dossiers de build.
- Demande au modèle un plan JSON et les modifications proposées ; valide chaque chemin et exige une approbation avant d'écrire.
- Affiche un diff unifié et crée une sauvegarde datée avant d'appliquer.
- Exécute une petite allowlist de commandes de test uniquement après confirmation.
- Crée commits et push uniquement après confirmation séparée. Le push utilise le credential helper Git déjà configuré sur le Mac ou la CLI GitHub ; dans ce MVP MuseCoder ne stocke aucun token.
- Garde réglages et logs sur le Mac ; ni analytics ni repli cloud.

## Compatibilité Monterey

Le cœur est du Python stdlib uniquement et vise Python 3.9+ sur macOS 12 Monterey. Ollama doit être installé et lancé séparément. L'app ne suppose pas que la FirePro D500 serve à l'inférence ; utilise l'inférence CPU sauf confirmation de ton setup Ollama. La compatibilité réelle dépend de ton build macOS et Python.

## Démarrage rapide

```bash
git clone https://github.com/xil686344-cpu/BODUARELABS-MUSECODER.git
cd BODUARELABS-MUSECODER
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m unittest discover -s tests -v
```

Installe et lance Ollama séparément, puis télécharge un modèle de code adapté à ta machine. Vérifie les modèles avec `ollama list`. Configure un workspace en copiant l'exemple :

```bash
cp config.example.json config.json
```

Mets `workspace` sur le chemin absolu d'un dépôt **de test** et `model` sur un modèle présent dans `ollama list`. Lance l'agent :

```bash
python musecoder.py
```

Pour la première exécution, laisse le push Git désactivé et teste le flux sur un dépôt jetable. Jamais `--yes` sur des projets importants.

## Flux et sécurité

1. Saisis une demande de modification.
2. MuseCoder lit les fichiers pertinents et demande à Ollama plan et proposition de patch.
3. Relis le plan et les modifications proposées.
4. Approuve l'application ; une sauvegarde est d'abord créée.
5. Approuve l'exécution des tests séparément.
6. Relis `git diff` ; approuve commit et push séparément.

MuseCoder n'exécute pas de commandes shell arbitraires générées par le modèle. La première version utilise une interface terminal au lieu de contrôler un éditeur par coordonnées écran. Les intégrations GUI/éditeur pourront être ajoutées ensuite sans faire de l'automatisation par captures la source de vérité.

## Authentification GitHub

Ce MVP utilise le credential helper Git déjà configuré sur le Mac ou la CLI `gh`. Il ne demande délibérément aucun token dans le chat et n'en stocke aucun dans les fichiers projet. Configure et vérifie l'authentification GitHub de ton côté (p. ex. `gh auth login`) et limite l'accès au seul dépôt vers lequel tu veux pousser. Les push sont toujours confirmés interactivement.

## Configuration

Voir `config.example.json`. Le chemin du workspace local est obligatoire. Les défauts sont conservateurs : petit contexte, approbations explicites, pas de push automatique, Ollama uniquement. `config.json` est ignoré par Git.

## Limites

- MVP terminal ; ni éditeur graphique, ni contrôle visuel, ni fonctions multi-utilisateurs, ni paiements, ni repli cloud.
- Un modèle local peut faire des modifications erronées. Relis diffs et tests avant de commiter.
- Le support des commandes de test est volontairement étroit ; ajoute des commandes seulement après en avoir évalué les implications de sécurité.
- Ce projet n'a pas encore tourné sur le Mac Pro du propriétaire. Vérifie la compatibilité Monterey, Python et Ollama sur cette machine avant de t'y fier.

## Monterey sur Mac Pro 2013 (Trashcan) : TIPS et SOLUTIONS

Pensé pour ce Mac : **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6 cœurs, 64 Go de RAM, double AMD FirePro D500 — sous macOS Monterey (12.x)**, le dernier macOS officiel pour cette machine. Catalina reste pris en charge : ci-dessous des notes pour Monterey.

- **Ollama local** : `ollama pull qwen2.5-coder:7b` — avec 64 Go ça tourne en CPU sans souci ; l'endpoint reste `http://127.0.0.1:11434`. La première réponse est lente, c'est normal.
- **Python/venv** : `python3 -m venv .venv && source .venv/bin/activate` avec Python Intel de python.org (pas celui du système).
- **Clés et droits** : uniquement dans `config` local ou env, jamais dans le dépôt ; GitHub retire le bit exécutable → `chmod +x *.sh` si besoin.

## Licence

MIT. Voir `LICENSE`.

<p align="center">BoduareLabs ©</p>
