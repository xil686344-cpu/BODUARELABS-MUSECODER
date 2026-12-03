[🇬🇧 English](README.md) · 🇮🇹 **Italiano** · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# MuseCoder

Agente di coding personale, local-first, per macOS Monterey e successivi. Lavora su un repository già presente sul tuo Mac, chiede a un modello Ollama locale di pianificare e proporre modifiche, mostra un diff prima di applicare, esegue solo comandi esplicitamente approvati, e può creare commit Git e push dopo conferma.

> **MVP iniziale:** questo repository è pubblico mentre è in costruzione, su richiesta del proprietario. Non inserire credenziali, codice privato, dati personali o log dei modelli in questo repository. L'app è pensata per lavorare su repository locali; non carica file di progetto su GitHub salvo push esplicito.

## Demo

![demo](docs/demo-it.gif)

![screenshot](docs/screenshot-it.png)

*Esecuzione reale: `musecoder.py --help` e i 6 test di sicurezza, eseguiti
davvero in una sandbox di prova. Il flusso completo (piano → patch → test →
commit → push) richiede Ollama e il tuo repository su un Mac.*

## Cosa fa

- Parla con Ollama su `http://127.0.0.1:11434` usando la sua API chat locale.
- Legge file di testo nel workspace scelto ed esclude segreti comuni, binari, dipendenze e cartelle di build.
- Chiede al modello un piano JSON e le modifiche proposte; valida ogni percorso e richiede approvazione prima di scrivere.
- Mostra un diff unificato e crea un backup datato prima di applicare.
- Esegue una piccola allowlist di comandi di test solo dopo conferma.
- Crea commit e push solo dopo conferma separata. Il push usa il credential helper Git già configurato sul Mac o la GitHub CLI; in questo MVP MuseCoder non salva alcun token.
- Tiene impostazioni e log sul Mac; niente analytics né fallback cloud.

## Compatibilità Monterey

Il nucleo è Python solo-stdlib e punta a Python 3.9+ su macOS 12 Monterey. Ollama va installato e avviato a parte. L'app non dà per scontato che la FirePro D500 sia supportata per l'inferenza; usa inferenza CPU salvo conferma dal tuo setup Ollama. La compatibilità reale dipende dalla tua build di macOS e Python.

## Avvio rapido

```bash
git clone https://github.com/xil686344-cpu/BODUARELABS-MUSECODER.git
cd BODUARELABS-MUSECODER
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m unittest discover -s tests -v
```

Installa e avvia Ollama a parte, poi scarica un modello di codice adatto alla tua macchina. Controlla i modelli con `ollama list`. Configura un workspace copiando l'esempio:

```bash
cp config.example.json config.json
```

Imposta `workspace` sul percorso assoluto di un repository **di prova** e `model` su un modello presente in `ollama list`. Avvia l'agente:

```bash
python musecoder.py
```

Alla prima esecuzione lascia il push Git disabilitato e prova il flusso su un repository usa-e-getta. Mai `--yes` su progetti importanti.

## Flusso e sicurezza

1. Inserisci una richiesta di modifica.
2. MuseCoder legge i file pertinenti e chiede a Ollama piano e proposta di patch.
3. Rivedi piano e modifiche proposte.
4. Approva l'applicazione; prima viene creato un backup.
5. Approva l'esecuzione dei test separatamente.
6. Rivedi `git diff`; approva commit e push separatamente.

MuseCoder non esegue comandi shell arbitrari generati dal modello. La prima versione usa un'interfaccia terminale invece di controllare un editor via coordinate schermo. Integrazioni GUI/editor si potranno aggiungere dopo senza fare dell'automazione via screenshot la fonte di verità.

## Autenticazione GitHub

Questo MVP usa il credential helper Git già configurato sul Mac o la CLI `gh`. Deliberatamente non chiede token in chat né li salva nei file di progetto. Configura e verifica l'autenticazione GitHub in autonomia (es. `gh auth login`) e limita l'accesso al solo repository su cui vuoi pushare. I push sono sempre confermati in modo interattivo.

## Configurazione

Vedi `config.example.json`. Il percorso del workspace locale è obbligatorio. I default sono conservativi: contesto piccolo, approvazioni esplicite, niente push automatico, solo Ollama. `config.json` è ignorato da Git.

## Limiti

- MVP da terminale; niente editor grafico, controllo visuale, funzioni multiutente, pagamenti o fallback cloud.
- Un modello locale può fare modifiche errate. Rivedi diff e test prima di committare.
- Il supporto ai comandi di test è volutamente ristretto; aggiungi comandi solo dopo averne valutato le implicazioni di sicurezza.
- Questo progetto non è ancora stato eseguito sul Mac Pro del proprietario. Verifica compatibilità Monterey, Python e Ollama su quella macchina prima di farci affidamento.

## Monterey su Mac Pro 2013 (Trashcan): TIPS e WORKAROUND

Pensato per questo Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6-core, 64 GB di RAM, doppia AMD FirePro D500 — con macOS Monterey (12.x)**, l'ultimo macOS ufficiale per questa macchina. Catalina resta supportata: sotto trovi note aggiuntive per Monterey.

- **Ollama in locale**: `ollama pull qwen2.5-coder:7b` — con 64 GB gira in CPU senza problemi; l'endpoint resta `http://127.0.0.1:11434`. La prima risposta è lenta, è normale.
- **Python/venv**: `python3 -m venv .venv && source .venv/bin/activate` con Python python.org Intel (non quello di sistema).
- **Chiavi e permessi**: solo in `config` locale o env, mai nel repo; i file da GitHub perdono l'exec bit → `chmod +x *.sh` se serve.

## Licenza

MIT. Vedi `LICENSE`.

<p align="center">BoduareLabs ©</p>
