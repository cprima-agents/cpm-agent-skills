# Diagram grammar

How the texts of a process diagram are written. It holds for every step, edge and diagram in `process.yaml`,
whichever renderer draws them (draw.io, Mermaid). The aim is the shape a BPMN textbook uses: short, uniform names
that say *what* happens; the *how* goes elsewhere.

## 1. Where a piece of text belongs

| Text | Key in `process.yaml` | Shown in the diagram |
| --- | --- | --- |
| What the step does, in a few words | `label` | always |
| The one hint a reader needs beside the step (a menu path, a deadline) | `annotation` | only where the diagram has `annotations: true` |
| The full how: clickpath, button texts, field values, sources, open points | `notes` | never |
| The system that does the step | `system`, `lane` | as the lane, never in the label |
| The number (1, 2.1, 5.1.2) | derived from the edges | always; never typed into a label |
| What the screen looks like | `screenshots` | never; in the documents |

## 2. Labels by element

### Task (an activity without sub-steps)
- **Shape:** object + verb, 2 to 4 words. German: the object first, the verb in the infinitive
  ("Anliegen übernehmen"). English: the verb first ("Take over case").
- **One action per task.** "A und B" in a label is a sign of two tasks.
- **No:** a full stop, quotes, UI texts ("'FZA vermerken'"), menu paths ("Suche > PLZ"), keys ("OK", "Ja"),
  mouse actions ("rechts anklicken"), conditions ("falls nicht geöffnet"), systems in brackets ("(POINT)"),
  placeholders ("<Pf-PLZ>"), colons that add a second clause.
- **Good:** "Postfachschrank suchen", "FZA vermerken", "Fremdschlüssel eintragen".
- **Bad:** "Vertrag rechts anklicken > 'FZA vermerken', Frist übernehmen, OK".

### Sub-process (a task with sub-steps, drawn as a container)
- The same shape as a task, one level more general than its sub-steps.
- A sub-step never repeats the name of its container.
- **Good:** "Anliegen annehmen" holding "Anliegen übernehmen", "Anliegen kategorisieren".

### Gateway that splits
- A short question with "?": "Weiterleitung erforderlich?", "Maßnahme in POINT?", "Welche Maßnahmen?".
- Not a verb phrase ("Maßnahmen verzweigen").

### Gateway that joins
- No label. The shape says it all.

### Edge leaving a splitting gateway
- The answer to the gateway's question: "ja", "nein", or the outcome ("D14", "FZA").
- In brackets at most the cases that lead there: "nein (Weiterleitung, Übergabe)".
- Edges that do not leave a gateway carry no text.

### Start and end event
- A state: object + past participle. "Roboterlauf gestartet", "Anliegen abgeschlossen".

### Text annotation
- A short note in the words of the screen or the rule: "Menü Suche > Postfachschrank",
  "Frist heute + 14 Tage". At most two short lines; no full sentences.
- Only where it helps a reader of the diagram; most tasks have none.
- Drawn as the BPMN text annotation (an open bracket, joined by a dotted line). Mermaid has no such shape and shows a
  dashed note node.

## 3. Words

- One term per thing, the term of the business's glossary, in every label: for example always "Anliegen", not
  "Vorgang", "Fall" and "Anliegen" in turn.
- System names only where the system *is* the object ("POINT öffnen", "MeinService trennen").
- Abbreviations as the business writes them (FZA, D14, PfA); no new ones.
- German labels in German, English labels in English; a quoted UI text stays as the screen shows it, and only in an
  annotation or a note.

## 4. Levels

- The same level of detail across one level: if one sub-step is a click, its siblings are clicks too; if one is a
  business activity, so are the others.
- High-level diagrams show the top level only; their boxes may list their activities (`list_children`), which then
  follow the task shape above.

## 5. Checklist

- [ ] every task label: 2–4 words, object + verb, no quotes, no brackets, no ">" , no "<…>"
- [ ] every splitting gateway ends with "?"; no joining gateway has a label
- [ ] every edge text is an answer to its gateway's question
- [ ] events are states (past participle)
- [ ] no system name in brackets; no number typed into a label
- [ ] the clickpath is in `notes`; at most a short hint in `annotation`
- [ ] one term per thing across all labels
