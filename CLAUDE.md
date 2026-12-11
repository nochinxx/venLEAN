# venlean — the Venezuelan constitution as a Lean 4 program

Session directory. Rename the repo when Mario picks a name.

Inspired by **`maria-rcks/chiLEAN`** (Chile 1980–2026, published 2026-12-10). Read
that repo before designing anything — its structure, and more importantly its
epistemic discipline, are the reference.

---

## The one rule that decides whether this is credible

**Lean does not understand law. It proves nothing about meaning.**

You encode an article by hand as a formal statement (`presidentialTerm = 4`).
That encoding is a human judgement. Lean then checks your encodings are mutually
consistent. It never checks that the encoding is faithful to the article.

So every finding carries a label, and the labels are not interchangeable:

| Label | Means |
|---|---|
| **Lean** | The kernel verified it. Normally: both quotes really are in the text in force, given the replayed edit chain. |
| **Read** | A human read it that way. The quotes are machine-checked; the legal reading is not. |

chiLEAN marks only **2 of 15** contradictions as Lean. That restraint is why it
is taken seriously. **Overclaiming here destroys the whole project** — the moment
one "proof" turns out to be an opinion, every other number is suspect.

**Second boundary: text is not practice.** This measures what the document says.
It says nothing about whether any article is obeyed. For Venezuela that
distinction is the difference between a contribution and a pamphlet. Do not blur
it, not even in a README headline.

---

## Two tracks. They are different projects.

### Track A — CRBV 1999 and beyond *(the real one)*

The constitution **in force**: 350 articles plus the transitory provisions, then
every subsequent change replayed with its legal basis:

- **2009 enmienda** — Arts. 160, 162, 174, 192, 230 (indefinite re-election)
- **2007 reform** — *rejected at referendum*; it must appear in the history as a
  non-edit, because "what was proposed and refused" is part of the provenance
- **2017 Constituyente** — issued constituent decrees; no new constitution was
  promulgated

**Why Venezuela is a better subject than Chile:** Chile's finding is clutter.
Venezuela's is **provenance**. "What text is in force today, and by what chain of
edits?" is genuinely contested here, and a byte-for-byte replay where every edit
cites its basis is valuable precisely because the chain is disputed.

Formal verification earns its keep here because something is actually in force.

### Track B — the historical corpus *(a data project, not a proof project)*

Venezuela has had more constitutions than almost any country. That is the most
interesting fact about it as a subject — and **Lean adds almost nothing**, because
none of those texts are in force, so there is nothing to verify.

What that corpus wants is **lineage**: which clauses survive verbatim across
texts, what each constitution inherited versus invented, how long each lasted.
That is diffing and dataset work.

Keep the tracks separate. Conflating them weakens both: Track A loses its rigour
claim, Track B gets buried under machinery it does not need.

---

## ⚠ The gate: sourcing comes before any code

**Before writing a single `.lean` file, establish that authoritative texts exist
and can be cited.** The whole project rests on provenance, so a text of unclear
origin poisons everything downstream.

For each document needed: official publication (*Gaceta Oficial* number and
date), a retrievable URL, and the exact text. Where an official source is not
available, say so in the repo rather than substituting a convenience copy.

**If authoritative texts for Track A cannot be sourced, say so and stop.** That is
a real finding, not a failure.

Realistic risk: 19th-century texts for Track B will be harder and more
error-prone than anything in Track A.

---

## Toolchain — not installed yet

Nothing Lean-related is on this machine: `lean`, `lake` and `elan` are all
absent. Installing is a new system dependency and **needs Mario's approval**
before it happens.

The normal route is `elan` (the toolchain manager), then `lake` for the project.
Propose it, do not install it.

---

## What good output looks like

```
Const/            the text as data, by chapter
Reformas/         each change as a replayable step, with its Gaceta citation
Casos/            findings, each labelled Lean or Read
```

chiLEAN also has a `Bills/` directory — proposed reforms that typecheck, so you
can ask "if this amendment passes, what breaks?". That is the most novel part of
their design and worth copying once the base exists.

Numbers it produced, as a sense of scale: 1,009 edits replayed, 361 statements
kernel-checked, 48% of the text in force found to be spent, 15 contradictions,
8 broken references.

---

## Conventions

- Python through `conda run -n agent python ...`
- `conda run` **does not forward stdin** — a heredoc into `python -` silently
  does nothing and exits 0. Write the script to a file.
- Browser work through `ardia browse` (drives Mario's signed-in browser).
  File upload and cookie access are blocked; multi-page scripts need
  `--timeout 3m`.
- Nothing is published or pushed without Mario's explicit approval.
