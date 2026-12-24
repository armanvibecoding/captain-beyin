#!/usr/bin/env python3
"""canli-tema-kapisi: Claude bir araç çalıştırmadan önce kanca olarak koşar (PreToolUse).
Yayındaki temaya yazan, tema yayınlayan ya da tema silen çağrıyı durdurur; bunları danışman kendisi yapar.
Kazayı önler; Chrome'daki "Yayınla" tıklamasını ve betik dosyasına gizlenmiş komutu göremez.
Sınama: python3 araclar/canli-tema-kapisi.py --sina
"""
import json, re, sys

NEDEN = ("Captain kapısı: {}. Bunu danışman kendisi yapar. Yayınlanmamış tema kopyasında çalış, "
         "önizleme adresini ver; yayınlama ve silme Shopify panelinden danışmanın elindedir.")
API = re.compile(r"\btheme(Publish|Delete)\b\s*\(")


def komut_nedeni(k):
    if re.search(r"SHOPIFY_FLAG_(ALLOW_LIVE|LIVE|PUBLISH)\s*=", k) and re.search(r"\btheme\s+push\b", k):
        return "yayındaki temaya yazma"
    k = re.sub(r"\\\r?\n|`\r?\n", " ", k)
    for p in re.split(r"&&|\|\||[;|\n]", k):
        m = re.search(r"\bshopify(?:\.cmd|\.ps1)?\b[^\n]*?\btheme\s+(publish|delete|push)\b(.*)", p) or \
            re.search(r"@shopify/cli\S*\s[^\n]*?\btheme\s+(publish|delete|push)\b(.*)", p)
        if not m:
            continue
        if m.group(1) == "publish":
            return "tema yayınlama"
        if m.group(1) == "delete":
            return "tema silme"
        if re.search(r"(?:^|\s)(?:--(?:allow-live|live|publish)\b|-(?!-)[a-z]*[alp][a-z]*(?=\s|$))", m.group(2)):
            return "yayındaki temaya yazma"
    m = API.search(k)
    if m and re.search(r"curl|shopify|wget|Invoke-|graphql", k, re.I):
        return "tema yayınlama" if m.group(1) == "Publish" else "tema silme"
    return ""


def neden(arac, girdi):
    if arac in ("Bash", "PowerShell"):
        return komut_nedeni(str(girdi.get("command", "")))
    if arac.startswith("mcp__"):
        if arac.endswith("theme_publish"):
            return "tema yayınlama"
        if "graphql" in arac:
            m = API.search(" ".join(str(v) for v in girdi.values()))
            if m:
                return "tema yayınlama" if m.group(1) == "Publish" else "tema silme"
    return ""


DUR = [("Bash", "shopify theme publish --theme 12 --force"), ("Bash", "cd tema && shopify theme push --allow-live --theme 12"),
       ("Bash", "shopify theme push -a -t 12"), ("Bash", "shopify theme push --live"), ("Bash", "shopify theme push -fl"),
       ("Bash", "shopify theme push --unpublished --publish"), ("Bash", "npx @shopify/cli@5 theme publish -t 3"),
       ("Bash", "shopify theme push \\\n  --allow-live"), ("PowerShell", "shopify.cmd theme delete -t 9"),
       ("Bash", "SHOPIFY_FLAG_ALLOW_LIVE=1 shopify theme push"),
       ("Bash", "shopify store execute --query 'mutation { themePublish(id: \"x\") { theme { id } } }'"),
       ("mcp__shopify-marka__theme_publish", {"themeId": "1"}),
       ("mcp__shopify-marka__graphql_mutation", {"query": "mutation($i: ID!){ themeDelete(id:$i){ deletedThemeId } }"})]
GEC = [("Bash", 'shopify theme push --unpublished --theme "Marka yeni" --path theme --store a.myshopify.com'),
       ("Bash", "shopify theme push -u -t taslak --json"), ("Bash", "shopify theme pull --live"), ("Bash", "shopify theme list"),
       ("Bash", "shopify theme push --unpublished && ls -la"), ("Bash", "grep -rn themePublish bilgi"), ("Bash", "ls -la"),
       ("mcp__shopify-marka__theme_commit", {"themeId": "1"}),
       ("mcp__shopify-marka__graphql_mutation", {"query": "mutation { productUpdate(product:{id:\"1\"}) { product { id } } }"})]


def sina():
    hata = 0
    for liste, bekle in ((DUR, True), (GEC, False)):
        for arac, g in liste:
            if bool(neden(arac, g if isinstance(g, dict) else {"command": g})) != bekle:
                hata += 1
                print("KALDI", "durmalıydı" if bekle else "geçmeliydi", arac, g)
    print("%d durak, %d geçiş, %d hata" % (len(DUR), len(GEC), hata))
    return 1 if hata else 0


def main():
    if "--sina" in sys.argv:
        return sina()
    try:
        d = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
        n = neden(d.get("tool_name", ""), d.get("tool_input") or {})
    except (ValueError, AttributeError):
        return 0
    if n:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                "permissionDecisionReason": NEDEN.format(n)}}))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
