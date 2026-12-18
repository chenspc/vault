# Gofrado: a website and a community, plans to choose from (28 November 2026)
#gofrado/plans
The evening's index is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]].

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**
From the lead's helper, 28 November 2026, 19:06, for Chen's word of 18:47 to 18:52.

**In short.** You need a small website before you submit to the App Store, because Apple asks for a privacy policy address and a support address. You do not need a community yet. The cheapest sound start is a static site built from a private GitHub repository and served free by Cloudflare Pages, with mail at your own domain through iCloud+. A forum can wait until you have testers, and when it comes, Discourse now has a free hosted plan worth trying before you rent a server.

**How this was made.** Every price below was read today, 28 November 2026, on the provider's own page (links at the foot). Dollar prices are turned into pounds at **1 GBP = 1.30922 USD** and euro prices at **1 EUR = 0.8340 GBP**, both as shown by Trading Economics for 27 November 2026 (the latest close on the page). Pound figures are rounded and are a guide only. Hours of your time are my estimates, not measured. Where a page did not load or did not say something, I say so and do not fill it in. The same text is in the file `/home/claude/work/ui/out/website-community.md`, with Part C last there.

---

## Part C. Four whole plans, lightest to fullest

### Plan 1. "One page and a mailbox"

**What it has.** A static site on Cloudflare Pages: Home (with "tell me when" sign-up), Support, Privacy. Mail at your domain through iCloud+. Visits counted by Cloudflare Web Analytics. Testers reach you by mail and TestFlight feedback. No community.

- [ ] Create `gofrado/site` (private) and the Astro project
- [ ] Write Home, Support, Privacy (privacy text checked by a lawyer)
- [ ] Connect Cloudflare Pages; point the domain; HTTPS on
- [ ] Add the custom mail domain in iCloud+; create `hello@` and `support@` addresses
- [ ] Turn on Cloudflare Web Analytics
- [ ] Buttondown free account for the sign-up field
- [ ] Paste Privacy and Support addresses into App Store Connect

**First year:** about **£0 to £12** (iCloud+ 50 GB if you do not already pay for it), plus domain renewals and any lawyer's fee. **Your time:** about 6 to 10 hours to set up, 1 hour a month.
**Leaves for later:** manual, release notes, posts, community.
**Move on when:** you send TestFlight builds to anyone outside the family.

### Plan 2. "Site with a manual, and a small hosted forum" (recommended second step)

**What it has.** Plan 1, plus the manual (Starlight in the same repo), release notes, posts with RSS, and a community on **Discourse's hosted Free plan** (2 staff, 500k page views, 20k emails, 5 GB), with a private Testers category. If the Free plan does not allow your own domain, use its address and link from the site. Alternative: GitHub Discussions in a public `community` repo if your testers are all on GitHub.

- [ ] Everything in Plan 1
- [ ] Add Starlight manual pages, one per tab, with screenshots from made-up fixtures
- [ ] Add `/releases/`, fed from the user half of each release note
- [ ] Add `/posts/` and RSS
- [ ] Sign up for Discourse Free; set categories, rules, first-post approval, a Testers group
- [ ] Link Community from footer and Support page
- [ ] Ask a lawyer L1 to L5 before opening the forum to the public

**First year:** about **£0 to £12** plus domain renewals and lawyer. **Your time:** about 15 to 25 hours to set up (most of it the manual), 3 to 5 hours a month (writing plus answering).
**Leaves for later:** your own forum server, a paid newsletter, Discord.
**Move on when:** you hit a Free plan limit (staff, email, storage), need plugins or your own domain on the forum, or want the data on your own server.

### Plan 3. "Own Discourse on a rented server"

**What it has.** Plan 2's site, plus Discourse on a Hetzner CPX12 (2 GB) in Helsinki, backups on, Brevo free for mail (Postmark if mail volume grows), off-server copy of backups.

- [ ] Everything in Plan 2's site
- [ ] Rent the server; SSH key; Ubuntu LTS
- [ ] `forum.` DNS record; run the Discourse installer
- [ ] Brevo account; SPF and DKIM records; test mail
- [ ] Automatic backups plus off-server copy; one test restore
- [ ] Unattended upgrades and fail2ban
- [ ] Categories, rules, moderation settings; move any posts from the hosted Free plan by export

**First year:** about **£144 to £280** (server and backups about £144 incl. VAT; Postmark would add about £137 if needed). **Your time:** about 8 to 12 hours to set up, 2 to 4 hours a month plus moderation.
**Leaves for later:** paid hosting, chat, more moderators.
**Move on when:** the forum's upkeep costs you more hours than £76 a month is worth to you, or you need uptime you cannot give.

### Plan 4. "Fully hosted, someone else's servers"

**What it has.** The same site, plus **Discourse Pro** ($100 a month: 5 staff, 100k emails, 20 GB, custom domain, plugins), Plausible for fuller visit counts, Buttondown with paid add-ons, and optionally a Discord server for chat, moderated by volunteers.

- [ ] Everything in Plan 2's site
- [ ] Discourse Pro trial, then subscribe; custom domain; import
- [ ] Plausible Starter; Buttondown add-ons as needed
- [ ] Discord Community server (rules channel, verified email, media filter), only with named moderators

**First year:** about **£917** (Discourse Pro) plus about £69 to £82 (Plausible) plus newsletter add-ons; roughly **£1,000 to £1,100**. **Your time:** about 6 to 10 hours to set up, 3 to 6 hours a month, almost all moderating and answering.
**Leaves for later:** Business plan, staff.
**Move on when:** you have thousands of users and income to match.

### Which I would start with

- Start with **Plan 1** now: it is what Apple requires and costs about nothing.
- Move to **Plan 2** when the first outside testers arrive: the manual saves you mail, and Discourse's Free plan gives a forum with no server to run.
- Go to Plan 3 or 4 only when a limit or the hours force it; most of the cost difference is your time.

### Questions for Chen

1. Shall the site live on Cloudflare Pages from a private `gofrado/site` repo (my suggestion), or on GitHub Pages from a public repo?
   Your answer:
   Suggestion: Cloudflare Pages, private repo. GitHub Pages' rule against running an online business on it, and the need for a public repo on the free plan, both count against it.
2. Which domain is the main address for the site, and which one redirects to it?
   Your answer:
   Suggestion: the `.app` domain as main, the `.com` redirecting to it.
3. Mail at the domain: iCloud+ (you are already in Apple's world) or Fastmail?
   Your answer:
   Suggestion: iCloud+, with `support@` and `hello@`. Move to Fastmail only if you need shared mailboxes or rules iCloud lacks.
4. Shall the manual be built with Starlight in the same repository as the site? **Goes with question 1 of [[Gofrado - the User Manual a first draft 28 November 2026|Gofrado: the User Manual, a first draft (28 November 2026)]] (where the manual lives). Answer that one first; this one is how, once it is on the site.**
   Your answer:
   Suggestion: yes. One build, one look, all Markdown an LLM session can edit.
5. Before release, should Home have a "tell me when it is out" sign-up?
   Your answer:
   Suggestion: yes, Buttondown free (up to 100 subscribers), one field, no other tracking.
6. For the first outside testers, where should they talk: mail and TestFlight only, a private Discourse category, or GitHub Discussions?
   Your answer:
   Suggestion: mail and TestFlight for the family; a private Testers category on Discourse's Free plan once there are more than about five.
7. Do you want a chat place (Discord) at any stage?
   Your answer:
   Suggestion: not until someone other than you will moderate it.
8. Will you take the legal questions L1 to L8 to a solicitor before the privacy page goes live and before any forum opens?
   Your answer:
   Suggestion: yes, as one short consultation, together with the sole trader or company question.
9. Shall a builder session draft Home, Support and Privacy (privacy as a draft for the lawyer) in a new `site` repo?
   Your answer:
   Suggestion: yes, as a brief for the workshop, using only made-up books in screenshots.

---

## Part A. The website

### A1. What the site is for, in order of need

| Order | Need | Why | When |
|---|---|---|---|
| 1 | **One page that says what the app is** | Anyone who hears the name needs somewhere to land; also App Store Connect's optional Marketing URL | Before TestFlight to outsiders |
| 2 | **Privacy policy page** | Apple's Review Guidelines (5.1.1(i)) ask every app to link its privacy policy both in the App Store Connect metadata and inside the app, where it is easy to find. App Store Connect lists the Privacy Policy URL as required for iOS and macOS apps | Before first submission |
| 3 | **Support page with real contact details** | App Store Connect marks the Support URL as required, and says the page it opens must give real contact details (a legal address, an email address, a telephone number) where local law asks for them. Review Guidelines 1.5 asks that the app and its support page both give users an easy way to reach you | Before first submission |
| 4 | **The manual** | You asked for a user manual; it also cuts support mail | With the first public build |
| 5 | **Release notes** | Testers want to know what changed; you already write notes per release | From the first TestFlight build |
| 6 | **Posts and tutorials** | Reading habits, how to scan a page, how Cards work | After release, when there is something to say |
| 7 | **A way to write to you** | Covered by item 3 at first: a plain mail address. A form only if spam becomes a problem | Before first submission |

- [ ] **A question for a lawyer, not answered here:** what legal address and telephone number you must publish as a sole trader or as a company, and whether a PO box or virtual office address is acceptable. Apple's page asks for these details "as may be required by local law".

### A2. Design approach

**Take the look from the app, not from a template.** From the contact sheets in the workshop (P-06 sheets), the app is: system font, grey grouped background with white rounded panels, one blue for actions, orange only for warnings, green for done, a serif for the word being studied ("temper", "bide"), and one drawn object, the wooden bookcase. The site should use the same four things and nothing else.

**Pages and what is on each**

| Page | What is on it |
|---|---|
| Home `/` | Name, one sentence, one picture of the app on the Duo, the App Store button (or "Coming soon, tell me when" before release), three short sections (Read, Keep words, Learn them), footer |
| Manual `/manual/` | Getting started, then one page per tab (Today, Library, Capture, Cards, Streaks, Settings), a search box, "last changed" date on each page |
| Release notes `/releases/` | One entry per version, newest first, only what a user sees; your "workshop" half stays private |
| Posts `/posts/` | Dated posts and tutorials, an RSS feed |
| Support `/support/` | Mail address, what to include in a report, links to the manual and (later) the community, the contact details Apple asks for |
| Privacy `/privacy/` | The privacy policy, dated, with a change log at the foot |
| Terms `/terms/` | Only if a lawyer says you need one beyond Apple's standard licence |
| Press kit `/press/` | Later: icon, screenshots, one paragraph |

**What the first page must do in five seconds**

- [ ] Say what it is: "A reading companion for iPhone, iPad and Mac." (Drafts does this with a five-word headline plus the list of devices.)
- [ ] Say what it does for you in one line: tap the words you do not know as you read, keep them, and learn them.
- [ ] Show the app, once, large: a real screen, not an illustration.
- [ ] Give one action: the App Store button, or before release a single field for an email address.
- [ ] Nothing else above the fold: no carousel, no cookie banner, no video that plays itself.

**Type and colour, in a few lines**

- Text: the reader's system font (`system-ui, -apple-system`), so it looks like the app on Apple devices and loads nothing. Serif (`ui-serif, Georgia`) only for headwords and quotations, as in the app.
- Sizes in `rem`, body at least 17 px equivalent, line length about 65 characters.
- Colour: one accent (the app's blue) for links and buttons; orange only for warnings in the manual; the app's grey for page background and white panels; dark mode by `prefers-color-scheme`, matching the app's dark mode.
- Pictures: screenshots in a device frame only on Home; plain screenshots in the manual.

**Accessibility as rules** (my rules, set to the common WCAG 2.2 AA level; I did not read the WCAG pages today)

- [ ] Text contrast at least 4.5 to 1; large text 3 to 1.
- [ ] Every page usable by keyboard alone; visible focus ring.
- [ ] Text can be enlarged to 200% with no loss; nothing in fixed pixel heights.
- [ ] Every screenshot has alt text that says what the screen shows.
- [ ] Headings in order; one `h1` per page; real lists and tables.
- [ ] No motion unless `prefers-reduced-motion` allows it.

**Speed as rules**

- [ ] No JavaScript on Home and Posts; the manual's search may load its own small script.
- [ ] No web fonts, no third-party scripts except a cookie-free counter.
- [ ] Home under 300 KB in total; images in AVIF or WebP with width and height set.
- [ ] Lighthouse performance and accessibility at 95 or more, checked on each change by the build.

**App sites worth learning from (looked at today)**

| Site | What it does well | What to take |
|---|---|---|
| Bear (bear.app) | Headline names the thing and the platforms; the page is built from real app screens and sample notes; footer has Help, Contact, Community forum, Privacy, Blog | Use real Gofrado screens with made-up books; a clear footer with Support, Manual, Community, Privacy |
| Drafts (getdrafts.com) | Five-second clarity: the headline "A Different Kind of Notes App", a free download label, device list, store buttons; footer has User Guide, Community forums, Terms, Privacy. Made by one developer | The model closest to you: one person, a short home page, a separate manual, a Discourse forum |
| iA Writer (ia.net/writer) | One sentence headline, "Keep your hands on the keys and your mind in the text"; few buttons, plenty of space, short plain copy; the page claims every feature has to justify being there | Plainness as a rule; bold lead-ins and short text, which matches how you like to write |
| Things (culturedcode.com/things) | A blog with dated posts per OS release, Help and Contact pages, a status board and newsletter, and **no forum** | Shows a good app can do without a community: support by mail plus a well kept manual |

### A3. Ways to build and host it

| | **Static generator on Cloudflare Pages** (Astro with Starlight) | **Static generator on GitHub Pages** | **Hosted site builder** (Squarespace) | **Hosted docs tool** (GitBook) for the manual |
|---|---|---|---|---|
| Cost for a year | **£0** (free plan: "unlimited sites, seats, requests, and bandwidth", 500 builds a month) | **£0** for a public repo; private repos need a paid GitHub plan | Basic **£12 a month on annual billing, £144 a year** (Core £17, £204) | Free plan has **no custom domain**; Essential **$65 per site a month plus $12 per user** on annual billing, about **£706 a year** |
| Repository can stay private | Yes | No on the free plan | Not a repository | Can sync with Git |
| Commercial use | Not restricted on the page I read | GitHub says Pages is not meant to be free hosting for running an online business, nor for commercial software sold as a service | Yes | Yes |
| What you look after | Node and Astro updates now and then; the build | The same, plus a GitHub Actions workflow | Nothing technical; content only | Content only |
| How an LLM session keeps it up | Very well: all pages are Markdown in the repo; a session edits, opens a pull request, Cloudflare builds a preview per branch | The same | Poorly: changes are made in a web editor, not from the repository | Partly: Git sync works, but the look is GitBook's |
| Fit for you | **Best** | Good for a test, weak for a paid app | Fine if you never want to touch it, but nothing lives in GitHub | Too dear for one manual |

A note on manual tools. **Material for MkDocs** (Python) would suit your Python habit, but its own site says it "reaches end of life on May 5, 2027" and names **Zensical** as its successor; Zensical's PyPI listings I saw are still at 0.0.x versions. **Starlight** is Astro's documentation theme, made with `npm create astro@latest -- --template starlight`, and sits in the same site as Home, Posts and Release notes. That is one repository, one build, one look.

**Set-up: static site on Cloudflare Pages (recommended)**

- [ ] Create a private repo `gofrado/site`.
- [ ] Run `npm create astro@latest -- --template starlight`; keep Starlight for `/manual/`, add plain Astro pages for Home, Support, Privacy, Releases, Posts.
- [ ] Write the CSS from A2 (system fonts, the app's blue and greys, dark mode); no UI framework.
- [ ] In Cloudflare, create a Pages project connected to the GitHub repo; build command `npm run build`, output `dist`.
- [ ] Point the domain at it (apex and `www`), and turn on HTTPS. (The `.app` ending works only over HTTPS; I know this but did not check a page today.)
- [ ] Add a `CLAUDE.md` with the rules in A2, the word list from the app, and "never publish personal data".
- [ ] Add a check in GitHub Actions: build, link check, Lighthouse score.
- [ ] Put the privacy and support pages live, and paste their addresses into App Store Connect.

**Set-up: GitHub Pages** (if you prefer to stay inside GitHub)

- [ ] Make a public repo for the site only.
- [ ] Enable Pages in the repo settings.
- [ ] Publish by a GitHub Actions workflow.
- [ ] Add the custom domain.

Limits: site up to 1 GB, soft 100 GB a month bandwidth, soft 10 builds an hour.

**Set-up: Squarespace**

- [ ] Choose Basic on annual billing.
- [ ] Pick the plainest template.
- [ ] Add the pages by hand.
- [ ] Connect the domain.

Nothing to maintain, nothing in Git.

**Set-up: GitBook for the manual only**

- [ ] Choose the Free plan on a GitBook address, or Essential for your own subdomain.
- [ ] Connect Git sync to a `manual` folder.

Not recommended at that price.

### A4. The small things with costs

| Item | Choice | Price on the page today | Pounds a year | Notes |
|---|---|---|---|---|
| Domain | Already bought | I did not look up renewal: it depends on your registrar | Not checked | Keep both domains on auto-renew |
| Mail at the domain | **iCloud+** custom email domain | 50 GB £0.99 a month (UK) | **£11.88** (nothing extra if you already pay for iCloud+) | Apple says that once set up you can send and receive from that domain on iPhone, iPad, Mac and Windows; needs a primary iCloud Mail address |
| | Fastmail Individual | $5 a month billed yearly ($60), tax extra | about **£46** | Fastmail's page shows dollars only; check UK price at checkout |
| Counting visits without tracking | **Cloudflare Web Analytics** | Free | **£0** | "does not use any client-side state, such as cookies or localStorage"; no fingerprinting, per the page |
| | GoatCounter | Free for reasonable public use; very high traffic should self-host | **£0** | "No tracking of personal data"; open source |
| | Plausible Starter | $9 a month, up to 10k page views; yearly shows "2 months free" (I take that to be $90, not shown) | about **£69 to £82** | 30-day free trial |
| Newsletter | **Buttondown** | Free for the first 100 subscribers; sending from your domain included | **£0** at first | Paid add-ons from $9 a month; the base paid rate was not shown on the page |
| | Brevo | Free: 300 emails a day; Starter $9 a month or $97 a year | £0, or about **£74** | Also useful as the forum's mail sender (Part B) |

---

## Part B. The community

### B1. What a community is for at each stage

| Stage | What it is for | What it is not for | Fitting place |
|---|---|---|---|
| **Before release** (you alone) | Nothing yet. A page that says "coming" and a mail list | A forum with no posts looks dead | Newsletter sign-up only |
| **First release to a few people** (friends, family, 5 to 30 testers) | Bug reports, "how do I", ideas, all seen by you; testers see each other's reports so you answer once | Public discussion, marketing | TestFlight feedback plus mail, or a private board (GitHub Discussions in a private repo, or a Discourse category only testers can see) |
| **Hundreds of users** | Answers that users find by search before mailing you; feature requests with votes; announcements; tips people share | Real-time help from you at all hours | A searchable forum (Discourse); chat only if someone else will moderate it |

### B2. The choices

| Choice | Monthly | Year (in pounds) | Set-up | Looking after it | Who holds the data |
|---|---|---|---|---|---|
| **Discourse, hosted by its makers: Free** | $0 | **£0** | Sign up, choose a name | Moderation only; updates done for you | Discourse (CDCK) |
| **Discourse hosted: Pro** | $100 | **about £917** ($1,200) | Sign up, custom domain | Moderation only | Discourse; you can export |
| **Discourse hosted: Business** | $500 | about £4,580 | As above | As above | As above |
| **Discourse on a rented server** (Hetzner CPX12, Helsinki, plus backups, plus free mail tier) | €9.99 + about €2.00 backups, plus VAT | **about £144** incl. 20% VAT | 3 to 6 hours | Updates by one click; watch disk and mail; restore test twice a year; about 1 to 2 hours a month plus moderation | You, on your server |
| Same on DigitalOcean (2 GiB droplet, weekly backups) | $12 + $2.40 | **about £132** (tax not stated on page) | As above | As above | You |
| **Flarum** on a rented server | Server as above (needs PHP 8.3+, MySQL or MariaDB, SSH) | about £120 to £144 | 4 to 8 hours, more fiddly than Discourse's installer | PHP and extension updates by hand | You |
| **GitHub Discussions** | Price not stated on the page I read | Likely £0 (not verified) | Minutes: Settings, Features, Set up discussions | Moderation only | GitHub (Microsoft) |
| **Discord server** | Whether Community features cost anything was not stated on the page I read | Likely £0 (not verified) | An hour: rules channel, verified email, media filter | Real-time; needs moderators awake when you are not | Discord |
| **Subreddit** | I could not reach Reddit's own help page today | Not verified | Not verified | Moderation; Reddit's rules apply | Reddit |

**Discourse hosted by its makers (read today)**

| Plan | Price | Staff seats | Page views a month | Emails a month | Storage |
|---|---|---|---|---|---|
| Free | $0 | 2 | 500k | 20k | 5 GB |
| Pro | $100 a month | 5 | 500k | 100k | 20 GB |
| Business | $500 a month | 15 | 500k | 300k | 100 GB |
| Enterprise | Custom | Unlimited | 1M+ | 1.5M+ | 200 GB+ |

Pro and Business have a free trial. The page lists custom domain and themes under Pro; **whether the Free plan allows your own domain did not render clearly**: check before relying on it. No annual price was shown.

Set-up (hosted Free):

- [ ] Sign up at discourse.org and choose a name.
- [ ] Set categories: Announcements, Help, Ideas, Bugs, Show and tell.
- [ ] Write the rules page.
- [ ] Turn on approval of first posts from new users.
- [ ] Link the forum from the site's footer and Support page.

**Discourse on a server you rent: real figures**

Discourse's own install guide (read today): minimum "1 GB (with swap)", recommended 2 GB or more RAM; 1 core minimum, 2+ recommended; 10 GB disk minimum, 20 GB+ recommended; Ubuntu LTS. Supported hosts include DigitalOcean, AWS, Google Cloud, Linode, Vultr and Hetzner. Mail (SMTP) is now optional: without it the installer uses Discourse ID sign-in, but digests and reply by email need SMTP. Updates: press Upgrade on the `/admin/upgrade` page, or run `./launcher rebuild app`. Let's Encrypt certificates are set up automatically. The guide recommends unattended upgrades and fail2ban. It does not describe backups beyond naming automatic backups as an optional feature and linking a guide I did not read.

| Part | Choice | Price on the page | Pounds a year |
|---|---|---|---|
| Server | Hetzner CPX12 (1 vCPU, 2 GB, 40 GB), Helsinki | €9.99 a month excl. VAT (Falkenstein/Nuremberg €11.99) | £120 incl. 20% VAT (£144 in Germany) |
| Smaller server | Hetzner CPX02 (1 vCPU, 1 GB, 20 GB), Helsinki | €5.49 excl. VAT | £66 incl. VAT; at the bare minimum, I would not |
| Server backups | Hetzner backups | "starting at €1.0980", which is 20% of the smallest plan; I take it to be 20% of the server price (inferred) | about £24 |
| Or | DigitalOcean 2 GiB, 1 vCPU, 50 GiB | $12 a month; backups 20% weekly, 30% daily | about £132 with weekly backups |
| Mail sending | Brevo free | 300 emails a day | £0 |
| | Postmark Basic | free tier 100 a month; Basic $15 a month for 10,000 | about £137 |
| Off-server copy of backups | Discourse can upload to object storage; I did not price it today | Not checked | Small |

Hetzner prices exclude VAT; the page has a country selector which I did not set to the UK, so the 20% is my assumption.

Set-up (rented server):

- [ ] Create the server with Ubuntu LTS.
- [ ] Add an SSH key.
- [ ] Point the `forum.` subdomain at its address.
- [ ] Run the installer from the Discourse guide.
- [ ] Set up Brevo or Postmark, with SPF and DKIM records.
- [ ] Enable automatic backups and an off-server copy.
- [ ] Turn on unattended upgrades and fail2ban.
- [ ] Do a test restore on a second, temporary server.
- [ ] Set the same categories and rules as above.

**Other forum software.** Flarum 2.0.0 is stable, MIT licensed, "Free Forever"; it is lighter to look at but needs PHP, a database and Composer, and its realtime feature needs a websocket process and a queue worker. Discourse is the more common choice among comparable apps (below).

**GitHub Discussions.** Can be turned on for a repository or an organisation (pick a "source repository"). Moderation: pin, delete, lock, mark answers, convert issues. Good for testers who already have GitHub accounts; a barrier for readers who do not.

**Discord.** A Community server needs verified email for members, the explicit media filter, a rules channel and an updates channel. Chat moves fast and is hard to search later, which is the opposite of a manual.

**What comparable apps do (looked at today)**

| App | Community | Notes |
|---|---|---|
| Anki | **Discourse** forum at forums.ankiweb.net | "Powered by Discourse"; 1,217 sign-ups and 2,169 posts in the last 30 days; admins include the developer and AnkiHub |
| Obsidian | **Discourse** forum (feature requests, bugs, in-depth talk) plus **Discord** (help and chat), plus a Chinese forum | Two places, each with a job |
| Bear | **Discourse** at community.bear.app; footer also links Reddit | 101 sign-ups, 367 active users, 500 posts in 30 days; nine moderators |
| Drafts (one developer) | **Discourse** forum; support by mail | 14 categories (News, Actions help, Scripting, Issues); runs on Discourse 2026.7.7 |
| Things | **No forum**: Help pages, Contact, a blog, newsletter, status board, social accounts | A respected app without a community |

### B3. Questions for a lawyer (named, not answered)

| Ref | Question | Official page |
|---|---|---|
| L1 | Is a forum for Gofrado's users a user-to-user service under the **Online Safety Act 2023**, and what must you do as its provider? The government's explainer says the Act covers services where users can post content or interact with each other, and names forums among them; every service in scope must assess the risk of illegal content and assess whether children are likely to use it. | [GOV.UK explainer](https://www.gov.uk/government/publications/online-safety-act-explainer/online-safety-act-explainer) |
| L2 | What does Ofcom expect from a **small, low-risk** service? Its page for small services lists, where risk is low: easy-to-find terms, a complaints tool and process, the ability to take down likely illegal content quickly, and a named person responsible for compliance whom Ofcom can contact. It also says "We are not setting out to penalise small, low risk services". Ofcom's own compliance checker page **would not load** today. | [Ofcom: helping small services](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/helping-small-services-navigate-the-online-safety-act) |
| L3 | Do you (or your company) need to pay the **ICO data protection fee** for the app, the site, the newsletter or the forum, or does an exemption apply? Today's tiers: Tier 1 £52 (micro: turnover up to £632,000 or no more than 10 staff), £5 off by direct debit. Exemptions cover processing only for purely personal or household purposes, or only for marketing, advertising and public relations, among others; the ICO adds that being exempt from the fee does not lift your other data protection duties. | [ICO fee guide](https://ico.org.uk/for-organisations/data-protection-fee/data-protection-fee/), [exemptions](https://ico.org.uk/for-organisations/data-protection-fee/data-protection-fee/exemptions/) |
| L4 | What must the **privacy policy** say to meet both UK GDPR and Apple 5.1.1(i) (what is collected, third parties, retention, how to ask for deletion), and does one policy cover app, site, newsletter and forum? | [Apple Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) |
| L5 | Do you need **terms of use** for the site and forum beyond Apple's standard app licence, and who should be named as the operator? | |
| L6 | Does a cookie-free visit counter need a consent banner under UK rules? | |
| L7 | If the app itself ever lets users share content with each other, Apple 1.2 asks for filtering, reporting, blocking and published contact details. Does a forum outside the app bring the app under 1.2? | [Apple Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) |
| L8 | Sole trader or company: how does each change your personal exposure for L1 to L5? (Also a question for an accountant.) | |

**How each plan may change who carries these duties (questions, not advice)**

- [ ] **Hosted Discourse (Free or Pro):** Discourse holds the data and runs the servers. Are you still the provider of the service under the Act, with Discourse only your processor? Does their data processing agreement cover what the ICO expects?
- [ ] **Discourse on your own server:** you are host, controller and moderator. Does that add any duty, such as security of the server and breach reporting, beyond the hosted case?
- [ ] **GitHub Discussions, Discord, subreddit:** the platform is the regulated service. Are you then only a moderator of a space on someone else's service, with fewer duties of your own? Does that change if the space carries your app's name and you are its owner?
- [ ] **No community at all (mail only):** is anything left beyond data protection for the mail you receive?

---

## What I verified and what I did not

- [x] Read today on the providers' own pages: Apple Review Guidelines 1.2, 1.5, 5.1.1(i); App Store Connect Support URL and Privacy Policy URL; Discourse pricing and install guide; Hetzner Regular Performance prices; DigitalOcean droplets; Postmark; Brevo; Cloudflare Pages and Web Analytics; GitHub Pages limits and Discussions; Squarespace; GitBook; Material for MkDocs; Starlight; iCloud+ UK prices and custom domain; Fastmail; GoatCounter; Plausible; Buttondown; Flarum; Discord Community; ICO fee and exemptions; GOV.UK Online Safety Act explainer; Ofcom small services; Anki, Obsidian, Bear, Drafts and Things sites.
- [ ] **Did not load:** Ofcom's page on checking how to comply with the illegal content rules (error at the site); Reddit's own help for creating a community (no official page found).
- [ ] **Not stated on the pages read:** whether Discourse Free allows a custom domain; Discourse annual prices; whether GitHub Discussions and Discord Community features are free; Plausible's yearly figure; Buttondown's base paid rate; Fastmail's UK price; your domain renewal price.
- [ ] **My estimates, not measured:** all hours; UK VAT on Hetzner (country not set); Hetzner backups at 20%.
- [ ] **Not checked today, from general knowledge:** `.app` needs HTTPS; WCAG thresholds.

## Sources (all read 28 November 2026)

- Apple, App Review Guidelines: https://developer.apple.com/app-store/review/guidelines/
- Apple, App Store Connect, Platform version information (Support URL): https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/
- Apple, App Store Connect, App information (Privacy Policy URL): https://developer.apple.com/help/app-store-connect/reference/app-information/app-information/
- Discourse pricing: https://www.discourse.org/pricing
- Discourse cloud install guide: https://github.com/discourse/discourse/blob/main/docs/INSTALL-cloud.md
- Hetzner Cloud: https://www.hetzner.com/cloud/ and https://www.hetzner.com/cloud/regular-performance/
- DigitalOcean droplet pricing: https://www.digitalocean.com/pricing/droplets
- Postmark pricing: https://postmarkapp.com/pricing.txt
- Brevo email API: https://www.brevo.com/features/email-api/
- Cloudflare Pages: https://www.cloudflare.com/en-gb/developer-platform/products/pages/ and limits https://developers.cloudflare.com/pages/platform/limits/
- Cloudflare Web Analytics: https://www.cloudflare.com/web-analytics/
- GitHub Pages limits: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- GitHub Discussions quickstart: https://docs.github.com/en/discussions/quickstart
- Squarespace pricing: https://www.squarespace.com/assets/pricing.txt
- GitBook pricing: https://www.gitbook.com/pricing
- Material for MkDocs: https://squidfunk.github.io/mkdocs-material/getting-started/
- Starlight: https://starlight.astro.build/getting-started/
- iCloud+ UK prices: https://support.apple.com/en-gb/108047 ; custom email domain: https://support.apple.com/en-gb/guide/icloud/mm0e4339d289/icloud
- Fastmail pricing: https://www.fastmail.com/pricing/us/
- GoatCounter: https://www.goatcounter.com/
- Plausible: https://plausible.io/ and https://plausible.io/docs/billing
- Buttondown pricing: https://buttondown.com/pricing
- Flarum: https://flarum.org/ and https://docs.flarum.org/install/
- Discord, enabling a Community server: https://support.discord.com/hc/en-us/articles/360047132851-Enabling-Your-Community-Server
- ICO fee: https://ico.org.uk/for-organisations/data-protection-fee/data-protection-fee/ and exemptions https://ico.org.uk/for-organisations/data-protection-fee/data-protection-fee/exemptions/
- GOV.UK, Online Safety Act explainer: https://www.gov.uk/government/publications/online-safety-act-explainer/online-safety-act-explainer
- Ofcom, helping small services: https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/helping-small-services-navigate-the-online-safety-act
- Ofcom, check how to comply (did not load): https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/check-how-to-comply-with-the-illegal-content-rules
- Exchange rates (GBP/USD 1.30922, EUR/GBP 0.8340, 27 November 2026): https://tradingeconomics.com/united-kingdom/currency
- App sites and communities: https://bear.app/ , https://community.bear.app/about , https://getdrafts.com/ , https://forums.getdrafts.com/ , https://ia.net/writer , https://culturedcode.com/things/blog/ , https://forums.ankiweb.net/about , https://obsidian.md/community
> [!NOTE] Claude
> **18 December 2026, 02:41: Google needs this site too.** Google Drive's "Publish app" (Google Auth Platform › Branding) is refused until the app has a **homepage URL and a privacy policy URL** (and probably the homepage's domain verified in Google Search Console). Until it is published, Drive sign-ins lapse every 7 days. Chen's word: set it up together, once, for both Apple and Google. The details: `team/plans/2026-12-18/google-drive-design-claude.md`, section 5.
