# MyKneeScore: site status (master)

Last updated: 2026-12-31

This is the first file to read in any chat about mykneescore.com.
Update it at the end of every piece of work.

## URGENT: Amirah to review the legal pages as soon as possible
**https://mykneescore.com/terms.html and https://mykneescore.com/privacy.html went live on 30 December 2026 at the owner's request, BEFORE any solicitor or Amirah had checked them.** They were drafted by an AI legal review agent. The disclaimer before every test (version 1.1) went live with them.

Amirah, please check and tick off each point:
- [ ] Read both pages in full. Arrange a check by the company's solicitor, with the disclaimer (`assets/disclaimer.js`).
- [ ] You are the named contact at `amirah@mykneescore.com` (owner confirmed on 30 Dec that it works). Confirm you can reply within 10 working days (Terms 18.2). Privacy complaints must be acknowledged within 30 days.
- [ ] VAT: owner chose to leave this out for now (30 Dec). To be reviewed: is Sports Healing Ltd VAT registered? If so, add the number to Terms 1.2.
- [ ] ICO registration ZA005873 (copied from the sportshealing.com policy): confirm it is current and covers this site.
- [ ] Emails are kept for 3 years, then deleted (copied from the sportshealing.com policy). Confirm this will happen.
- [ ] Terms 11.2: confirm Dr Gupte is the founder of MyKneeScan Ltd. (Owner confirmed on 30 Dec that Sports Healing Ltd runs kneelens.com.)
- [ ] Terms 11.3: the owner chose to leave out any line about payment (30 Dec). To be reviewed: does Sports Healing Ltd, or anyone connected to it, receive money when a visitor books a scan through the mykneescan.com link? If so, the Terms should say so.
- [ ] Dr Gupte to sign off Terms clauses 4 and 6 and the same-day warning signs in the disclaimer. GMC number shown: 4342319.

To change the wording: edit `tools/legal/*.md`, then run `python3 tools/legal/build.py`. Delete this section when every box is ticked.

## Who can see this file
- **Website visitors: no.** `_config.yml` leaves `tools/` out of the live site.
- **GitHub: yes.** The `SportsHealing/MyKneeScore` repo is public. Anyone who opens the repo on GitHub can read this file.
- So never write keys, passwords, patient data or private business figures here.
- If the team wants it fully private, move it to a private repo (see Open questions).

## Related status docs
| File | Covers |
|---|---|
| `tools/STATUS.md` (this file) | The whole site: goals, open work, decisions, ideas |
| `tools/short-knee-score/STATUS.md` | Home page Short Knee Score in detail |
| `tools/advanced/STATUS.md` | Advanced scores section in detail |
| `tools/EMBED.md` | Every test's share link and iFrame embed link |

## How to continue in a new chat
1. Run `git status && git branch -a && git log --oneline -5`.
2. Read this file, then the two detailed status docs.
3. Branch from `main` as `claude/<name>`. Never edit `main` directly.
4. Run the checks before pushing:
   - `python3 tools/checks/house-style.py`
   - `node tools/short-knee-score/verify-scoring.js`
   - `python3 -m http.server 8765` then `node tools/advanced/e2e.cjs`
   - `node --test tools/signin/tests/*.test.mjs` (Google sign-in, against a pretend Google)
5. Show the owner a preview. Merge only after approval.
6. Add a line to the Progress log below.

## Goals (set by the owner, 2026-10-15)
| Measure | Target per month |
|---|---|
| Visits to mykneescore.com | 10,000 |
| Completion rate | 98% of visitors complete the test and get a result or PDF |
| MyKneeScan bookings from this site | 50 |

- None of these can be measured yet. There is no analytics on either site.
- MyKneeScan has no CRM. Patients and bookings live in Semble. Payments in Square.

## Working rules
- Owner and approver for site changes: the requester in chat (sportshealing).
- Clinical wording and scoring: Dr Gupte signs off.
- New scripts, architecture, analytics: Dinis signs off.
- MyKneeScan code: Jose.
- No em dashes. UK spelling. Short sentences.
- Static site. Nothing about patients is stored or sent.

## In progress
| Item | State | Owner |
|---|---|---|
| Audit quick wins (footer links, SEO files, icons, share image, tap targets) | Live since 15 Oct (PR #10) | Done |
| Analytics brief (Plausible, no cookies), plus mailing list as a later decision | Owner forwarding PDF to Dinis | Dinis |
| MyKneeScan referral tracking brief | Owner forwarding PDF to Jose | Jose |
| Copy and wording review | Owner forwarding PDF to Dr Gupte | Dr Gupte |
| Move status docs to a private repo | Owner will create the repo in due course | Owner, then Claude |
| Score dial redesign and anatomy footer link colour | Live since 17 Oct (PR #11) | Done |
| Own link and iFrame embed for every test (`tools/EMBED.md`) | Live since 19 Oct (PR #12) | Done |
| Female Knee Score: FK43 replaced by the 21 question FK21, old link forwards | Live 20 Oct. Owner approved; owner confirmed Dr Gupte signed off | Done |
| Remove "Email me a copy"; compact the Short Knee Score breakdown | Live since 21 Oct (PR #15) | Done |
| Eyebrow label font: owner to choose Jost, Marcellus or Cormorant SC (previews sent 26 Oct). To do. | Paused 31 Oct at owner's request | Owner, then Claude |
| Test copy of Dinis's version at test.mykneescore.com (repo `SportsHealing/Site__Health__MyKneeScore`, a fork) | Published 22 Dec. Waiting for Google sign-in setup, a saved results test, Dr Gupte's review and owner approval before any switch | Owner, Dinis, Dr Gupte |
| Knee scan note: even border on both sides (screen and PDF, home and Advanced) | Live since 31 Oct (PR #18) | Done |
| Disclaimer gate before every test, recorded in the PDF (`assets/disclaimer.js`) | Live 30 Dec (version 1.1). Solicitor and Dr Gupte review still needed, see URGENT above | Amirah |

## Decisions log
- 2026-11-10: Text width rule (owner): running text and bullet lists stay at a readable width (about 46em, roughly 85 characters a line); boxes, figures and one or two line notes (e.g. source lines) use the full content width.
- 2026-10-15: Use kneelens.com in the footer "Our sites" row in place of omkneehealth.com, for now.
- 2026-10-15: Analytics to be cookie free (Plausible proposed). No cookie banner.
- 2026-10-15: `tools/` hidden from the live site.

## Audit backlog (from 2026-10-14 audit)
| # | Item | Needs |
|---|---|---|
| 1 | MyKneeScan next step on results under 60: live 23 Oct with the owner's wording; Dr Gupte signed off | Done |
| 2 | Fix copy left over from v1 (sleep, night pain, "by category") | Dr Gupte |
| 3 | Align Good band advice between bands section and result | Dr Gupte |
| 4 | One time frame: "past four weeks" vs "today" in Q10 | Dr Gupte |
| 5 | Track progress tip should point to the PDF and email link | Owner approval of copy |
| 6 | Cookie free analytics on both sites | Dinis, Jose |
| 7 | Shared design token file | Dinis |
| 8 | "1 questions" grammar on the SANE page (generator copy) | Small fix |
| 9 | Phone menu: menu button with every page, live 7 Nov | Done |
| 10 | Update any FK43 iFrame embeds or links on sister sites to the FK21 links in `tools/EMBED.md` (old links forward, so nothing is broken) | Dinis, Jose |

## Future ideas
- Rebuild "Email me a copy" in a better form (removed 21 Oct as clunky). Rebuilt 7 Nov as a compact "Keep your results" panel; live.
- Create mailing list to email users about new features.
  - Note: the site stores nothing today. A mailing list needs a sign up form and a mailing service. That is a server and data decision for Dinis, with UK GDPR consent wording.
  - 2026-10-15: added to Dinis's brief as a decision for later.

## Open questions
Questions waiting on the owner. Resume any of these when the owner asks. Remove a line once it is answered.
- To do (29 Dec): Dr Gupte to do a fuller review of the new version (test.mykneescore.com), including the WOMET, BPII and ACL-RSI citations. Owner to be reminded 30 Dec.
- To do (asked 23 Dec): review the contact details in the Google Cloud project `MyKneeScore` and change the email. Check both the user support email (users see it) and the developer contact email. Do this before the sign-in app is published.
- Design review (29 Dec): owner wants no signs of AI generation. Three home page directions are on a Claude design canvas (https://claude.ai/artifact/R93bZR1gdKN2pYvyH7KHvf, private to the owner). Waiting for the owner to pick a direction (labels, body font, steps without cards, highlights without side tabs, shorter copy). Nothing on the site has changed.
- Audit findings to act on once a direction is chosen (29 Dec): 117 capitalised "eyebrow" labels across 31 pages; coloured edge on cards (3px top on home steps and Advanced hub, 3px left on anatomy, track progress, female and paediatrics cards); 21 card boxes on the home page; home copy still mentions sleep, night pain and "by category". Security: no secrets, no trackers, no storage, tools/ and CLAUDE.md hidden from the site; GitHub Pages sends no security headers, so add a Content-Security-Policy meta tag; the public repo itself shows Claude in 267 commit messages, branch names, CLAUDE.md and the status docs, so a private repo is the only full fix.
- Disclaimer (17 Nov): MHRA rules on medical device software depend on what the site claims the scores are for, not on a disclaimer. Ask the lawyer or Dinis to confirm the scores stay general information under the UK Medical Devices Regulations 2002.
- Owner chose (15 Oct) to move this file to a private repo. Waiting for the repo to be created.
- Phone test (asked 21 Oct): someone to try "Download PDF report" on an iPhone with a test inside a sister site's iFrame. Browsers can limit printing inside frames. Claude cannot test a real phone.
- First sister site (asked 21 Oct): which site embeds a test first? Attach its repo to the chat and Claude can add the iFrame (links in `tools/EMBED.md`).
- Eyebrow label font (asked 26 Oct): owner trying designs. Three options proposed: Jost, Marcellus, Cormorant SC. Waiting for a choice before any change.

## Progress log
- 2026-10-14: Audit delivered in chat.
- 2026-10-15: Quick wins built on `claude/peaceful-babbage-ccebiu`. All checks pass (house style 9/9, scoring, browser 97/97). Owner approved going live. Three briefs produced as PDFs. This master status doc created.
- 2026-10-15: PR #10 merged and live. Checked: robots.txt, sitemap.xml, favicon and share image load; tools/ and CLAUDE.md return 404 on the live site, as intended.
- 2026-10-15: Owner decisions: status doc to go private; mailing list added to Dinis's list; owner forwards the three PDFs.
- 2026-10-15: Score dial (home hero, home result, every Advanced dial) redrawn as an SVG arc: even thickness, rounded ends, solid gold, smooth fill unless reduced motion is set. Old ring was an ellipse, so it was thicker at the top. Unused `--mask-opaque` token removed from both `:root` blocks. Anatomy footer links were dark green on dark green.
- 2026-10-17: Owner approved the dial and chose pale gold for the anatomy footer links, matching every other page. Going live.
- 2026-10-17: PR #11 merged and live.
- 2026-10-19: Every test now has its own link. `#quiz` opens the questionnaire and shows in the address bar while it is open. `?embed=1` shows only the test, for iFrames on sister sites. List of all 23 links in `tools/EMBED.md`. Awaiting approval.
- 2026-10-19: PR #12 merged and live. Checked the live home page, KOOS page and app.js carry the new code.
- 2026-10-20: FK43 replaced by FK21 from the owner's new Word document. `fk43.html` forwards to `fk21.html`. Sitemap, EMBED.md and llms.txt updated. Awaiting approval.
- 2026-10-20: Owner approved FK21 and the name, and confirmed Dr Gupte signed off. Asked for sister-site embeds to be updated (backlog item 10). Going live.
- 2026-10-20: LK32 and FK21 answers now shown worst (0) to best (4), as in the owner's updated documents. Scores unchanged. Owner approved going live and chose to keep LK32 Q6 as "1 day a week".
- 2026-10-21: Owner asked to remove "Email me a copy" from every result (to be rebuilt better later) and to compact the Short Knee Score breakdown for iFrames. Breakdown now two columns with thin bars. Result on a phone 1647px to 1172px tall. "Return to the site" hidden in embed mode. e2e mail check replaced by a check that the email box stays gone. Awaiting approval.
- 2026-10-21: Owner approved going live, including removal on the Advanced scores.
- 2026-10-21: PR #15 merged and live. Checked the live home page and app.js: no email box, new two column breakdown.
- 2026-10-23: Scores under 60 now show "Consider a clinical review that may result in a knee scan." with a mykneescan.com link (utm_campaign=result), on screen and in the PDF. Home Short Knee Score and every Advanced score out of 100 where higher is better. Not Norwich, Tegner or Marx. Awaiting approval and Dr Gupte sign-off.
- 2026-10-23: Owner approved the prompt and confirmed Dr Gupte signed off. Norwich (lower is better) now shows it over 40. Tegner and Marx stay without it. Going live.
- 2026-10-23: "Pay attention" (0 to 59) advice changed to the owner's wording on the result screen, PDF and band guide. Owner approved, including the band guide card, and confirmed Dr Gupte signed off. Going live.
- 2026-10-26: Owner asked for open questions to live in this file so they can be resumed later. Added to Open questions. Three eyebrow label fonts proposed with previews; nothing changed on the site.
- 2026-10-31: Owner paused the font choice (now a to do in In progress). Knee scan note had a 4px gold left edge and a 1px right edge. Now 1px gold all round, on screen and in the PDF, home and Advanced. No other result box had a one sided border. Awaiting approval.
- 2026-10-31: Owner approved the even scan note border going live.
- 2026-10-31: PR #18 merged and live. Checked the live home page and Advanced stylesheet: no one sided border left.
- 2026-11-07: Owner asked for email and PDF on every score. Rebuilt as one compact "Keep your results" panel on every result: name, Download PDF, then email and Send on one line, one short note. Email still opens the patient's own email app (owner's Option A; nothing stored or sent to us). e2e now checks every score offers both (179/179). Awaiting approval.
- 2026-11-07: Owner approved the panel going live and is happy for email to keep opening the patient's own email app (no sending service).
- 2026-11-07: Owner asked for age and sex questions at the end of all six of our own scores (home Short Knee Score, SK11, PK7, KS5, LK32, FK21, FK21 included). "What is your age?" (typed, optional, 1 to 120) and "Are you male or female?" (Male, Female, Prefer not to say). Not scored or numbered; shown on the result, PDF and email. Home: a separate About you step after Q10, so the 10 scored slides and scoring check are unchanged. KS5 gets them via build.mjs. e2e 188/188. Awaiting approval.
- 2026-11-07: Owner made the sex question skippable too (both About you questions now optional, with "Optional. You can skip this question."), confirmed Dr Gupte signed off, and approved going live.
- 2026-11-07: Owner asked for "Your score" and "Track progress" to become separate pages, with "Female Knee Score" in the menu. New self-contained pages `track-progress.html` (four steps of the personal link, reading the trend, the score bands) and `female-knee-score.html` (why it matters, what FK21 asks, who should complete it). Menu on every page now: How it works, Female Knee Score, Track progress, Knee anatomy, Advanced, Start the test. "How it works" hidden at 920px and below so the menu fits; checked 300 to 1400px. Home page sections unchanged. House style checks now cover the two new pages; sitemap and llms.txt updated. e2e 188/188. Female page has clinical claims: awaiting approval and Dr Gupte sign-off.
- 2026-11-07: Owner confirmed Dr Gupte signed off the Female Knee Score page. Added a research section from the owner's systematic review "Sex disparities in return to sport after ACL reconstruction" (25 studies, 7,183 athletes; about 28% lower odds of return to sport within two years; six factors: anatomy, movement control, confidence, hormones, pitches and boots, surgery choices). Phone menu button with every page on all pages. Home "What the number means" and "Track progress" sections removed (owner); they live on track-progress.html. Footer "Score guide" links now point there. Width check 300 to 1400px: no wraps or sideways scroll. e2e 188/188. Owner approved going live.
- 2026-11-08: Female Knee Score page source line now cites the published paper: Elliott DA, Gill SS, Gupte CM, American Journal of Sports Medicine, 2026, doi:10.1177/03635465261448489 (PubMed 42252835). Volume and pages not yet known.
- 2026-11-08: Owner gave the volume and pages; citation now reads 2026;54(12):3070-3080.
- 2026-11-08: Owner reported the top menu wrapping onto two lines on wide screens. Cause: since "Female Knee Score" was added (PR #21), the six links no longer fitted above 1100px and each link wrapped; the earlier width check only tested that links sat in one row. Fix: menu links never wrap; above 1100px link text 16px and gaps 1.4rem. Checked every width 320 to 1920px on six page types: no link wraps. e2e now checks the menu at 1000, 1280, 1440 and 1920px (196/196). Going live.
- 2026-11-09: Owner design changes: home green hero fills the first screen (How it works below the fold; header height measured by script); header spans the full screen on every page (logo and Start the test in the corners); home hero content spans the same edges; logo 1.55rem on every page (anatomy and the two new pages were 1.35rem); Female Knee Score headline without the italic accent; anatomy: clicking the diagram or key only scrolls (no highlight box, no focus box), and the section cards have no hover or highlight effect. Menu checked 320 to 1920px, e2e 196/196. Awaiting approval.
- 2026-11-09: Owner approved going live, chose to keep the diagram hover shading, and asked for the home and Track progress headlines in one font (no italic accent) too.
- 2026-11-09: Anatomy and Advanced hub headlines also in one font (owner). Advanced score page titles keep the italic acronym, e.g. "(KOOS-JR)" (owner).
- 2026-11-10: Owner saw a thin white line under the green home hero. Cause: the header is 70.69px but offsetHeight rounded it to 71, so the hero stopped 0.31px short. Now the exact height is rounded down and re-measured when the header resizes (fonts loading). Checked 9 screen sizes x 4 display scalings: no gap.
- 2026-11-10: Female Knee Score page: the source line and "How FK21 helps" now span the full content width, like the boxes above them (owner).
- 2026-11-13: Owner asked for a Paediatrics tab. New page paediatrics.html (how young knees differ, draft for Dr Gupte; the scores; tracking). Pedi-IKDC moved off the Advanced hub to this page; its address stays advanced/pedi-ikdc.html and now points back to Paediatrics. New Pedi-SKV score (one 0 to 100 question, new percent answer type) built but NOT live: exact question wording from Marot et al. 2021 not yet confirmed (the article sites are blocked from this session). Placeholder text guarded by a new house style check (no TO_CONFIRM on served files), so CI fails until the wording is in. KOOS-Child: coming soon, once licensed (owner); owner sent photos of part of the English form (LK2.1), kept for later. HSS Pedi-FABS: coming soon, once permission is in place. Menu now 7 items; hidden at narrower widths to fit: How it works at 1180px and below, Track progress at 960px, Knee anatomy at 780px; all in the phone menu. Awaiting Pedi-SKV wording, Dr Gupte sign-off and approval.
- 2026-11-13: Owner sent the Pedi-SKV wording from the paper ("How would you rate your knee today as a percentage of normal (0% to 100% scale with 100% being normal)?"), confirmed Dr Gupte signed off the Paediatrics page, agreed the Pedi-SKV licence label "Free", and approved going live.
- 2026-11-13: Paediatrics live (PR #30). Owner asked for a more realistic anatomy diagram, like the ACL knee passport drawings. Redrawn by hand in SVG: femoral condyles and notch, tibial plateau and spines, fibular head behind the tibia, wedge menisci, crossing cruciate bands with fibres, flat MCL and cord-like LCL, soft bone shading and sketch lines. Same eight clickable parts, labels, hover shading and links to each section. Awaiting approval.
- 2026-11-13: Owner asked for the patella over the cruciates, see-through. Clickable patella drawn under the ligaments, a see-through copy on top (clicks pass through), both highlight on hover. Owner approved going live.
- 2026-11-14: Owner wants the Pedi-IKDC and Pedi-SKV to match the originals exactly. Owner sent the Pedi-IKDC paper's online appendices (Kocher et al. 2011, Appendix 1 = the form, Appendix 2 = the 18 scored items). Pedi-IKDC rebuilt word for word from Appendix 1 (13 numbered questions, 11a to 11i, plus who completed it; study-only fields left out). Scored as Appendix 2: 18 items, total out of 88, shown 0 to 100. Questions 4 (moving or bending), 12 (before the injury) and 14 are recorded, not scored. Pedi-SKV: question text already matched the paper; our extra slider labels trimmed to 0% and 100%. Anatomy diagram redesign drafts shown; owner kept the live diagram. NOT live: awaiting Dr Gupte sign-off and owner approval.
- 2026-11-14: Owner asked if question 4 is scored. Owner sent the full Kocher et al. 2011 paper. Its Methods name the 18 domains (activity with pain, pain in the past 4 weeks, severity of pain, swelling, activity with swelling, catching, activity with giving way, highest activity, upstairs, downstairs, kneeling, squatting, sitting, rising, running, jumping, stopping, overall knee function). Stiffness (question 4) is not one, so it stays unscored. The paper gives no separate formula; total = sum / maximum x 100, as in the adult IKDC. Citation updated to the paper's exact title and authors.
- 2026-11-14: Dr Gupte signed off the new Pedi-IKDC and the Pedi-SKV change (owner). Owner approved going live.
- 2026-11-14 to 2026-12-04: Anatomy diagram redrawn in the ACL knee passport style, on the work branch only. Owner decided to keep the old diagram. Not live.
- 2026-12-04: Owner asked to remove PK7 now and reword KS5. PK7 taken off the Advanced hub, sitemap and embed list. Its old page now forwards to the Advanced hub (`REMOVED` in `tools/advanced/build.mjs`). KS5 questions 1, 3, 4 and 5 reworded by the owner, signed off by Dr Gupte (owner). Question 2 kept. Same 5 answers and 0 to 4 scoring. Q4's last two answers now say "pain or stiffness". KS5 now set in `tools/advanced/local-scores.mjs`. House style 10/10, scoring pass, browser test 198 checks, 0 fails (PK7 checks gone).
- 2026-12-04: PK7 removed and KS5 reworded, live in PR #33. Draft anatomy diagram kept in the branch history, not live.
- 2026-12-04: Owner asked to replace SK11 with SK15: SK11 questions 1 to 10 word for word, then all 5 KS5 questions. SK11's own sleep question removed. Owner: every question scores the same. Built as a standard score in `tools/advanced/local-scores.mjs` (`replaces: "sk11"`). The 0 to 10 questions show as one row of buttons (new `scale` question type in `app.js`). KS5 answers count 0, 2.5, 5, 7.5 and 10, so each question is out of 10. `engine.js` not changed. Old SK11 links forward to SK15. KS5 kept on its own. Hand check: all 8s and all "Some days" gives 78. House style 10/10, scoring pass, browser test 199 checks, 0 fails. Dr Gupte signed off the questions and equal scoring (owner). Owner approved going live.
- 2026-12-22: Hosting. mykneescore.com was already served from this repo by GitHub Pages; that has not changed. DNS is in AWS Route 53. `www` record changed from `iycgupte-lab.github.io` to `sportshealing.github.io`. Owner verified mykneescore.com in the SportsHealing organisation: keep the `_github-pages-challenge-sportshealing` TXT record. Dinis's version forked into `SportsHealing/Site__Health__MyKneeScore` and published at test.mykneescore.com (new `test` CNAME, HTTPS enforced, search engines asked not to index it). Merge there with Squash and merge, or its signature check refuses the change. Before going live: Google sign-in for the new address, check saved results still appear, replace page text naming the old address, restore `robots.txt`, Dr Gupte sign-off.
- 2026-12-23: Owner created a Google Cloud project `MyKneeScore` for SportsHealing's own Google sign-in, turned on the Drive and Sheets APIs and reported the sign-in client created. Client ID not yet added to the test site. Owner asked for a note to review the contact email (see Open questions).
- 2026-12-23: test.mykneescore.com now uses SportsHealing's own Google client (fork PR 2, v0.1.1). Owner tested sign-in, saving a result and My area: all work. To do later, suggestions only so far: (1) loading text under the status line changes several times a second and pushes content around; on the home page it is dark text on dark green; the result list number sits outside the edge. (2) Replace My area's loading card with a smooth timeline.
- 2026-12-23: Switch preparation in the fork (PR 3, not merged): restored fk43, pk7 and sk11 forwards and og-image.png; privacy page no longer claims visit counting. Scoring files and home page weights match this site. Domain NOT switched; it waits for owner approval. Open before the switch: Dr Gupte review, privacy contact and sponsor line, three missing paper links (WOMET, BPII, ACL-RSI), publish the Google sign-in app, decide on the fork's admin and agent pages and its reliance on SovereignWebsite signing keys, then the address change itself.
- 2026-12-23: PR 3 merged in the fork. Owner: contact is the team Gmail for now (change later); no saved results of importance on the old address. Contact change pushed to the fork branch, not merged. CHECK with Dr Gupte: a review (web search snippets only, not verified against doi.org or PubMed) suggests the WOMET DOI is wrong (suggested 10.1097/JSM.0b013e31814c3e15) and the BPII and ACL-RSI citations may name the wrong papers. These citations are on the live site too. Also confirm permission to reproduce the scores marked Free.
- 2026-12-23: Fork PR 4 merged and published on test.mykneescore.com: team contact email, one credit line on Terms. Domain not switched.
- 2026-12-29: Owner reports Dr Gupte says the test site is OK after a quick review, with a more thorough review to follow soon. Domain not switched. Owner asked about adding the Google sign-in features to mykneescan.com.
- 2026-12-29: Owner reports Dr Gupte says the new version is OK after a quick review, with a more thorough review to follow soon. Domain not switched; owner approval for the switch not yet given.
- 2026-12-29: Owner chose this repo, not the fork, as the long-term home. Google sign-in added on branch `claude/serene-gauss-3lbmrs`, not merged. Home page gets the sign-in card, save box, test Options and account button. New pages: `my-scores.html`, `privacy.html`, `terms.html`. Quiz script moved to `js/home-quiz.js` unchanged; scoring and question wording unchanged. Advanced and article pages unchanged. Third-party code and licences: `licences/NOTICE.txt`. Sign-in is off inside iFrame embeds.
- 2026-12-29: Before merging: add `https://mykneescore.com` as an authorised JavaScript origin in the Google client; publish the Google app; legal wording to be approved; IP agreement and data protection check advised first.
- 2026-11-17: Lawyer asked (via owner) for a full disclaimer before any test. Built `assets/disclaimer.js`: one shared copy used by the home page and every Advanced and Paediatrics score. Bullet points, legal terms with plain meanings in brackets, a large tick box, and a Start button that refuses until the box is ticked. Nothing stored: acceptance lasts until the page is reloaded. Every PDF report now ends with "Disclaimer accepted", the date and time it was ticked, the version and the full text. e2e ticks the box and checks the gate on a quick score, SK11, the home page and the PDF. Research basis: Consumer Rights Act 2015 s62, s65, s68, s69; Unfair Contract Terms Act 1977 s2; negligent misstatement and assumption of responsibility (Hedley Byrne; Patchett v SPATA [2009] EWCA Civ 717); MHRA stand-alone software guidance; CAP Code rule 12.2. Awaiting lawyer and Dr Gupte review.
- 2026-12-29: Owner asked for a review against signs of AI generation and for security. Researched the common tells, audited live main, and put three design directions on a Claude design canvas for the owner to review. No site change.
- 2026-12-29: Owner asked for Terms of service and a Privacy policy. A legal review agent drafted both from the owner's lawyer prompt and reviewed its own drafts. Pages built, linked from every footer and the sitemap. Merged main (PK7 removed, SK15 replaces SK11) and added the disclaimer to SK15. Awaiting owner, solicitor and Dr Gupte.
- 2026-12-30: Owner named Sports Healing Ltd (05540087) as the company and amirah@mykneescore.com as the contact, asked for every placeholder to be filled, and approved merging because the pages are needed urgently. Filled from Companies House, the company's own published policies and the domain's mail records. Fixes: fonts now served from `assets/fonts/` (no visitor detail goes to Google); a line beside the under 60 scan link says it is a paid service run by a connected company; every mykneescan.com and kneelens.com link carries the same tag (`utm_campaign=site`), so the tag no longer hints at a low score, but clicks from results can no longer be told apart from footer clicks; the disclaimer links the Terms and Privacy policy. Company details added to every footer. New house check 11 stops Google Fonts or an unfilled placeholder coming back.
- 2026-12-31: Sign-in branch brought up to date with live (Terms, Privacy, disclaimer, own fonts). Live legal pages kept exactly as they are; the branch no longer has its own. Order in the test: sign-in card, then disclaimer, then questions. **Do not merge sign-in yet:** the live Privacy, Terms and disclaimer say answers stay on the device and nothing is saved there. Proposed wording and questions for Amirah and the solicitor: `tools/legal/signin-changes.md`.
