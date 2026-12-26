---
name: choisir-programme
description: Aide à choisir un programme public YesWeHack et à lire ses règles avant tout test. À utiliser quand l'utilisateur cherche un programme, une cible récente, ou demande s'il a le droit de tester quelque chose.
---

1. `nouvelles_cibles` montre les ajouts récents : ils ont eu moins de temps pour être fouillés. `programmes` donne le nombre de rapports déjà reçus.
2. Pour chaque candidat, lis `programme` en entier, puis résume : cibles, exclusions, outils automatiques, vitesse maximale, en-tête imposé, failles refusées, primes.
3. `deja_teste` évite de refaire un test déjà noté.
4. Avant de toucher à une adresse, y compris après une redirection : `verifier_cible`. Tout autre verdict que `DANS LE PERIMETRE` veut dire stop.
5. Note chaque piste terminée avec `noter`, sans secret ni donnée personnelle.

À dire clairement :
- Les rapports des autres sont invisibles. Ne promets jamais qu'une faille n'est pas un doublon.
- Le coût d'envoi en crédits s'affiche seulement sur le site. L'utilisateur doit le vérifier.
- Pour un programme privé, demande d'abord si ses règles permettent d'en donner les détails à une IA.

La plupart des programmes limitent les outils automatiques. Pour débuter, préfère un test manuel, ou la lecture de code quand le code d'une cible est public.
