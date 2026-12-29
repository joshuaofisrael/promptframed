# Domain handoff — moonlitwindows.com

**Chosen domain:** `moonlitwindows.com`  
**Registrar:** Namecheap (Joshua)  
**Entity:** Joshua Israel Ventures LLC  
**Pages host:** `joshuaofisrael.github.io` / repo `joshuaofisrael/promptframed`  
**Instagram:** Night Shade Art on Instagram: [@moonnightshadeart](https://www.instagram.com/moonnightshadeart/)

## Status (1 Oct 2026): live

Namecheap DNS resolves (apex A → 185.199.108–111.153, `www` CNAME → `joshuaofisrael.github.io`). The root `CNAME` file is back, the Pages custom domain is `moonlitwindows.com`, and **Enforce HTTPS** is on.

**Live gallery:** https://moonlitwindows.com/ (www redirects to apex; https://joshuaofisrael.github.io/promptframed/ redirects to the custom domain).

Canonicals, Open Graph, sitemap, robots.txt, Instagram captions, and order request Payment Link redirects all use `https://moonlitwindows.com/`.

Hosting stays **free GitHub Pages only**. No Porkbun. No paid Vercel unless Joshua asks.

---

## Namecheap DNS records (applied)

In Namecheap → Domain List → **moonlitwindows.com** → **Advanced DNS**:

| Type | Host | Value | TTL |
|---|---|---|---|
| **A Record** | `@` | `185.199.108.153` | Automatic |
| **A Record** | `@` | `185.199.109.153` | Automatic |
| **A Record** | `@` | `185.199.110.153` | Automatic |
| **A Record** | `@` | `185.199.111.153` | Automatic |
| **CNAME Record** | `www` | `joshuaofisrael.github.io` | Automatic |

Optional IPv6 **AAAA** on `@` (all four):

```
2606:50c0:8000::153
2606:50c0:8001::153
2606:50c0:8002::153
2606:50c0:8003::153
```

Remove any conflicting `@` A/CNAME or parking records that do not point at GitHub.

Confirm with:

```bash
dig +short A moonlitwindows.com
# expect the four 185.199.* addresses
dig +short CNAME www.moonlitwindows.com
# expect joshuaofisrael.github.io.
```

---

## Reconnect custom domain on GitHub Pages (done 1 Oct 2026; kept for reference)

1. Add a root file named `CNAME` (no extension) with one line:

```
moonlitwindows.com
```

2. Repo → **Settings → Pages** → Custom domain → `moonlitwindows.com` → Save  
   (or let the `CNAME` file reattach the domain on the next Pages build.)
3. Wait for DNS check to pass. Leave **Enforce HTTPS** off until the certificate is ready, then enable it.
4. Confirm:
   - https://moonlitwindows.com serves the gallery
   - https://www.moonlitwindows.com reaches the same site
   - https://joshuaofisrael.github.io/promptframed/ redirects to the custom domain
5. Switch site canonicals / OG / Instagram captions / `sitemap.xml` / `robots.txt` back to `https://moonlitwindows.com/` (project path `/promptframed/` is not used on the custom domain root).
6. Instagram bio: `https://moonlitwindows.com/buy.html`

### Troubleshooting

- **Not resolving:** wait for TTL; confirm all four apex A records and `www` CNAME
- **404 on custom domain:** Pages source must stay branch `main`, folder `/ (root)`
- **HTTPS pending:** leave Enforce HTTPS off until cert is ready
- **Broken images:** keep HTML asset links relative (`./`, `../`); do not hard-prefix `/promptframed/` for custom-domain serving

---

## Reminder

Do not buy a second domain. Do not invent order request or Printful product URLs. Buy buttons stay on-site (`buy.html` anchors) until real Payment Link / shop URLs are pasted into `products.json`.
