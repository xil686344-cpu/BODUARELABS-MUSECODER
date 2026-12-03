[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · 🇪🇸 **Español** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# MuseCoder

Agente de coding personal, local-first, para macOS Monterey y posteriores. Trabaja sobre un repositorio ya presente en tu Mac, pide a un modelo Ollama local que planifique y proponga cambios, muestra un diff antes de aplicar, ejecuta solo comandos explícitamente aprobados, y puede crear commits Git y push tras confirmación.

> **MVP inicial:** este repositorio es público mientras está en construcción, a petición del propietario. No pongas credenciales, código privado, datos personales ni logs de modelos en este repositorio. La app está pensada para repositorios locales; no sube archivos del proyecto a GitHub salvo push explícito.

## Demo

![demo](docs/demo-es.gif)

![screenshot](docs/screenshot-es.png)

*Ejecución real: `musecoder.py --help` y los 6 tests de seguridad,
ejecutados de verdad en un sandbox de prueba. El flujo completo (plan →
parche → test → commit → push) requiere Ollama y tu repositorio en un Mac.*

## Qué hace

- Habla con Ollama en `http://127.0.0.1:11434` usando su API chat local.
- Lee archivos de texto del workspace elegido y excluye secretos comunes, binarios, dependencias y carpetas de build.
- Pide al modelo un plan JSON y los cambios propuestos; valida cada ruta y requiere aprobación antes de escribir.
- Muestra un diff unificado y crea una copia de seguridad fechada antes de aplicar.
- Ejecuta una pequeña allowlist de comandos de test solo tras confirmación.
- Crea commits y push solo tras confirmación separada. El push usa el credential helper Git ya configurado en el Mac o la CLI de GitHub; en este MVP MuseCoder no guarda ningún token.
- Mantiene ajustes y logs en el Mac; sin analíticas ni fallback a la nube.

## Compatibilidad Monterey

El núcleo es Python solo-stdlib y apunta a Python 3.9+ en macOS 12 Monterey. Ollama debe instalarse e iniciarse por separado. La app no da por sentado que la FirePro D500 sirva para inferencia; usa inferencia CPU salvo confirmación de tu setup Ollama. La compatibilidad real depende de tu build de macOS y Python.

## Inicio rápido

```bash
git clone https://github.com/xil686344-cpu/BODUARELABS-MUSECODER.git
cd BODUARELABS-MUSECODER
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m unittest discover -s tests -v
```

Instala e inicia Ollama por separado, luego descarga un modelo de código adecuado a tu máquina. Revisa los modelos con `ollama list`. Configura un workspace copiando el ejemplo:

```bash
cp config.example.json config.json
```

Pon `workspace` en la ruta absoluta de un repositorio **de prueba** y `model` en un modelo presente en `ollama list`. Inicia el agente:

```bash
python musecoder.py
```

En la primera ejecución deja el push Git desactivado y prueba el flujo en un repositorio desechable. Nunca `--yes` en proyectos importantes.

## Flujo y seguridad

1. Introduce una petición de cambio.
2. MuseCoder lee los archivos pertinentes y pide a Ollama plan y propuesta de parche.
3. Revisa el plan y los cambios propuestos.
4. Aprueba la aplicación; antes se crea una copia de seguridad.
5. Aprueba la ejecución de los tests por separado.
6. Revisa `git diff`; aprueba commit y push por separado.

MuseCoder no ejecuta comandos shell arbitrarios generados por el modelo. La primera versión usa una interfaz de terminal en vez de controlar un editor por coordenadas de pantalla. Las integraciones GUI/editor podrán añadirse después sin hacer de la automatización por capturas la fuente de verdad.

## Autenticación GitHub

Este MVP usa el credential helper Git ya configurado en el Mac o la CLI `gh`. Deliberadamente no pide tokens en el chat ni los guarda en archivos del proyecto. Configura y verifica la autenticación GitHub por tu cuenta (p. ej. `gh auth login`) y limita el acceso al único repositorio al que quieras hacer push. Los push siempre se confirman de forma interactiva.

## Configuración

Ver `config.example.json`. La ruta del workspace local es obligatoria. Los valores por defecto son conservadores: contexto pequeño, aprobaciones explícitas, nada de push automático, solo Ollama. `config.json` es ignorado por Git.

## Límites

- MVP de terminal; nada de editor gráfico, control visual, funciones multiusuario, pagos o fallback a la nube.
- Un modelo local puede hacer cambios erróneos. Revisa diffs y tests antes de commitear.
- El soporte de comandos de test es intencionadamente estrecho; añade comandos solo tras evaluar las implicaciones de seguridad.
- Este proyecto aún no se ha ejecutado en el Mac Pro del propietario. Verifica la compatibilidad Monterey, Python y Ollama en esa máquina antes de confiar en él.

## Monterey en Mac Pro 2013 (Trashcan): TIPS y SOLUCIONES

Pensado para este Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon de 6 núcleos, 64 GB de RAM, doble AMD FirePro D500 — con macOS Monterey (12.x)**, el último macOS oficial para esta máquina. Catalina sigue siendo compatible: abajo hay notas adicionales para Monterey.

- **Ollama local**: `ollama pull qwen2.5-coder:7b` — con 64 GB corre en CPU sin problemas; el endpoint sigue `http://127.0.0.1:11434`. La primera respuesta es lenta, es normal.
- **Python/venv**: `python3 -m venv .venv && source .venv/bin/activate` con Python Intel de python.org (no el del sistema).
- **Claves y permisos**: solo en `config` local o env, nunca en el repo; los archivos de GitHub pierden el bit de ejecución → `chmod +x *.sh` si hace falta.

## Licencia

MIT. Ver `LICENSE`.

<p align="center">BoduareLabs ©</p>
