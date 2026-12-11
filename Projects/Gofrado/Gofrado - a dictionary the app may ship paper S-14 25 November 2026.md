# Gofrado: a dictionary the app may ship (paper S-14, 25 November 2026)
#gofrado/papers

The lead's digest, 25 November 2026, 21:07, of the paper you asked for at 20:51. The paper is `duo-reports/2026-11-25-without-a-mac/S-14-a-dictionary-gofrado-may-ship.md` in Dropbox: 6,987 words, by a subagent (Opus, high), written between 20:52 and 21:06. Nothing was bought, signed up for, downloaded or sent. It gives no legal advice, and neither do I: it says what each licence page states and names the questions for a lawyer.

## Questions first

**1. Should a sold app's cards carry no publisher's text at all?**
> Paper and lead: yes. A card is kept for years, synced and exported to Anki. Every publisher's standard terms the paper read forbid keeping or passing on their text, and Oxford's ask for it to be removed when the licence ends.

Your answer:

**2. Is share-alike acceptable?** The best open source for rare literary senses, Wiktionary, is under CC BY-SA. As the paper reads the licence's summary, the dictionary file built from it would be published under the same licence (a download on the app's website, with a credits page in the app), and the app's own code would not be. Whether that reading holds is the first question for a lawyer.
> Paper and lead: yes in principle, with a lawyer's word before release.

Your answer:

**3. May a coverage trial run on your knowledge base, on the Mac, reporting counts and shares only?** 300 words and phrases drawn by script without printing any. It asks: is the word in the open sources; is there an open sense that fits your sentence; are glosses written from open senses as good as your cards' (60 pairs shown to you alone, side by side, blind). Pass marks are set beforehand. About 400 Opus calls, under $5. It is the one way to know whether open data covers the rare words you actually meet.
> Paper and lead: yes. It would be run by you in one command, as the benches are; I would have it written as a piece of a later run.

Your answer: Yes

**4. Write to Oxford now, or after the trial?**
> Paper and lead: after. The enquiry is drafted in the paper (Part D), in your voice. Send it only if the trial shows the open route falls short, or if you want Oxford as a paid extra.

Your answer:

**5. Is a Chinese gloss written by a model acceptable as the default?**
> Paper and lead: yes. Your cards' Chinese is already written by Claude, with Oxford's bilingual entry only as a reference; and the paper found no open English-to-Chinese source that is both clean in where it came from and good enough alone.

Your answer:

**6. An hour with an intellectual-property lawyer before the App Store release (not before testers)?** The paper lists six questions for that hour.

Your answer:

## The short of it

- **Oxford's API is affordable for look-up and closed to everything else Gofrado does with a dictionary.** Plans start at £50 a month, billed yearly; an Enterprise licence starts at £5,000 a year for each language. The business terms forbid storing an entry beyond the session, using it with any AI tool (prompting and grounding are named), and passing it on without written approval; and when the licence ends the text must leave the product. So on the standard terms there can be no Oxford entry on a card that is kept and exported, and no Oxford senses given to Claude to choose from. Both would need a negotiated licence whose price is "ask us". English to Chinese from Oxford is not confirmed
- **iOS shows its own look-up sheet and gives an app no text.** Nothing new in iOS 27 that the paper could find
- **Open data can do every job:** Wiktionary for senses, British pronunciation and phrases; Open English WordNet (credit only, no share-alike) as a cleaner, thinner fallback; your own frequency lists for the bands
- **A correction to my brief:** I wrote that the BNC/COCA table cannot be shipped. Paul Nation's resources page offers his lists under CC BY-SA or the GPL, so the family bands may be shippable with credit. Not confirmed for the exact file: a question for the lawyer, or an email to Nation
- **Your cards are already mostly Claude's own words:** 9,193 of the 9,724 senses in your knowledge base are compressions written by Claude from Oxford's senses (counted in a scratch copy, nothing printed). A sold app can do the same from open senses

## What the paper would ship

- **For look-up:** an open sense list inside the app (about 15 to 20 MB), working offline; a model picks the sense that fits the sentence and explains it, with a Chinese gloss (the phone's own model by default, Claude when the reader has it); a "Full entry" button opens iOS's own sheet, which is where a reader who has Oxford installed sees Oxford
- **For cards:** senses written by a model in its own words from the open senses, each with a lasting id of our own; no publisher's text, so a card can be kept, synced and exported for good
- **Oxford stays on your Mac,** for your own cards, as you asked

## What each can do

| | Look-up | A card kept and exported | A model grounded on it | British IPA | Chinese | Fixed cost |
|---|---|---|---|---|---|---|
| Oxford API, standard plans | yes | no | no | yes | not confirmed | from £600 a year |
| Oxford, Enterprise | yes | by agreement, price unknown | by agreement, price unknown | yes | not confirmed | from £5,000 a year a language |
| Cambridge, Collins, Merriam-Webster | yes | no, on standard terms | unknown | in part | Cambridge in part | ask |
| iOS's look-up sheet | shown only | no | no | the reader's own dictionaries | the reader's own | nothing |
| Open data | yes | yes, with credit and share-alike | yes | yes | in part | nothing |
| Written by a model from open data | yes | yes | it is the model | from the open data | yes | per use |

## What it costs

- **Open data:** nothing a month; build work once; an optional pass by a model over the whole dictionary, $140 to $550 once (the paper's estimate)
- **A model on top:** between about $0.03 and $0.90 a reader a month, nearly all of it for making cards. At 1,000 readers, about $30 to $870 a month, by which models are used
- **These use the paper's own guess of a reader** (120 look-ups and 26 cards a month). S-13 guessed differently (its light reader makes 60 cards), so the two papers' monthly totals are not on one footing. The cost of one card is the same in both: $0.015 by Opus today

## What I checked, and what nobody has

- [x] Oxford's terms, read on its page at 21:06: no storing beyond the session without an Enterprise licence; no use with any AI tool; no passing on without written approval; the text removed at the licence's end; a mobile app and commercial use allowed. All as the paper has them
- [x] Oxford's Enterprise price, "from £5,000 a year per language", on its front page
- [ ] Not readable by anyone: Oxford's pricing page for the standard plans (it loads by script), so each plan's allowance of calls is unknown
- [ ] Not measured: how well the open sources cover your words. That is what the trial is for
- [ ] Not checked: the size of the Wiktionary extract; Apple's own documentation page for the look-up sheet (its wording came by way of Apple's forums)

## Sources

- [Oxford Dictionaries API, terms and conditions](https://developer.oxforddictionaries.com/api-terms-and-conditions)
- [Oxford Dictionaries API](https://developer.oxforddictionaries.com/)
- The paper's own list, with a link for every licence and price