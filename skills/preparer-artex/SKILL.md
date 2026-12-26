---
name: preparer-artex
description: Prépare un fichier de tâche Artex prudent pour un programme YesWeHack (domaines exacts, exclusions, Turbo coupé). À utiliser quand l'utilisateur veut configurer Artex ou lancer Artex sur un programme.
---

1. Lis `programme`, puis choisis **avec l'utilisateur** un ou deux domaines précis.
2. Appelle `preparer_artex(slug, cibles)`. Si les règles les imposent, recopie `max_par_seconde`, `user_agent` et `consignes` (compte de test, actions interdites).
   - `prepare: false` : montre les phrases à l'utilisateur et conseille de ne pas utiliser Artex sur ce programme. Lui seul peut décider qu'elles
     ne l'interdisent pas (par exemple « 5 requêtes par seconde au maximum »). Ne remplis `phrase_lue` qu'avec la phrase qu'il a lui-même désignée.
   - Aucune phrase trouvée ne vaut pas autorisation : demande-lui de confirmer qu'il a lu les règles.
3. Montre-lui le fichier et tout ce qui est dans `a_relire_par_un_humain`.
4. **Arrête-toi là.** Envoyer ce fichier à Artex lance la tâche immédiatement. C'est à l'utilisateur de le faire, avec la commande du README
   ou dans l'interface.

Points à vérifier avec lui dans Artex :
- **Turbo coupé** : il est activé par défaut quand on ne précise rien.
- **Barrière de cibles (target gate) active.**
- N'utilise pas l'outil MCP `artex_create_task` d'Artex : il ne sait régler ni Turbo ni les règles.
- **Vitesse** : profil `quiet` et capture du trafic activés. Ce n'est pas une garantie : les scanners bruts ne suivent que la consigne écrite. Surveiller la page Traffic au début.
- **User-Agent** : curl et d'autres outils mettent le leur. Vérifier les premières requêtes dans la page Traffic, et mettre la tâche en pause s'il manque.

Ensuite, l'utilisateur reproduit chaque résultat à la main. Pour rédiger et relire : `/ywh:gotchas`, `/ywh:write`, `/ywh:triage`.
