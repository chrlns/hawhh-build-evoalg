## Global optimizer, aber nicht blind

EA sind **globale Optimierer** und benötigen kein Modell des Problems. Dennoch kann es vorteilhaft sein, **problem-spezifische Informationen** zu berücksichtigen, zum Beispiel:

- die Größe des Suchraums,
- Randbedingungen (vergleiche [Randbedingungen](05-01-randbedingungen.html)).

## Lokale Suchstrategien

Lokale Suchstrategien können das Ergebnis verbessern:

- Das **EA sucht grob** (globale Suche).
- Ein **problem-spezifischer (lokaler) Algorithmus macht das Feintuning**.

Nutzen Sie das Wissen, dass Sie über das Problem haben!
