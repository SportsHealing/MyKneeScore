# Wording changes needed for Google sign-in

**Status:** proposal, 31 December 2026. Drafted by an AI agent. Not checked by a solicitor.
**For:** Amirah, the company's solicitor and Dr Gupte.

Sign-in is optional. Someone who does not sign in is treated exactly as now.
Someone who signs in can save results to a spreadsheet in their own Google Drive.
We never receive them. But several promises on the live pages would stop being true,
so **do not make sign-in live until this wording is approved.**

After approval: edit `privacy-policy.md` and `terms-of-service.md`, raise the version
numbers, then run `python3 tools/legal/build.py`.

## Privacy policy

| Clause | Now | Proposed |
|---|---|---|
| Short version | "Your answers stay on your device." | "Your answers stay on your device unless you choose to sign in with Google and save them to your own Google Drive." |
| Short version | "You do not need an account." | "You do not need an account. Signing in with Google is optional." |
| Short version | "One other company helps show you our pages." | Add: "Google also receives your IP address when you open the home page or My area, because those pages load Google's sign-in script, even if you do not sign in." |
| 2.2 | "We have no user accounts and no database of visitors." | "We have no database of visitors. Sign-in is run by Google. We do not keep a list of who signs in." |
| 3.1 | Answers "are gone when you close or reload the page" | Add: "unless you sign in and save them (see the new clause)." |
| 5, 6 | Cover GitHub and email only | Add Google's sign-in script: the lawful basis, and that Google LLC may handle the IP address in the US. |
| 7.2 | "We do not save anything on your device. We do not read anything saved on your device." | See "What is saved in the browser" below. |
| 11.2 | Tests on other websites | Add: "Google sign-in is turned off there." |
| 12.2, 12.4 | We do not collect information from anyone, including children | Decide whether under 18s may use sign-in. See the questions below. |
| 16, 17 | Nothing held | Add: saved results stay in the person's own Google Drive until they delete them. |

### New clause: If you sign in with Google

- Signing in is optional. Google asks you to agree first.
- Google tells the page, in your browser, your name, email address and profile picture. We use them only to show who is signed in. They are not sent to us.
- Your results are saved to a spreadsheet in your own Google Drive called "My Knee Score results". Your answers are encrypted (scrambled so other people cannot read them) before they are saved.
- If you add them, your profile (which knee, year of birth, sex and a note) and scores from paper tests are saved in two more spreadsheets in your Drive.
- The key that unscrambles them is kept in a hidden part of your Google Drive that belongs to this site. Google can read it. This site can read it only in your browser, while you are signed in.
- The site can see only the files it makes in your Drive. It cannot see your other files.
- Google handles your Drive under its own privacy policy.
- To delete your results: delete them in My area, or delete the spreadsheets in Google Drive and empty the bin. To remove the key: Google Drive, Settings, Manage apps, Delete hidden app data. To end the site's access: your Google Account, Security, third-party connections.

### What is saved in the browser (replaces 7.2)

- If you do not sign in, we do not save anything on your device.
- If you sign in, the site keeps your sign-in in this browser for up to one hour, so you do not have to sign in again on each page. Anyone using the same browser in that hour is signed in as you. On a shared device, sign out when you finish.
- It also keeps a note of when that sign-in ends, and how long requests to Google took (up to 400 entries, for seven days). These hold no name, email, answer or score. Signing out removes all three.

## Terms of service

| Clause | Proposed |
|---|---|
| Short version, and 14.1 "Your answers and your score stay on your device" | Add: "unless you choose to save them to your own Google Drive." |
| 3.2 "You do not need an account" | Add: "Signing in with Google is optional." |
| 9.1 "We own, or have permission to use, everything on the site" | Add: "Some software is used under open licences. Credits: licences/NOTICE.txt." |
| New | "You are responsible for your own Google account." |

## Disclaimer before every test (`assets/disclaimer.js`)

"Your answers and your score stay on your device." Add: "unless you choose to save them to your own Google Drive." Then raise its version.

## Questions for the solicitor

1. May under 18s sign in and save? The site is offered from age 11. The simplest safe choice may be adults only.
2. Is Sports Healing Ltd a controller for data that passes through its page to the person's own Drive but never reaches it?
3. Saving the sign-in in the browser: is it "strictly necessary" for a service the person asked for, so that no consent banner is needed? Do the request timings meet that test, or should they be removed?
4. Is a data protection impact assessment needed, given health information and children?
5. Google's sign-in script loads with the home page. Should it load only after someone taps sign in?
