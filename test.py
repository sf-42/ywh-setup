#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp>=1.10,<2", "httpx>=0.28,<1"]
# ///
"""Tests. Hors ligne par défaut ; --live interroge aussi l'API publique de YesWeHack (jamais une cible)."""
import asyncio
import json
import os
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import ywh

P = {"title": "Démo", "scopes": [{"scope": s} for s in [
        "*.exemple.(com|co.uk|ca)", "*. exemple-visa.org", "https://api.partage.net/", "https://formulaires.exemple.com/forms/X/",
        "https://seul.example.org/app/", "*.docs.example.net", "notre application mobile Android", "https://[www|m].casse.com"]],
     "out_of_scope": ["All other assets that are not listed above are automatically out of scope", "https://interne.exemple.com",
                      "https://test.exemple.com/_app/main.js?v=1", "exemple.ca"],
     "non_qualifying_vulnerability": ["PII Disclosure on https://poste.docs.example.net"]}
D, V, H, I = "DANS LE PERIMETRE", "A VERIFIER", "HORS PERIMETRE", "ADRESSE INVALIDE"
CAS = {"www.exemple.com": D, "https://www.exemple.co.uk/x": D, "a.exemple-visa.org": D, "https://api.partage.net/abc": D, "autre.partage.net": H,
       "partage.net": H, "exemple.com": V, "https://interne.exemple.com/x": H, "INTERNE.exemple.com.": H, "a.interne.exemple.com": V,
       "evilexemple.com": H, "www.exemple.com.evil.com": H, "https://test.exemple.com/_app/main.js": H, "https://test.exemple.com/": V,
       "https://seul.example.org/app/x": D, "https://seul.example.org/admin": V, "https://seul.example.org/application": V,
       "https://seul.example.org/app/%2e%2e/admin": V, "poste.docs.example.net": V, "https://www.exemple.com:8443/": V,
       "https://www.exemple.com@evil.com/": I, "evil.com\\.exemple.com": I, "": I, "1.2.3.4": I, "https://[x": I, "a.com:99999": I}
# Exclusions écrites en liste ou en phrase : jamais « dans le périmètre »
Q = {"title": "Listes", "scopes": [{"scope": "*.exemple.(com|fr|de)"}, {"scope": "pro.exemple.(fr|de) (voir plus bas, merci)"}],
     "out_of_scope": ["info.exemple.com | .fr | .de", "status.exemple.com|.fr", "aws-*.exemple.fr | dmp.exemple.fr", "erreurs.exemple.fr and related assets",
                      "sosies (www.dexemple.fr, exemple.fr.evil.com)"], "non_qualifying_vulnerability": ["Missing CAPTCHA on aide.exemple.(fr|de)"]}
for cible in ("info.exemple.com", "info.exemple.fr", "a.info.exemple.de", "status.exemple.com", "status.exemple.fr", "aws-3.exemple.fr", "dmp.exemple.fr",
              "erreurs.exemple.de", "aide.exemple.fr"):
    assert ywh._verdict(cible, Q)["verdict"] == V, (cible, ywh._verdict(cible, Q))
for cible in ("www.exemple.fr", "pro.exemple.de"):
    assert ywh._verdict(cible, Q)["verdict"] == D, (cible, ywh._verdict(cible, Q))
for cible, attendu in CAS.items():
    assert ywh._verdict(cible, P)["verdict"] == attendu, (cible, ywh._verdict(cible, P))

tache, relire = ywh._tache_artex(P, ["https://www.exemple.com/x", "api.partage.net"])
assert tache["turbo"] is False and tache["target_gate"] is True and "https://www.exemple.com/" in tache["goal"]
R = {(x["action"], x["kind"], x["pattern"]) for x in tache["intercept_rules"]}
assert {x[2] for x in R if x[0] == "allow"} == {"www.exemple.com", "api.partage.net"}
assert ("block", "exact_domain", "interne.exemple.com") in R and len(relire) == 1
for refuse in ([], ["evil.com"], ["interne.exemple.com"], ["*.exemple.com"], ["https://seul.example.org/app/x"], ["www.exemple.com", "evil.com"]):
    try:
        ywh._tache_artex(P, refuse)
        raise SystemExit(f"accepté à tort : {refuse}")
    except ValueError:
        pass
lente = ywh._tache_artex(P, ["www.exemple.com"], 10, "Test/1", "Compte de test seulement.")[0]["description"]
assert "2 requête(s) par seconde" in lente and "Test/1" in lente and "Compte de test" in lente
assert "1 requête(s) par seconde" in ywh._tache_artex(P, ["www.exemple.com"], 1)[0]["description"]
assert ywh._interdictions("Do not use automated scanners.") and ywh._interdictions("Les scanners automatiques sont interdits")
assert ywh._interdictions("You can't run a scanner") and not ywh._interdictions("Be nice.")
print("hors ligne : OK")
if "--artex-json" in sys.argv:
    print(json.dumps(tache, ensure_ascii=False))


async def serveur():
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    env = {**os.environ, "YWH_HOME": tempfile.mkdtemp()}
    async with stdio_client(StdioServerParameters(command="uv", args=["run", "--quiet", "--script", str(ICI / "ywh.py")], env=env)) as (r, w), \
            ClientSession(r, w) as s:
        await s.initialize()

        async def f(nom, **k):
            x = await s.call_tool(nom, k)
            return x.isError, [json.loads(c.text) if c.text[:1] in "[{" else c.text for c in x.content]
        liste = (await f("programmes"))[1]
        assert len(liste) > 10 and (await f("programme", slug="../user"))[0] and (await f("programme", slug="nexiste-pas-xyz"))[0]
        bilan = {"préparé": 0, "refusé (outils automatiques)": 0, "cible refusée": 0}
        for p in liste:
            cible = next((h for x in (await f("programme", slug=p["slug"]))[1][0]["perimetre"] for h in [ywh._hote_chemin(x)[0]]
                          if ywh.HOTE.fullmatch(h) and "(" not in x), "www.exemple.com")
            e, t = await f("preparer_artex", slug=p["slug"], cibles=[cible])
            bilan["cible refusée" if e else "préparé" if t[0]["prepare"] else "refusé (outils automatiques)"] += 1
            if e:
                print("  ", p["slug"], ":", str(t)[:260])
        ajouts = (await f("nouvelles_cibles", jours=60))[1][0]
        assert all(isinstance(a["cibles"], list) for a in ajouts["ajouts"]) and not ajouts["programmes_non_lus"]
        await f("noter", slug="demo", cible="x", piste="idor é", resultat="rien")
        assert (await f("deja_teste", texte="IDOR"))[1][0]["resultat"] == "rien"
        print("en ligne : OK,", len(liste), "programmes,", bilan, "| ajouts récents :", len(ajouts["ajouts"]))

if "--live" in sys.argv:
    asyncio.run(serveur())
