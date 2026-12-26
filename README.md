# ywh-setup

Plugin [Claude Code](https://code.claude.com) pour débuter sur [YesWeHack](https://www.yeswehack.com) : choisir un programme public, vérifier le périmètre et préparer une tâche [Artex](https://github.com/BaaRai/ARTEX) prudente.

Projet **non officiel**, sans lien avec YesWeHack ni Artex. À utiliser seulement sur des cibles que vous avez le droit de tester.

## Installation

Il faut [uv](https://docs.astral.sh/uv/) et Claude Code.

```sh
claude plugin marketplace add sf-42/ywh-setup
claude plugin install ywh-setup@sf-42
```

Dans une nouvelle session : `/ywh-setup:demarrer`

## Les skills

| Skill | Rôle |
|---|---|
| `/ywh-setup:demarrer` | Vérifie ce qui est installé : ce plugin, [Claude Kit](https://github.com/yeswehack/claude-kit) (officiel, pour les rapports) et Artex |
| `/ywh-setup:choisir-programme` | Compare les programmes, lit les règles, repère les cibles récentes |
| `/ywh-setup:preparer-artex` | Écrit un fichier de tâche Artex, sans rien lancer |

## Les outils MCP

| Outil | Rôle |
|---|---|
| `programmes`, `programme` | Programmes publics avec primes, règles et périmètre |
| `nouvelles_cibles`, `historique` | Cibles ajoutées ou retirées, règles modifiées |
| `verifier_cible` | Compare une adresse au périmètre publié |
| `preparer_artex` | Prépare le fichier de tâche |
| `noter`, `deja_teste` | Journal local, dans `~/.local/share/ywh-setup` |

Aucune connexion à votre compte. Le serveur MCP contacte uniquement `api.yeswehack.com`, jamais les cibles.

## La tâche Artex

`preparer_artex` écrit un fichier JSON avec :

- **une liste blanche de domaines exacts** : Artex refuse tout le reste, sous-domaines compris ;
- **les exclusions du programme** en règles de blocage ;
- **Turbo coupé** : dans la version testée d'Artex, il est activé si on ne précise rien, et accepte les demandes d'approbation à votre place ;
- **la barrière de cibles active** ;
- **2 requêtes par seconde au plus**, et le User-Agent et les consignes du programme, écrits dans la description de la tâche.

Si les règles du programme semblent limiter les outils automatiques, rien n'est écrit tant que vous n'avez pas lu et désigné la phrase concernée. En décembre 2026, c'était le cas de 41 programmes publics sur 45.

Relisez le fichier, puis envoyez-le vous-même. **La tâche démarre aussitôt :**

```sh
curl -X POST http://127.0.0.1:8787/api/tasks \
  -H "Authorization: Bearer $ARTEX_TOKEN" -H "Content-Type: application/json" \
  --data @"$HOME/.local/share/ywh-setup/artex/NOM-DU-PROGRAMME.json"
```

## Limites

- **Ne détecte pas les doublons.** Les rapports des autres hunters ne sont pas publics.
- **Ne remplace pas la lecture des règles.** La détection cherche des mots-clés : elle peut manquer une interdiction.
- **Ne garantit pas la vitesse.** Le profil `quiet` d'Artex limite ses propres requêtes à 2 par seconde et par domaine. Avec la capture du trafic, il ralentit aussi curl, wget et python. Les scanners bruts comme nmap ne suivent que la consigne écrite dans la tâche.
- **L'API de YesWeHack utilisée ici est celle du site.** Elle peut changer.
- Les règles ont été vérifiées avec le comparateur d'Artex (commit `2338f72`), pas avec une tâche complète.
- Ce que vous montrez à Claude est envoyé à son fournisseur. Vérifiez que c'est permis pour un programme privé.

## Tests

```sh
./test.py          # hors ligne
./test.py --live   # interroge aussi l'API publique
```

Développé avec l'aide de Claude Code. Licence MIT.
