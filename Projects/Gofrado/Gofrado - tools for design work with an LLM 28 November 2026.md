# Gofrado: tools for design work with an LLM (28 November 2026)
#gofrado/interface

**The chat that reads this note is the lead's: https://claude.ai/code/session_01AyWSDdwRXMyzA7iL4u3oQw**

From the lead's helper, 28 November 2026, 19:07, for Chen's word of 18:47 to 18:52. The evening's index is [[Gofrado - where to start at 23 -00 28 November 2026|Gofrado: where to start at 23:00 (28 November 2026)]].

Chen asked: "For the UI design investigation, also look for good tools people use with LLM for app design jobs." Below: three trials to make first, then corrections to the lead's first table, then every tool sorted by the job it does, what people say works, what to leave alone, and questions.

**How this was checked.** Every tool below was read today on its maker's own page or repository, with the link at the foot. Where I could only read a search result or a third party, it says so. "(not verified today)" means I did not read it at all today. I have used none of these tools.

**Two facts about Gofrado that decide most of what fits:**

- [x] **The app has no SwiftUI previews at all.** I searched the source for `#Preview` and `PreviewProvider`: none. Every tool that works from previews (Xcode's agent with the canvas, snapview, Prefire, SnapshotPreviews) needs them added first. The picture run's fixtures (`Debug/ScreenShow.swift`, `Checks/fixtures`) are the obvious data to feed them
- [x] **Builders may use no MCP tool and no skill** (`rules/permissions.md`, "Any MCP tool, any skill", refused since 26 November), reach no host from the shell, and run the simulator only through `sh app/Checks/build.sh ...`. So for a builder, a tool must be a command line run as a word of the picture run or the checks, installed beforehand by Chen. A skill's text can still be read by a builder if it is copied into the repository as a file

## Three trials to make first

### Trial 1: an accessibility audit of every screen, by Apple's own test (builder, about 2 hours)

- [ ] A brief: one UI test that launches the app once per screen with the picture run's own variables (`GOFRADO_SCREEN`, the fixtures), waits for the ready file's state, and calls `XCUIApplication.performAccessibilityAudit(for:_:)`. It records each issue instead of failing at the first
- [ ] Run as a word of the checks (`sh app/Checks/build.sh ...`), since `xcodebuild test` and the simulator do not run inside the sandbox
- [ ] Out: a table, screen by type of issue (contrast, clipped text, Dynamic Type, hit region, element description, traits), for ten screens to start
- [ ] **It worked if:** it runs with nobody asked; it gives a table for the ten screens; and it settles the lead's open question whether the small orange text has enough contrast (the lead wrote "I have not measured it")
- Not verified: whether the app's project already has a UI test target. If it has none, the brief adds one

### Trial 2: the word list as a check (builder or lead, about 1 hour)

- [ ] A script in `Checks/` that reads every string a person can see (as `strings.json` was made) and a word list file (`rules/words.md` or similar: the term to use, the terms not to use), and prints each use of a term not to use, by file and line
- [ ] Plain Python with nothing to install. Vale (below) does the same with a YAML rule, but would need installing and reads comments, not Swift string literals, so it would need the strings exported first
- [ ] **It worked if:** it reproduces the lead's counts (photograph 128, picture 53, photo 32; "the Mac" 48; saved 17) within a few; it runs inside the sandbox in under a few seconds; and a builder can run it before handing in a piece

### Trial 3: Xcode 27.2's agent goes wide on one screen (Chen, MacBook, 1 to 2 hours, after a small piece)

- [ ] First a small piece for a builder: a `#Preview` for the model screen (the lead's question 1), fed by the picture run's fixtures so it shows made-up data that looks lived in. Built and checked on the Studio as usual
- [ ] Then Chen, in Xcode 27.2, follows Apple's own method from WWDC26 session 227: ask for several divergent versions, each with its own named preview; list the features he likes; ask for hybrids; repeat. Sample data in its own file
- [ ] Keep the conversation and the preview side by side by a split editor: Apple's engineer says this is "the best way to approximate the experience" for now (forum thread below)
- [ ] **It worked if:** within an hour at least three versions are worth a picture; Chen can point at one and say why; and the lead can turn it into a brief that a builder builds properly against the rules. If the versions all look alike or ignore the Duo's side bars, that is a finding too

## Corrections to the lead's first table

| The lead wrote | What I read today |
|---|---|
| Xcode's own agent with previews: the agent writes versions, each with a preview | **Right**, from session 227 itself. Two additions: the session names no agent or model; and in session 259 Apple says previews "can be rendered incrementally to visually verify results", so the agent can look at its own preview. A third party's list of Xcode 27.2's MCP tools has `RenderPreview` and `DeviceInteraction...` tools. **But Gofrado has no previews**, so this needs a small piece first. And users complain that in Xcode 27 the agent's conversation and the canvas compete for the editor (forum thread, June to September 2026) |
| Mock-ups made in this chat (Claude's design pages) | Still possible, and there is now a product made for it: **Claude Design** (Anthropic Labs, 17 April 2026, research preview, on Pro, Max, Team and Enterprise). It takes text, pictures and a codebase, builds a design system from the code, and hands a bundle to Claude Code. Since June it shares one usage pool with Claude Code and chat, and Claude Code has `/design-sync` and `/design` (The New Stack's report; not on Anthropic's page I read). Its output is web pages, not SwiftUI. Nothing I read mentions iOS or native apps |
| Figma with its MCP server; Figma lists support for Xcode 27 and Claude Code | **Right**, with limits the table did not give: in Xcode only the remote server works and only in Xcode 27; on the free Starter plan, or a View or Collab seat, the MCP server allows **up to 6 tool calls a month**; real use needs a Dev or Full seat on a paid plan. Professional is $12 a month per editor billed yearly, $15 monthly (figma.com/pricing, read today). Apple's iOS 27 UI kit for Figma exists, but **there is no iPhone Duo template for Figma**: only a bezel picture for marketing |
| snapview: a preview to a picture from the command line | **Right**: it renders `#Preview` blocks to PNG, made for AI assistants, MIT. Its own page lists limits that matter here: it needs a test target; **navigation titles do not render**; `@Previewable` is not supported; UIKit views wrapped in SwiftUI render blank (the camera). And it needs previews, which Gofrado lacks |
| Driving the simulator: MobileBuildMCP, sim-use, Apple's UI tests | **Right.** MobileBuildMCP is XcodeBuildMCP renamed in version 2.7.1 (Sentry's changelog); 2.7.0 added Xcode 27 Device Hub simulators; 2.6.0 added `wait_for_ui`, `batch`, `drag` and a screen hash. sim-use is LY Corporation's, Apache 2.0, a fork of AXe, a command line with no MCP |
| Mobbin, which is paid | **Partly.** Mobbin has a free plan, but without search, flows or MCP. Pro is $10 a month billed yearly ($120) or $15 a month billed quarterly; there is no monthly billing (mobbin.com/pricing, prices dated 11 September 2026). Its MCP is for Pro and above, so usable by Chen or the lead, never a builder |

## The tools, by the job they do

Columns: **What** it does; **With an LLM** how people use it; **Cost** as read today; **Needs**; **Fit** for this workshop and who; **Sure** how sure I am and what I read.

### 1. Designing in code with live previews

| Tool | What | With an LLM | Cost | Needs | Fit | Sure |
|---|---|---|---|---|---|---|
| **Xcode 27.2's agent with previews** | Agent conversations inside Xcode that write SwiftUI and render previews | Apple's session 227: "Go wide, remix, repeat"; tuning panels for animation; the thinking stays with you, not the tool | Included in Xcode; the model's use is the agent's own account | A Mac with Xcode 27, a signed-in agent, `#Preview` blocks | **Chen** on the MacBook, for exploring a screen. Not a builder: it is an app, not a command | High: sessions 227 and 259 read today |
| **Xcode's MCP bridge** (`xcrun mcpbridge`) | Gives an outside agent Xcode's tools (build, tests, previews, device input) | `claude mcp add --transport stdio xcode -- xcrun mcpbridge` (Apple's page) | Free | Xcode open with the project; MCP | **Lead or Chen only.** MCP is refused to builders, and Xcode must be open | High for the setup (Apple's page); tool names from a third party's list (Axiom) |

### 2. Mock-ups from words or a picture

| Tool | What | With an LLM | Cost | Needs | Fit | Sure |
|---|---|---|---|---|---|---|
| **Claude in the chat** (drawn pages, and reading pictures) | Draws screens from a description; reads a picture of a screen | Already how the lead works with the contact sheets | Within Chen's plan | Nothing | **Lead**, now | High |
| **Claude Design** | Prototypes from text, pictures, a codebase; comments on elements; handoff to Claude Code | MacStories (April 2026): commenting on an element was "the standout feature"; Claude Code cannot send changes back; tokens ran out early | Pro, Max, Team, Enterprise; shares the usage pool since June | A claude.ai account, the web app | **Chen or the lead**, for one screen at a time. Output is web, so it is a picture to react to, not code to keep | Medium: Anthropic's page read; the June changes from The New Stack only |
| **Google Stitch** | AI "software design canvas" from prompts; a DESIGN.md file for design rules; an MCP server and SDK | Exports to Google's own developer tools | Not stated on the page I read | A Google account | Leave alone (below) | Low: Google's blog of 18 March 2026 only; nothing on iOS or SwiftUI there |

### 3. A design file into code and back

| Tool | What | With an LLM | Cost | Needs | Fit | Sure |
|---|---|---|---|---|---|---|
| **Figma MCP server** | Reads frames, variables and screenshots from Figma; writes frames back to the canvas (beta) | `get_design_context`, `get_variable_defs`, `get_screenshot`; a SwiftUI skill for Xcode | Starter: 6 tool calls a month. Professional $12 a month per editor yearly | Figma account and paid seat; Xcode 27; remote server | **Not now.** No designer, no Figma habit, no Duo template | High: Figma's help page and guide read today |
| **Apple Design Resources** | iOS and iPadOS 27 UI kits for Figma and Sketch; app icon templates; SF fonts; an iPhone Duo bezel | Reference, not an agent tool | Free downloads | A Figma or Sketch account to open the kits | Chen, only if Figma is ever taken up | High: Apple's page read today |

### 4. Looking at screens automatically

The workshop already compares two picture runs pixel by pixel (B-68, B-80), and the lead reads contact sheets. These would add pictures of single views, faster than a whole run.

| Tool | What | With an LLM | Cost | Needs | Fit | Sure |
|---|---|---|---|---|---|---|
| **swift-snapshot-testing** (Point-Free) | Tests that record a view's picture and fail when it changes; failures as Xcode attachments | The agent runs the tests and reads the diff picture | Free, MIT | A test target; the same simulator for record and compare | **Builder**, through `xcodebuild test` as a word of the checks. Overlaps B-68 for whole screens; adds single views and sizes (text sizes, size classes) | High: README and releases read; 1.19.7 of 21 October (year not shown; 1.19.6 fixed a crash on macOS 27) |
| **SnapshotPreviews** (now under Sentry) | Turns every preview into a snapshot with no test code; PNGs to a folder; an accessibility overlay; runs Xcode's audits on every preview | As above | Free, MIT; uploading to Sentry is the paid part | Previews; a test target | **Builder**, once previews exist | Medium: repository read; no release date shown |
| **Prefire** | Generates snapshot tests and a gallery from previews | As above | License not shown on the page I read | Previews; swift-snapshot-testing | Second choice to SnapshotPreviews | Medium |
| **snapview** | Renders previews to PNG with a gallery, for AI assistants | The agent renders, looks, edits, renders again | Free, MIT | macOS 14, Xcode 15, a test target, previews | **Builder**, as a word of the picture run, after previews exist. Navigation titles do not render | Medium: repository read; no date or stars shown |

### 5. Driving the simulator

| Tool | What | With an LLM | Cost | Needs | Fit | Sure |
|---|---|---|---|---|---|---|
| **MobileBuildMCP** (Sentry; was XcodeBuildMCP) | Build, run, read the screen as a tree, wait, tap, type, pictures; as CLI or MCP | dev.to write-up (2026): the agent tapped through a feature and judged each screen; tapping by label was fragile, so use accessibility identifiers | Free, MIT | macOS 14.5, Xcode 16 or later; installed by Chen | **Builder**, CLI only, as P-05 is probing now | High: README and changelog read |
| **sim-use** (LY Corporation) | Observe, act, verify: a compact screen outline with `@N` names, taps by name, pictures, video | `sim-use ui`, `sim-use tap @9`, `sim-use ui` again | Free, Apache 2.0 | Homebrew install; a daemon per device | **Builder**, CLI. Only if P-05 shows a gap MobileBuildMCP cannot fill | Medium: README read |
| **Apple's UI tests** (XCUITest) | Apple's own way to launch, tap and check | The same write-up: XCUITest for fast regression, the agent's driving for exploring | Free | A UI test target | **Builder**: the base for trial 1 | High |
| **Device Hub** (Xcode 27) | Simulators and devices in one window; contrast, text size and dark appearance to try; iPhone Duo poses | For Chen by hand | Free | Xcode 27 | **Chen**, to try poses | High: session 258 and the HIG page |

### 6. Accessibility checked automatically

| Tool | What | Cost | Needs | Fit | Sure |
|---|---|---|---|---|---|
| **`performAccessibilityAudit` in UI tests** | Audits the current screen as Accessibility Inspector does: element description, hit region, contrast, element detection, clipped text, traits, Dynamic Type. A UI test fails on any issue unless filtered | Free | A UI test target | **Builder**, trial 1 | High: Apple's page read today. Apple says passing it "doesn't guarantee a fully accessible app" |
| **Accessibility Inspector** | The same audits by hand, with fix suggestions and an HTML report | Free | Xcode | Chen | High |
| **SnapshotPreviews' `AccessibilityPreviewTest`** | Xcode's audits run on every preview | Free | Previews | Builder, later | Medium |
| **AccessibilitySnapshot** (Cash App) | Pictures with each element's VoiceOver text drawn on | Free | A snapshot library | (not verified today) | Low |

### 7. Colours, type and spacing as one set of tokens

| Tool | What | Fit | Sure |
|---|---|---|---|
| **A Swift file of named values plus the asset catalogue's colours** | No tool: one place in the code, which is the lead's step 4 | **Builder.** Enough for one person and one platform family | High (it is plain Swift) |
| **Style Dictionary** | Tokens defined once, exported to many platforms; Node; Apache 2.0 | Leave alone: made for teams with many platforms. Its README shows iOS output only in Objective-C | Medium: README of 5.5.0 read |
| **The W3C design tokens format** | A stable format since 28 October 2025 | Only matters if tokens ever travel to Figma | Low: from the W3C page's title in a search, not read |
| **Figma variables** (`get_variable_defs`) | Tokens read from Figma | Only with Figma | High |

### 8. Apple's guidelines and documentation made readable to an agent

| Tool | What | Fit | Sure |
|---|---|---|---|
| **Apple's own pages as Markdown** | Add `.md` to a developer.apple.com page and Apple serves clean Markdown, with a change log. I fetched the HIG's iPhone Duo page and an Xcode article this way today | **Builder**, if Chen allows a fetch of `developer.apple.com` as he did for Anki's manual; lead now | High: tried today |
| **sosumi.ai** (NSHipster) | Unofficial: Apple docs, HIG and WWDC transcripts as Markdown; MCP, CLI and a skill; MIT | Lead or Chen. Not needed by a builder if Apple's own `.md` is allowed | High: README read |
| **Xcode's `DocumentationSearch`** | Xcode 27.2's own documentation search for its agent (absent in 27.2 beta 2) | Chen's Xcode agent | Medium: third party's list |
| **SwiftUI Pro** (Paul Hudson) and **SwiftUI Expert** (Antoine van der Lee) | Agent skills on modern SwiftUI, HIG, accessibility; both MIT | Skills are refused to builders; the text could be read as a file in the repository, keeping the MIT notice. Van der Lee (14 September 2026): agents "aren't always able to find skills" | High: README and article read |

### 9. Libraries of real apps' screens

| Tool | What | Cost | Fit | Sure |
|---|---|---|---|---|
| **Mobbin** | Real screens and flows by pattern; MCP for search | Free (no search); Pro $10 a month yearly | Chen or the lead | High: pricing and MCP pages read |
| **Apple Design Award winners** | Apple's own picks | Free | Chen, on his phone | (not verified today) |
| **Refero, Page Flows, others** | Similar libraries | (not verified today) | | |

### 10. Symbols and icons

| Tool | What | Fit | Sure |
|---|---|---|---|
| **SF Symbols** | Over 7,000 symbols, nine weights; Draw On and Draw Off; animations; macOS Sonoma or later. Apple's design guide calls it SF Symbols 8; its download is named `SF-Symbols-27.dmg` | Chen browses; builders write the names. Answers the HIG's advice to prefer symbols over words in bars | High: Apple's pages read |
| **Icon Composer** | Layered Liquid Glass app icons; macOS Sequoia or later | Chen, before a public release | High |

### 11. Motion

| Tool | What | Fit | Sure |
|---|---|---|---|
| **SwiftUI's own animation plus a tuning panel** | Session 227's third part: animations split into named phases, tuned live | Chen with Xcode's agent | High |
| **SF Symbols effects** | Bounce, Wiggle, Breathe, Draw | Builder | High |
| **Rive** | Animation editor with free MIT runtimes; Free plan exports carry a Rive splash; Cadet $9 a seat a month | Leave alone for now | High: pricing page read |
| **Lottie** | (not verified today) | | |

### 12. Wording checked by rule

| Tool | What | Fit | Sure |
|---|---|---|---|
| **A script against the word list** | Trial 2 | Builder and lead | High (plain code) |
| **Vale** | Offline prose linter, MIT; rules as YAML in the repository, such as a rule to use one word instead of another | Later, if the word list grows; needs installing by Chen | High: vale.sh read |
| **Xcode's string catalogue tools** | Xcode 27's agent can gather every string into a String Catalog | Chen's Xcode agent; would also give one list of every text | Medium: session 258 |
| **Apple's session "Craft clear names for features and labels in your app"** (WWDC26, 290) | Apple's guidance on naming | Lead, for the word list | Title read on Apple's design guide; the session page could not be fetched (not verified today) |

## What people say works and what does not (2026)

- [ ] **Apple's prototyper, WWDC26 session 227.** Be specific about features and mood; ask for many divergent versions, each a named preview; list favourites and ask for hybrids; fill the prototype with plausible data and edge cases (empty, very long); tune animation by a panel. Agents are collaborators, not designers, and the final say is yours
- [ ] **Apple's Xcode team, session 259.** The agent renders previews to check its own work; accessibility run as a separate conversation, asking for VoiceOver labels and accessibility identifiers on every interactive element, then checked with VoiceOver
- [ ] **Users of Xcode 27, Apple's forum (June to September 2026).** The agent's conversation and the canvas are hard to see together; Apple's answer is a split editor for now; some went back to Xcode 26's layout
- [ ] **An iOS developer with Claude Code and XcodeBuildMCP (dev.to, 2026).** Build, test, launch, screenshot, tap through the feature, then the phone. Works; tapping by label is fragile, so design accessibility identifiers with the screen; XCUITest for known paths, the agent for new ones. One app, one feature
- [ ] **Antoine van der Lee (14 September 2026).** A SwiftUI skill is best used to review views; agents do not always find skills; it does not replace judgement
- [ ] **John Voorhees, MacStories (April 2026), on Claude Design.** Fast first prototypes; commenting on elements is the best part; no way back from Claude Code to Design, so screenshots go back by hand; tokens run out early. He built web apps, not native
- **Not found:** a write-up of 2026 by a working designer on native iOS design with an LLM that I could read whole. Two Medium pieces on Claude Design and iOS turned up in search but are for members only

## What to leave alone, and why

- [ ] **Figma, for now.** A second place to keep in step, a paid seat for useful MCP use, Xcode 27 and the remote server only, and no iPhone Duo template. Ask again only if a designer joins
- [ ] **Web-first generators** (Stitch, and Claude Design as a source of code). They make web pages; Gofrado is SwiftUI with the Duo's side bars, which none of them mentions. Use Claude Design, if at all, for pictures to react to
- [ ] **Token pipelines** (Style Dictionary, DTCG files). Made for many platforms and many people. A Swift file does the job
- [ ] **Any MCP-only tool for a builder** (Xcode's bridge, Mobbin's MCP, Figma's MCP, sosumi's MCP). Refused by the settings, and Xcode's bridge needs Xcode open besides
- [ ] **Rive and Lottie.** Gofrado's motion is small; SwiftUI and SF Symbols cover it
- [ ] **A second simulator driver** before P-05 reports. Two tools for one job doubles what can break
- [ ] **Icons or logos made by an AI image tool.** Whether such a picture can be a mark of the app is a question for a lawyer, not for me

## Questions for Chen

1. **Which trial first?** (This is the home of that question: question 5 of [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]] points here. Trial 1 can now be built: P-10 showed that Apple's UI tests run on the Studio.) My suggestion: trial 2 (the word list) and trial 1 (the audit) as two small pieces in the next run, since they need nothing from you; trial 3 on an evening of yours, after its preview piece.

   Your answer: As suggested. *(Copied here by the lead from your answer to question 5 of [[Gofrado - the interface a first review and a way of working 28 November 2026|Gofrado: the interface, a first review and a way of working (28 November 2026)]], given by 02:10 on 29 November.)*

   **Lead's reply, 29 November, 02:13:** So: the word list as a check (W-01) and the accessibility audit (U-01) go to the workshop tonight; Xcode's agent is yours on an evening, once the model screens have previews (U-02); the mock-ups here are mine.

2. **May a builder add `#Preview` blocks, fed by the picture run's fixtures?** They are needed by Xcode's agent and by every preview tool. My suggestion: yes, starting with the model screen only, kept to debug builds as the fixtures are.

   Your answer:

   **The lead, 29 November, 02:13:** Not answered by you in so many words. I take your choice of Xcode's agent to cover it for the two model screens only, since the agent starts from previews: piece U-02, debug builds only, the project file not touched. Write "no" above and I take the piece out of the queue.

3. **May sessions fetch `developer.apple.com`, as they may Anki's manual?** Apple serves its pages as Markdown, so a builder could read the guideline it is building against. My suggestion: yes, that one host, for fetches by an agent only.

   Your answer:

4. **Claude Design: try it once?** My suggestion: only if trial 3's versions disappoint, and then for one screen, as pictures to react to; it draws on the same usage pool as the workshop.

   Your answer:

5. **Mobbin Pro at $10 a month (billed yearly)?** My suggestion: not yet. First look at how three good reading apps on your own phone do the same job as the model screen; buy a quarter ($45) only if that is not enough.

   Your answer:

6. **Install sim-use next to MobileBuildMCP?** (Settled on 28 November: no. You chose Apple's own UI tests at 17:59, and P-10 showed that they work.) My suggestion: no, wait for P-05's report.

   Your answer:

## What I could not verify

- Whether the app's project has a test target or a UI test target (the source copy has no project file I looked for, and no test code)
- Claude Design's handling of iOS layouts, and its `/design-sync` and `/design` commands (from The New Stack only)
- Apple's session 290 page; Lottie; AccessibilitySnapshot; Refero; Page Flows; the Apple Design Award list
- The year of swift-snapshot-testing 1.19.7 (shown as 21 October); snapview's date and use by others
- Xcode 27.2's MCP tool names come from a third party's list, not from Apple

## Sources (all read 28 November 2026 unless marked)

- Apple, WWDC26 227, "Create UI prototypes using agents in Xcode": https://developer.apple.com/videos/play/wwdc2026/227/
- Apple, WWDC26 259, "Xcode, agents, and you": https://developer.apple.com/videos/play/wwdc2026/259/
- Apple, WWDC26 258, "What's new in Xcode 27": https://developer.apple.com/videos/play/wwdc2026/258/
- Apple, What's new in Xcode (WWDC26 guide): https://developer.apple.com/wwdc26/guides/xcode/
- Apple, What's new in Design (WWDC26 guide): https://developer.apple.com/wwdc26/guides/design/
- Apple, Giving external agents access to Xcode: https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode.md
- Apple, Performing accessibility audits for your app: https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app.md
- Apple, HIG, Designing for iPhone Duo, as Markdown: https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo.md
- Apple, Design Resources: https://developer.apple.com/design/resources/
- Apple, SF Symbols: https://developer.apple.com/sf-symbols
- Apple Developer Forums, "Xcode 27 Easier Previewing while using coding agent": https://developer.apple.com/forums/thread/835111
- Axiom, Xcode MCP tool reference (third party): https://charleswiltgen.github.io/Axiom/reference/xcode-mcp-ref
- Figma, MCP server in Xcode: https://help.figma.com/hc/en-us/articles/41061095668759
- Figma, MCP server guide: https://github.com/figma/mcp-server-guide
- Figma, pricing: https://www.figma.com/pricing/
- Anthropic, Introducing Claude Design: https://www.anthropic.com/news/claude-design-anthropic-labs
- The New Stack, Claude Design overhaul (June 2026): https://thenewstack.io/anthropic-claude-design-overhaul/
- MacStories, Hands-on with Claude Design (April 2026): https://www.macstories.net/stories/hands-on-with-anthropic-labs-claude-design-preview/
- Google, Stitch (18 March 2026): https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-ai-ui-design/
- snapview: https://github.com/Abdo-codes/SnapView
- MobileBuildMCP README: https://raw.githubusercontent.com/getsentry/MobileBuildMCP/main/README.md
- MobileBuildMCP changelog: https://raw.githubusercontent.com/getsentry/MobileBuildMCP/main/CHANGELOG.md
- sim-use: https://raw.githubusercontent.com/lycorp-jp/sim-use/main/README.md
- swift-snapshot-testing: https://cdn.jsdelivr.net/gh/pointfreeco/swift-snapshot-testing@main/README.md and https://www.github.com/pointfreeco/swift-snapshot-testing/releases
- SnapshotPreviews: https://www.github.com/EmergeTools/SnapshotPreviews-iOS
- Prefire: https://github.com/BarredEwe/Prefire/blob/2.5.0
- sosumi.ai: https://cdn.jsdelivr.net/gh/nshipster/sosumi.ai@main/README.md
- SwiftUI Pro skill: https://cdn.jsdelivr.net/gh/twostraws/swiftui-agent-skill@main/README.md
- Antoine van der Lee, SwiftUI agent skill (14 September 2026): https://www.avanderlee.com/ai-development/swiftui-agent-skill-build-better-views-with-ai/
- dev.to, "I gave Claude Code a simulator": https://dev.to/shimo4228/i-gave-claude-code-a-simulator-and-it-started-tapping-and-taking-screenshots-on-its-own-57bj
- Mobbin, pricing (prices dated 11 September 2026): https://mobbin.com/pricing.md
- Mobbin, MCP: https://mobbin.com/mcp.md
- Style Dictionary 5.5.0 README: https://unpkg.com/style-dictionary@5.5.0/README.md
- W3C, design tokens format 2025.10 (search result only, not read): https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/
- Vale: https://vale.sh/
- Rive, pricing: https://rive.app/pricing