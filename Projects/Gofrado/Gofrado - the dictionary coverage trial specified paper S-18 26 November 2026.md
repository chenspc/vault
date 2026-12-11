# Gofrado: the dictionary coverage trial, specified (paper S-18, 26 November 2026)
#gofrado/papers

*From a subagent (Opus) for the lead chat, 26 November 2026. The paper is `duo-reports/2026-11-26-papers/S-18-the-coverage-trial-specified.md`. **Checked by the lead (26 Nov 04:12).** What I checked, and how: (1) every count the paper says it measured, by my own queries on the scratch copy of the knowledge base, counts only: the 5,981 words with a sentence, the four groups and their shares, one sense against several in each, and the linked Oxford senses. **All agree, the 87% too** (7,652 of 8,546 sentences; my query at 01:27 was the wrong one). One figure I could not reproduce, and it changes nothing: the paper says 5,903 stored Oxford entries, I count 6,713 (their 15,186 senses agree). (2) The three sources' own pages, read again by me at 04:11: the raw file's size and dates, the English-only file marked deprecated, WordNet 2025's file and licence: as the paper says. (3) The cost table, worked again from the prices the usage ledger holds: $4.60. (4) The samples' sizes against the margins it claims: right. **Not checked, because nobody can before the first run:** how many tokens a call takes, how long the fetch takes, the size of the English extract. The tool is not briefed until you have answered the questions below: two of them are about what may be sent to Claude.*

## Questions first

**1. Pass marks: the paper's (stricter per group of words, with checks on the judge), or S-14's?**
> The paper's. They hold for rare words and phrases as well as overall, the judging model must pass its own checks first, and "as good as your card" is defined so you can answer it blind.

Your answer: As suggested. However, please clarify in the future, expecially in a quote block, that the lead/Claude made the comment. I believe you already do in newer messages. We previously have a Claude block in other Bear note, use that.

> [!NOTE] Claude
> **The lead, 3 December, 23:54:** Taken: the paper's pass marks. And understood: from now my comments in your Bear notes stand in a block like this one, headed "Claude", as in your reading notes. The four suggestions in this note's quote blocks were the paper's and mine, written on 26 November without saying so. 

**2. Rate the Chinese too, on the same 60 pairs?**
> Yes. About five minutes more, and it settles whether a model's Chinese can be the default.

Your answer: As suggested.

> [!NOTE] Claude
> **The lead, 3 December, 23:54:** Taken: the Chinese is rated too, on the same 60 pairs.

**3. May one check of the judge give Claude your stored Oxford senses, on your Mac?**
> Yes. Explain already does this for your own use; without it the judge rests only on decoys and your own 20-verdict audit.

Your answer: As suggested. 

> [!NOTE] Claude
> **The lead, 3 December, 23:54:** Taken: one check of the judge may give Claude your stored Oxford senses, on your Mac, in a run that you start yourself.

**4. A cap of $8 for the run (estimate $4.60), and your words kept only in `~/Gofrado-private/`, outside Dropbox?**
> Yes to both. The cap stops a runaway; a folder outside Dropbox and the connected folders cannot be opened by a chat by accident.

Your answer: Yes to both. But one question: where is such cost deduced from, the credit outside the usage quota?

> [!NOTE] Claude
> **The lead, 3 December, 23:54:** Taken: a cap of $8, and your words only in `~/Gofrado-private/`.
> **Where the cost comes from:** from the balance of your Claude Console organisation, because the tool calls Claude's API with the key in your Mac's own file, as your Mac's service does. That is apart from your plan's usage limits (the weekly one and Fable's), and apart from the usage credits that pay for chat or Claude Code beyond those limits. Anthropic's pages say the Max and Ultra plans include monthly credits for the API ($100 and $200), claimed by linking a Console organisation to the plan, spent before any credit you bought, and gone at the end of each billing cycle. So if your Console organisation is linked to your plan, the trial's few dollars come out of that month's included credit; if not, out of credit you bought. I cannot see your Console and do not know which.
> **What happens next:** the tool is a piece of the next run, built in the workshop with a stand-in for Claude and made-up words. You then run it on your Mac yourself, with your key; no chat runs it or sees your words. Its results come back as counts and shares only.

## The short of it

- **One tool, run by you on your Mac with your key; no chat runs it.** One command does the unattended part (about an hour); then a page on your own Mac asks you for about 20 minutes
- **Three open sources:** Wiktionary's English entries, Open English WordNet 2025 and ECDICT. kaikki.org's English-only file is marked deprecated, so the tool takes the 2.9 GB raw file and keeps English. About 3.3 GB of disk at the peak, 0.3 to 0.4 GB after
- **300 words and phrases, drawn by a seeded script** through the service's read-only door, in four groups: common, middling, rare, phrases. Rare words and phrases are sampled more heavily than S-14 proposed, because that is where open sources may fall short, and the results are weighted back to the whole knowledge base
- **Three questions:** is the word there; does an open sense fit your sentence (judged by Opus 5.5, itself checked four ways, one of them by you); are glosses written from open senses as good as your cards' (60 pairs, side by side, blind, six repeated to see how steady the ratings are)
- **Pass marks are fixed in the code before the run**, with what each outcome leads to. All pass: open sources for the sold app's dictionary, no letter to Oxford
- **About 530 Opus calls, about $4.60**, not batched (the service has no batch door; the saving would be about $2.30). Refusals by the content filter are counted and left
- **Results, counts and shares only**, go to `duo-reports/coverage-trial/` for the lead; everything holding your words stays in `~/Gofrado-private/`
- With the Mac out of reach: the Mac's only

Nothing is built yet; the builder takes it from the paper once you have answered.