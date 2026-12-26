---
name: demarrer
description: Vérifie et complète l'installation pour le bug bounty sur YesWeHack avec Claude Code et Artex. À utiliser quand l'utilisateur veut tout installer, démarrer sur YesWeHack, ou quand un outil manque.
---

Vérifie d'abord, installe ensuite. Demande l'accord de l'utilisateur avant chaque installation.

1. **MCP `yeswehack`** : appelle `programmes`. En cas d'échec, vérifie que `uv` est installé.
2. **Claude Kit** (plugin officiel de YesWeHack, pour les rapports) : `claude plugin list` doit montrer `ywh@yeswehack`. Sinon :
   `claude plugin marketplace add yeswehack/claude-kit`, puis `claude plugin install ywh@yeswehack`.
3. **Artex** (facultatif) : `curl -s http://127.0.0.1:8787/api/health` doit répondre `{"ok":true}`. Sinon, suis le guide officiel :
   https://github.com/BaaRai/ARTEX/blob/main/INSTALL.md. Ne réinstalle pas et ne modifie pas une installation existante.
4. **Réglages conseillés** dans Artex, à faire par l'utilisateur : réglages système, carte « Target noise » sur `quiet`, et capture du trafic activée.
   Sans la capture, curl et python lancés par Bash ne sont pas ralentis. Les scanners bruts (nmap...) ne le sont jamais automatiquement.

Termine par un tableau : installé, manquant, à faire par l'utilisateur. Puis propose `choisir-programme`.

Ne demande jamais le mot de passe, le code 2FA ou un jeton YesWeHack ou Artex. Rien ici n'en a besoin.
