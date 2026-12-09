# claude-verbs-napoletano

> *Claude Code, ma 'mparato a Napule.*

![demo](assets/demo.gif)

**[Napulitano](#napulitano) · [Italiano](#italiano)**

---

## Napulitano

'E *spinner verbs* 'e [Claude Code](https://claude.com/claude-code) songo 'e parole ca girano mentre Claude fatica (*Pondering…*, *Noodling…*). Ccà 'e truvate tutte quante voltate 'n napulitano: cchiù 'e 120 verbe e modi 'e dì, pigliate pure d' 'o *Cunto de li cunti* 'e Giambattista Basile.

```
✻ Arravuglianno…
✻ Contrapuntianno…
✻ San Gennaro, pensace tu…
```

### Comme s'installa

Ce vò Claude Code **v2.1.23** o cchiù nuovo.

Cupiate 'a chiave `spinnerVerbs` 'a [`verbs.json`](verbs.json) dint' 'o file `~/.claude/settings.json`:

```json
{
  "spinnerVerbs": {
    "mode": "replace",
    "verbs": ["Penzanno", "Arravuglianno", "Facenno ammuìna", "..."]
  }
}
```

- `"mode": "replace"`: sulo verbe napulitane.
- `"mode": "append"`: 'e mettite 'ncopp' a chilli 'nglise.

### Comme se dà na mano

'E PR so' sempe bbene accette, specialmente 'a chi 'o napulitano 'o parla meglio 'e nuje. Pe' ogne verbo nuovo:

1. scrivite 'o gerundio (`-anno` / `-enno`) senza 'e tre puntine, ca 'e mette Claude Code;
2. iate appriesso a l'ortografia tradizionale: l'apostrofo pe' l'aferesi (`'Nciucianno`, `'o ccafè`) e l'accento addò serve (`ammuìna`);
3. si 'a parola è rara, dicite dint' 'a PR che vò dicere e addò l'avite truvata (vedite [FONTI.md](FONTI.md)).

---

## Italiano

Gli *spinner verbs* di [Claude Code](https://claude.com/claude-code) sono le parole che girano mentre Claude lavora (*Pondering…*, *Noodling…*). Qui li trovi tradotti e reinventati in napoletano: più di 120 verbi ed espressioni, presi anche dal *Cunto de li cunti* di Giambattista Basile.

### Installazione

Serve Claude Code **v2.1.23** o successivo.

Copia la chiave `spinnerVerbs` da [`verbs.json`](verbs.json) dentro `~/.claude/settings.json` (vedi l'esempio sopra).

- `"mode": "replace"`: solo verbi napoletani.
- `"mode": "append"`: li aggiunge a quelli inglesi.

### Contribuire

Le PR sono benvenute, specialmente da chi il napoletano lo parla meglio di noi. Per ogni nuovo verbo:

1. scrivi il gerundio (`-anno` / `-enno`), senza i puntini finali, perché li aggiunge Claude Code;
2. segui l'ortografia tradizionale: apostrofo per l'aferesi (`'Nciucianno`, `'o ccafè`) e accento dove serve (`ammuìna`);
3. se è una parola rara, spiega nella PR che significa e dove l'hai trovata (vedi [FONTI.md](FONTI.md)).

La GIF si rigenera con `python3 scripts/make_gif.py assets/demo.gif` (serve Pillow, macOS per il font Menlo).

---

## Licenza / Licenza

MIT
