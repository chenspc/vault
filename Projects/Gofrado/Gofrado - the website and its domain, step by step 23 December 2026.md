# Gofrado: the website and its domain, step by step
#gofrado/website

Written 23 December 2026, 13:00 UTC, by the Claude lead (https://claude.ai/code/session_01AyWSDZnVPQVfNzDM6NvZyT). Menus are as name.com's and GitHub's help pages give them; if a page looks different, stop and send a screenshot.

**What was looked up at 13:00:** `gofrado.app` uses name.com's own name servers, which is what forwarding needs. It has no mail records yet, and one A record, `91.195.240.94`, which looks like name.com's placeholder page.

## Part 1: now or any day (15 min). Nothing becomes public

**23 December, 13:11:** the mail records are live. GitHub has verified the domain **for the organisation** (record `_gh-gofrado-o`): good to have, leave it in place. **The one for Pages is a second, separate record and is still to do** (`_github-pages-challenge-gofrado`; not found at 13:12). It is on another page: https://github.com/organizations/gofrado/settings/pages

**The mail**

- [x] Sign in at name.com, **My Domains**, `gofrado.app`
- [x] **Email Forwarding**: `support` on the left, your inbox on the right, **Add Record**
- [ ] Wait an hour, then write to the address **from another account than the inbox it forwards to** (from the same one it goes round in a circle and does not arrive)

It only receives. A reply comes from your own address unless we set up more: decide before the first outside tester.

**The domain is yours, for GitHub** (so that nobody else can put a site on it)

- [ ] GitHub, your picture, **Organizations**, `gofrado`, **Settings**, then **Pages** in the side bar, **Add a domain**: `gofrado.app`
- [ ] GitHub shows a TXT record: a name that begins `_github-pages-challenge-gofrado`, and a code
- [ ] name.com, `gofrado.app`, **Manage DNS Records**: type **TXT**, that name as host (name.com adds `.gofrado.app` itself), the code as answer, **Add Record**
- [ ] Back at GitHub, **Verify**. It can take up to a day; then **Continue verifying** from the menu beside the domain. Leave the TXT record in place for good

## Part 2: when the lead says so. The site becomes public

- [ ] The lead asks your yes and merges the pages into `main` of `gofrado/site`
- [ ] `gofrado/site`, Settings, Pages: branch `main`, folder `/ (root)`, **Save**. Custom domain `gofrado.app`, **Save**
- [ ] name.com, **Manage DNS Records**: delete the A record `91.195.240.94`. Leave the MX and TXT records
- [ ] Add four **A** records with an empty host: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
- [ ] Add one **CNAME**: host `www`, answer `gofrado.github.io`
- [ ] GitHub, the same Pages page: tick **Enforce HTTPS** when it can be ticked (up to a day). Until then a browser refuses the site: `.app` addresses open only with a certificate
- [ ] Right: https://gofrado.app shows Home with a lock, and Support shows the address

`gofradoapp.com` can wait.

Sources: name.com, "Adding email forwarding" and "Setting up email with MX records"; GitHub Docs, "Verifying your custom domain for GitHub Pages" and "Managing a custom domain for your GitHub Pages site".
