# Gofrado: what app and service hold that your rule forbids for other AI products (7 December 2026)
#gofrado/workshop

**Kept by the lead** (https://claude.ai/code/session_01AyWSDb2CB4jkd1YN6HESk8). Written on 7 December 2026 at 14:06, for your answer 238 (a). Your decision is question 243: [[Gofrado - questions for you 30 November 2026#51. What the other AI products may read, with the list in hand (7 December 2026)]]. All Gofrado notes: [[Gofrado - all the notes|Gofrado: all the notes]].
## In short

- **Two things your rule names stand in `app`, and both are in its history.** The tailnet name: two hosts, in none of `main`'s files since N-42, but in five commits of `main`'s history and on six probe branches. The team identifier: one line of the project file, there since the first shared commit.
- **`service` holds neither**, in its files or in its history.
- **Nothing else your rule names was found:** no key or token, no e-mail address, no log, no file of Anki's, no Oxford entry, no real card, nothing of finance.
- **Beside the rule:** your Mac's user name in a few fixtures, and the words Dropbox, CloudStorage and cowork where the service says what it reads.

Where it comes from: the probe P-24 (`team/reports/P-24.md`; a Claude room on the Studio, 13:49 to 13:58, reading only), and my own look at the places it could not judge. ==No value is written, there or here==: counts, file names and commits' names only. I checked the report and its list of calls by counts for each kind of value: 0.

## The list

| What your rule names | `app` | `service` | What mends it |
|---|---|---|---|
| The tailnet name | `main`'s files: 0. Two hosts on six branches that are not merged (`piece/P-05`, `P-10`, `P-15`, `P-17`, `P-20`, `P-21`) and in five commits of the history (`54a2737`, `636027f`, `6f80678`, `b0f0e5d`, `cb42d3f`) | Two lines of `README.md`, one made-up host. History: 0 | The branches: deleted by you. The history: only a new history |
| The team identifier | One line of `Gofrado.xcodeproj/project.xcproj`, with a value, since `54a2737` | Not there. In `tests/test_apns.py`, by my count, three ten-character stand-in values: two plainly made up, one not, none the project file's | The file: yours, in Xcode. The history: only a new history |
| A key or token | None. The one match is a constant of Apple's in `SpaceDatabase.swift` (read by me) | None real: every `sk-` value is plainly made up, and `.env.example` gives no name a real value. Two commits of the history hold a made-up key | Nothing |
| The env file, the service log | Not there | Not there (`.env.example` only) | Nothing |
| An e-mail address | None: the one match is a made-up web address in a check (read by me). Commits: 0 that are not `noreply` | Five, all made up. Commits: 0 | Nothing |
| Anki data, a real card, the word bank | None found. `Checks/fixtures/fsrs_vectors_his.json` says of itself that its parameters are Anki's defaults and that the service's own code made its cases (read by me) | None found | Nothing |
| The Oxford entries | None: each of the 20 fixtures that hold dictionary text says it is made up | The same, 7 fixtures | Nothing |
| Finance | None: the two matches are the word "broke" (read by me) | None: the twelve matches are "pawnbrokers" and a newspaper's section name (read by me) | Nothing |
| Your day's notes | Not found | One example in `README.md` (line 123) names a hub note by a title | You say whether that title is a real one |

Beside the rule:

| What | `app` | `service` |
|---|---|---|
| Your Mac's user name, in a path | 7 lines in 5 files | 2 lines in `tools/streaks_fixture.py` |
| The words Dropbox, CloudStorage, cowork | 22 lines in 12 files | 164 lines in 39 files (the README, the configuration, `.env.example`, tests) |
| "Oxford" as a place | 20 lines (your page "Our Oxford", and a made-up library) | 55 lines (the Friday sync and its documents) |
| Identifiers of Bear's shape | 3 lines, made up | 10 lines: examples, one constant of the code's own, two device names in a fixture (read by me, the identifiers masked) |

Five fixtures do not say where their data came from (four in `app`, one in `service`); two of them are the reference package's test vectors, by a line of their own. Nobody in the workshop can compare a fixture with your deck or your notes: "made up" is what its maker wrote.

## What only you can say

- [ ] Whether the one value in `service`'s `tests/test_apns.py` that is not plainly made up is a made-up one
- [ ] Whether the hub note named at line 123 of `service`'s `README.md` is a real note of yours, and whether that matters
- [ ] Whether your Mac's user name and the folder words matter to you for another AI product; your rule does not name them

## What each mend costs

- [ ] **The team identifier in the project file:** yours, in Xcode (the value kept in a file that is not committed). I write the steps when you choose it
- [ ] **The six probe branches:** six lines of yours, after I have kept each branch's work as a patch in `team`
- [ ] **A made-up user name in the fixtures:** one small piece of checks
- [ ] **The history of `app`:** only a new history takes the two out: a new repository begun from the mended files, as at 0.42.0, with the old one kept private and closed to the other services. My estimate, not tried: about an hour of yours (the repository, the rooms' keys and clones, Xcode's remote) and a quiet point between two cuts
