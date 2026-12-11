# Gofrado: where a sold app is served from, and what it costs (paper S-13, 25 November 2026)
#gofrado/papers

The lead's digest, 25 November 2026, 21:05, of the paper you asked for at 20:51 ("start S-13 and S-14 as well"). The paper is `duo-reports/2026-11-25-without-a-mac/S-13-where-a-sold-gofrado-is-served-from.md` in Dropbox: 6,944 words, by a subagent (Opus, high), written between 20:52 and 21:04. Nothing was bought, signed up for or contacted. It gives no legal or tax advice, and neither do I: it names the questions for a lawyer and an accountant.

## Questions first

Only the first three bear on work soon. The rest can wait until there are testers or a price to set; I list them so that you know they are coming.

**1. May the app keep a ledger of its own use of Claude: per job, a count, the tokens in and out, and the cost, with no text?**
> Paper and lead: yes, from the first day your own key is on the phone (step 2 of the S-12 path). Every cost figure below is an estimate until that ledger exists; it is how a price gets real numbers.

Your answer: yes

**2. Would you look at what your Claude Console has billed for the Mac's key in the last weeks, and tell me the rough monthly figure?** The paper puts your own use at about $22 a month on today's models. I would like to know whether that is near. I do not look at the Console or the key myself.

Your answer:

**3. Which iPhones and which iOS do your first testers have?** The route with no server (Anthropic's App Attest) needs a real iPhone on iOS 27. A tester on an older iOS needs a small relay instead, about $5 a month.

Your answer:

**4. When testers come: may their use of Claude be paid by you, in a Console workspace of its own with a monthly spending limit (say $50)?**
> Paper: yes: no key for a tester to handle, no server to run, and the limit is the ceiling of what a fault or a misuse can cost. Lead: agreed as the first road for a handful of testers. The paper could not confirm whether a workspace's spending limit blocks requests or only warns; that must be checked in the Console before relying on it.

Your answer:

**5. The Mac Studio: kept out of serving other people?**
> Paper and lead: yes, except perhaps as a small relay for two or three family testers for a few weeks. Today's service is one person's: run for others at home it would put their traffic on your network and point at your own Bear, Anki and knowledge base.

Your answer:

**6. Later, for a paid release: a subscription with an allowance, and credits bought in the app for the costly jobs (pages read, cards made)?**
> Paper: yes: one flat price that covers a heavy reader is too dear for a light one. Lead: no need to decide now; the ledger and a month of testers will say more than any estimate.

Your answer:

**7. Later: a reader's own Claude key as an option for the few who want it?**
> Paper and lead: as an advanced setting, never the main road. Whether Apple accepts it beside in-app purchase is a question to settle first.

Your answer:

**8. For an accountant and a lawyer before the first paid sale, not before testers:** selling as yourself or through a company; enrolling in Apple's Small Business Program (15% in place of 30%); what you are in law for the words readers send to Claude under your account; the regulator's fee; a privacy policy. The paper lists these in its section B3.

Your answer (nothing needed now):

## The short of it

- **Only two jobs need anything of ours on a server:** Claude paid by us, and work done on a clock while the phone sleeps (with push). Everything else goes to the phone and iCloud (paper S-12)
- **Hosting is cheap; Claude is the cost.** A thin relay is about $5 a month up to 10,000 readers. Claude averages about $9 a reader a month on today's models, from $1.50 for a light reader to $70 for a heavy one. These are the paper's estimates from measured costs of the two large jobs and assumed habits of four kinds of reader
- **Two jobs make most of the bill:** a page photograph read by Fable 5.2, measured at about $0.06 each, and a card made by Opus 5.5, measured at $0.015 a word. Together they are three quarters or more of every kind of reader's cost
- **Two things would cut it:** cards made in batches with the long instructions cached, and the short jobs on the phone's own model, bring the average to about $5. If Apple's server model can read pages well enough, about $2. So the bench of Apple's models on the page job (S-11's next step) is what moves the price most
- **Apple keeps about 29% of a UK price** in its Small Business Program (VAT first, then 15%). To cover the average reader a flat subscription would need about $13 a month today, about $7 on the cheaper routes, before any margin or your time
- **The paper's advice:** testers on TestFlight in the mode without the Mac, with Claude through App Attest in a capped workspace; a small relay before the paid release; never today's whole service hosted for others

## Costs a month, as the paper gives them

| | 20 | 100 | 1,000 | 10,000 readers |
|---|---|---|---|---|
| Fixed in every shape: the Developer Program, and the regulator's fee if due | $8 + £4 | same | same | same |
| Nothing of ours on a server | $0 | $0 | $0 | $0 |
| A thin relay for Claude | $5 | $5 | $5 | $5 to $10 |
| The relay, with jobs on a clock and push | $5 | $5 | $5 to $10 | $10 to $30 |
| Today's whole service hosted for all | €9 to €15 | €9 to €25 | $100 to $200 | $400 to $1,000 |
| **Claude, if we pay it:** today's models / cheaper routes / Apple reads the pages | $186 / $101 / $37 | $930 / $507 / $186 | $9,300 / $5,100 / $1,900 | $93,000 / $51,000 / $19,000 |

## App Attest against a relay

The paper weighed the route I corrected myself on at 20:02.

- **App Attest** (no key in the app, no server of ours): right for testers and a small first release
- **Its weakness:** there is no reader in the token. One reader cannot be cut off alone; the only brakes are the workspace's spending and rate limits, which all readers share, so one misuser could use up the month for everyone; the only cut-off is revoking the whole integration and shipping an update. A count kept in the app can be reset by deleting the app. And it is a beta, on iOS 27 only
- **A relay** (about $5 a month) can check a purchase on our side, count use per reader, cut off one reader, choose the model per job, use the half-price batch route for cards, and serve older iPhones
- **Weighed by the paper, and I agree:** build the door to Claude so that both fit; begin with App Attest; add the relay before the paid launch or at the first sign of misuse

## What I checked, and what nobody has

- [x] Anthropic's prices for the four models the service uses, the half-price batch route and the cache prices: read on Anthropic's pricing page at 21:05, all as the paper has them
- [x] Cloudflare Workers: $5 a month, 10 million requests and 30 million CPU-milliseconds included, no charge for waiting: read on its page, as the paper has it
- [x] The arithmetic: each kind of reader's monthly figure, the mix's average of $9.30, and the price that covers it ($9.30 ÷ 0.708 = $13) all work out from the paper's own table
- [ ] **Estimates, not measurements:** the small jobs' costs (the service's own log is not mounted for the chats), how much each kind of reader uses, and the mix of readers. Each 5% of readers who are heavy adds about $3.50 to the average
- [ ] Not checked by anyone: whether a workspace's spending limit blocks requests; whether a one-hour token can be used outside the app; whether iOS 27 is the shipping release for your testers; whether a Cloudflare function can send Apple's push
- [ ] Prices are in each provider's own currency; none was converted

The subagent reported one slip: listing the backups folder showed some file names that hold a book's words. They went no further than its own tool output.

## Sources

- [Pricing, Anthropic](https://platform.claude.com/docs/en/about-claude/pricing)
- [Workers pricing, Cloudflare](https://developers.cloudflare.com/workers/platform/pricing/)
- [Apple Foundation Models: Claude for Foundation Models, Anthropic](https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/apple-foundation-models)
- [Small Business Program, Apple](https://developer.apple.com/app-store/small-business-program/)
- The paper's own list, with a link and the day read for every figure