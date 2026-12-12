**Randbedingungen** (engl. *constraints*) beschränken den Bereich der möglichen Lösungen zusätzlich. Sie sind ein zusätzliches Kriterium neben der Bewertungsfunktion `f`, mit dem Lösungskandidaten beurteilt werden.

Für einen gegebenen Suchraum Ω ist eine Randbedingung mindestens eine Funktion der Form:

```text
rand: Ω → {true, false}
```

Warum „mindestens"? Weil es auch Randbedingungsfunktionen geben kann, die angeben, *wie stark* die Randbedingung verletzt wurde.

## Harte und weiche Randbedingungen

- **Harte Randbedingung**: muss zwingend erfüllt sein → Individuen, die sie nicht erfüllen, sind häufig **ungültig**.
- **Weiche Randbedingung**: soll erfüllt sein → Individuen, die sie nicht erfüllen, sind dennoch **gültig**.

## Beispiel: Industriebetrieb

Ein Belegungsplan für Maschinen soll optimiert werden — was produziert welche Maschine wann?

- *Harte Randbedingung*: Die Reihenfolge muss eingehalten werden, z. B. zuerst Schraublöcher bohren und erst dann die Schrauben montieren.
- *Weiche Randbedingung*: Die Leerlaufzeit jeder Maschine soll unter 10 Minuten liegen.
