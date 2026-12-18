# claude-verbs-napoletano

> *Claude Code, ma 'mparato a Napule.*

![demo](assets/demo.gif)

**[English](#english) · [Italiano](#italiano) · [Pi](#install-in-pi)**

---

## English

Claude Code's *spinner verbs* are the words that cycle while Claude is working (*Pondering…*, *Noodling…*). This repo turns them into **Neapolitan**: over 120 verbs and expressions, some taken from Giambattista Basile's 17th-century *Lo cunto de li cunti*. The same list is also available for [Pi](#install-in-pi).

```
✻ Arravuglianno…            (tangling up)
✻ Contrapuntianno…          (arguing back at everything)
✻ San Gennaro, pensace tu…  (Saint Januarius, you handle it)
```

### Install in Claude Code

Requires Claude Code **v2.1.23** or later.

Copy the `spinnerVerbs` key from [`verbs.json`](verbs.json) into `~/.claude/settings.json`:

```json
{
  "spinnerVerbs": {
    "mode": "replace",
    "verbs": ["Penzanno", "Arravuglianno", "Facenno ammuìna", "..."]
  }
}
```

- `"mode": "replace"`: Neapolitan verbs only.
- `"mode": "append"`: adds them to the English defaults.

### Install in Pi

```sh
pi install npm:pi-verbs-napoletano
# or straight from this repo
pi install git:github.com/seamoce/claude-verbs-napoletano
```

Restart Pi after installing. The extension picks a phrase from [`verbs.json`](verbs.json) at the start of each agent run in the interactive terminal. Only the text changes; Pi keeps its own spinner.

To try it from this checkout without installing: `pi -e ./extensions/napoletano.ts`.

### Contributing

PRs are welcome, especially from people who speak Neapolitan better than we do. For each new verb:

1. use the gerund (`-anno` / `-enno`) without the trailing dots, because Claude Code adds them;
2. follow traditional spelling: an apostrophe for dropped letters (`'Nciucianno`, `'o ccafè`) and accents where needed (`ammuìna`);
3. if the word is rare, explain in the PR what it means and where you found it (see [FONTI.md](FONTI.md)).

---

## Italiano

Gli *spinner verbs* di Claude Code sono le parole che girano mentre Claude lavora (*Pondering…*, *Noodling…*). Qui li trovi tradotti e reinventati in **napoletano**: più di 120 verbi ed espressioni, presi anche dal *Cunto de li cunti* di Giambattista Basile. La stessa lista è disponibile anche per [Pi](#installazione-in-pi).

### Installazione in Claude Code

Serve Claude Code **v2.1.23** o successivo.

Copia la chiave `spinnerVerbs` da [`verbs.json`](verbs.json) dentro `~/.claude/settings.json` (vedi l'esempio sopra).

- `"mode": "replace"`: solo verbi napoletani.
- `"mode": "append"`: li aggiunge a quelli inglesi.

### Installazione in Pi

```sh
pi install npm:pi-verbs-napoletano
# oppure direttamente da questo repo
pi install git:github.com/seamoce/claude-verbs-napoletano
```

Riavvia Pi dopo l’installazione. All’inizio di ogni esecuzione dell’agente nel terminale interattivo, l’estensione pesca una frase da [`verbs.json`](verbs.json). Cambia solo il testo: lo spinner resta quello di Pi.

Per provarla da questo clone senza installarla: `pi -e ./extensions/napoletano.ts`.

### Contribuire

Le PR sono benvenute, specialmente da chi il napoletano lo parla meglio di noi. Per ogni nuovo verbo:

1. scrivi il gerundio (`-anno` / `-enno`), senza i puntini finali, perché li aggiunge Claude Code;
2. segui l'ortografia tradizionale: apostrofo per l'aferesi (`'Nciucianno`, `'o ccafè`) e accento dove serve (`ammuìna`);
3. se è una parola rara, spiega nella PR che significa e dove l'hai trovata (vedi [FONTI.md](FONTI.md)).

---

The demo GIF is generated with / La GIF si rigenera con: `python3 scripts/make_gif.py assets/demo.gif` (Pillow + macOS Menlo font).

## License / Licenza

MIT
