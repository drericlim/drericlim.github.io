# drericlim.com: guide for the practice team

*A living guide. It grows as the new website is built, and will be presented to the practice managers when the site is complete. Last updated 23 December 2026.*

---

## 1. The new website at a glance

- The new website went live at **https://www.drericlim.com/** on 24 December 2026, replacing the Squarespace site.
- **Every change now appears to the public within a few minutes.** There is no separate test copy, so check wording with Professor Lim before making a change.
- Old links and bookmarks still work: addresses from the Squarespace site that have changed lead to the matching new page by themselves.
- **Do not cancel Squarespace before 24 March 2027**, and do not disconnect drericlim.com from it. It is the way back if something goes wrong.
- The drericlim.com address and its email are managed at IONOS. Please do not change anything there: IONOS may show a red "SSL certificate" warning, which can be ignored because GitHub supplies the site's security certificate.

### The main pages

| Page | Address | What it is for |
|---|---|---|
| Home | `/` | First impression for patients, referrers and clinicians |
| For patients | `/for-patients` | Guides, articles and videos about conditions, operations and recovery |
| For professionals | `/for-professionals` | The clinical trials he has led, publications, statistics teaching and the Thoracic Reflections articles |
| Statistics introductions | `/recording-data` and five others | Six short free introductions to statistics, reached from section 04 of For professionals; each one points readers to statisticscourse.com |
| virtual Grand Rounds | `/virtual-grand-rounds` | The teaching programme, upcoming talks and archive |
| virtual Grand Rounds archive | `/grand-rounds-archive` | Every past lecture since 2021, to watch or listen to |
| About | `/about` | Professor Lim's story, career, where he practises and the team |
| In the press | `/in-the-press` | News coverage and interviews, grouped by topic, with links to the original articles |
| Contact | `/contact-us` | The enquiry form, phone number and directions |
| Privacy notice | `/privacy` | What happens to the details people send through the form |

---

## 2. Where everything is kept

| What | Where | Who uses it |
|---|---|---|
| **The website itself** | GitHub: **github.com/drericlim/drericlim.github.io** (the website's *repository*: one online folder holding every page, photo and text file of the site) | This is the master copy. Every change is made here and appears on the site within a few minutes. |
| **Reference copies of approved pages** | Google Drive, "Personal website" folder | A copy of each approved page, named with its date and version (e.g. `20261220-homepage-v1.28.html`; copies from before 20 Dec 2026 have the date only). Older copies are marked "-superseded". They are saved **automatically every night** by a small script in Professor Lim's Google account, so nobody needs to do this by hand. Professor Lim gets an email when pages are saved or if anything goes wrong. |
| **Testimonials** | GitHub: `_data/testimonials.yml` | Every patient testimonial on the site, newest first |
| **All photos and logos** | GitHub: `assets/`, one folder per kind (see section 6, and the full list in Appendix A) | Every picture on the website |
| **Version record** | GitHub: `README.md`, "Version register" | Which version of each page is current |

GitHub keeps every earlier version of every file, so nothing is ever lost. Any change can be seen or undone from a file's **History**.

---

## 3. What each team member needs

1. **A GitHub account**, added to the **drericlim** organisation on GitHub. Professor Lim (or whoever manages the organisation) sends the invitation.
2. **A Claude account**, with GitHub connected so Claude can save changes to the website.

Once both are set up, most updates can be made simply by asking Claude in plain English.

---

## 4. Making changes to the website

**The easy way: ask Claude.** In a Claude session with access to the website, describe the change, for example: "On the About page, change Michael's description to …". Claude makes the change, checks it, and saves it. It follows the house rules and design kept in the website's notes file (`CLAUDE.md`).

**House style.** Claude already knows these, but they are useful for the team too:

- Professor Lim practises only at the **Royal Brompton Hospital**, Sydney Street, London SW3 6NP. The telephone number is **+44 (0) 207 352 8121**. There is no fax.
- Private patients are **self-funding**; the practice does not work with insurers.
- NHS patients are referred through their own hospital's **multidisciplinary team**.
- Team members do not give out their own phone numbers. Professor Lim prefers patients to get in touch through the **message form** on the Contact page, so the office telephone number is shown on the Contact page only; every other page links to the form.
- Always write **"virtual Grand Rounds"** with a small v.
- Describe results plainly, without boasting: for example, "Many patients now go home on the day of their operation."
- Photos have rounded corners. The design has no sticky menus and no pill-shaped buttons.

### Patient guides (added 15 November 2026)

The patient information pages (Single keyhole surgery, Personalised care, Your consultation, Your operation, Your recovery, and the others as they are built) all share one design, so they look and work the same way. Each has:

- a round graphic at the top, different for every page and all in one paper-cut style, so visitors recognise each page, with any lungs taken from the logo (ask Claude to draw one for a new page);
- an **In brief** box with the main points;
- an **On this page** list, made automatically from the headings;
- the text, with numbered steps on Your consultation, Your operation and Your recovery;
- related guides and the "Request a consultation" button at the end.

**To change the wording**, ask Claude, naming the page: "On Your operation, change the fasting advice to …". Professor Lim reviews these pages one at a time.

**By hand:** each guide is one small file, for example `your-operation/index.html`. The lines at the top, between the two `---` lines, hold the title, the short description and the "In brief" points. The text of the page is below them. Change only the words, leave the punctuation of those top lines as it is, and click **Commit changes**. If the page does not update within a few minutes, tell Professor Lim or ask Claude to check: a slip in the top lines can stop the site updating.

**To change a guide's picture**, upload a square picture (at least 800 by 800, with the subject in the middle) to `assets/articles/` with exactly the same name as the one it replaces.

All the patient guides are now approved (Personalised care on 15 November 2026, the others by 23 December 2026). From 23 December 2026 every approved page, guides included, is copied to Google Drive each night, once Professor Lim has pasted the updated script into his Apps Script project. Two parts of Your recovery ("Driving, flying and returning to work" and "When to call us") are marked "To be written".

---

## 5. Adding a patient testimonial

**Where testimonials appear (15 November 2026).** Every testimonial is kept in one file, `_data/testimonials.yml`. From there it appears by itself in two places: the rotating quotes on the homepage (the short extract), and the **Testimonials page**, which shows the three most recent messages in full and lists every other patient by name; choosing a name opens their message. Nobody edits the Testimonials page itself: add the testimonial to the file, as described below, and within a few minutes the newest message moves to the top and the oldest of the three joins the list.

All testimonials live in one file, **`_data/testimonials.yml`**. The Testimonials page and the rotating quotes on the homepage are both built from it, so a testimonial only ever needs adding once. Each testimonial has the patient's full words, plus a short extract of a sentence or two for the homepage. The homepage shows these one at a time, in a different random order on every visit, changing every seven seconds.

**Before you start:** make sure the patient has agreed **in writing** to their words being published with their name, and to their photo too if they sent one. The simplest record is the patient's reply to our standard request email (below): keep that thread on file.

### Asking a patient for a testimonial

When a patient thanks the practice, or asks how they can help, Maria sends the request below. It tells the patient everything they need to know, so their reply is their consent and no separate consent step is needed. Everything in square brackets is filled in.

```
Subject: Would you be happy to share your experience?

Dear [Mr Smith],

Thank you for your kind words about your care with Professor Lim and the team.
They mean a great deal to all of us.

Other patients often tell us that reading about someone else's experience helped
them when they were anxious before their own treatment. If you would be happy to,
we would be very grateful if you could send us a few words that we could share on
Professor Lim's website, drericlim.com. A sentence or two is plenty, or as much as
you would like to write. We publish testimonials exactly as written, in the
patient's own words.

So that you know what to expect:

- Your words would appear on the website with your name. We would show your full
  name unless you tell us you would prefer your first name only, or your initials.
- A short extract may also appear among the patient quotes on the homepage.
- If you would like to include a photograph of yourself, you are welcome to, but
  there is no need.
- You can ask us to change or remove it at any time, by emailing or calling the
  office.

Simply reply to this email with what you would like to say. If you would rather
not, please don't give it another thought; we are glad to have been able to help.

With warm wishes,

Maria Leung
Practice Manager, Professor Eric Lim
Royal Brompton Hospital
+44 (0) 207 352 8121
```

If the patient has already sent their testimonial without being asked, use the same email with the second paragraph replaced by: "Would you be happy for us to share the words you sent on [date] on Professor Lim's website, drericlim.com? We would publish them exactly as you wrote them." Their "yes" completes the record.

### Live from 15 November 2026: forward the email, then tell Claude

Professor Lim switched this on on 15 November 2026 and chose: **publish first, then confirm; he is only asked when there is a question.**

- **Who can use it:** emails forwarded from Professor Lim's own Gmail address or from Maria's NHS address to his testimonials address (his Gmail address with `+testimonials` before the @). This is a safeguard, so that nobody outside the practice can put words on the website. Emails from any other address are not published; he is told about them. To add another team member, ask Claude to add their address to the scheduled task.
- **Consent.** The forward is published only if the email thread shows the patient agreeing, or the forwarder types `Consent: yes` as the first line. Otherwise nothing is published and a question is sent back.
- **Optional first lines** the forwarder can type: `Name: ...` (how the name should appear) and `Photo: yes` (an attached photo may be used).
- **When.** There is no daily run (Professor Lim's decision, 15 November 2026: testimonials do not come in often). After forwarding, tell Claude in the "Personal website" project: "I have forwarded a testimonial, please update." Claude then publishes it within a few minutes.
- **What comes back.** Claude tells you in the conversation exactly what went on the site, or what is needed. In Gmail the forward is filed under the label "Website testimonials/Published" or "Website testimonials/Query".
- **Cards and letters** are never published straight away: the typed-up words come back to be checked against the card first.
- The patient's operation is never shown beside their name.

The fuller plan below (agreed 1 November) describes how it will work for Maria.

### Planned: forward the email, and the rest happens by itself (agreed 1 November 2026, being introduced in stages)

This will become the normal way to add a testimonial. Until it is built and tested, use "The easy way: ask Claude" below.

1. When the patient's reply arrives, open it and click **Forward**.
2. Type two lines at the very top of the message:
   `Name: John Smith` (the name exactly as it should appear on the website)
   `Treatment: Day case lobectomy` (optional, a few words)
3. Send it to **ekslim+testimonials@gmail.com**. If the patient sent a photo, keep it attached.

That is all. Every day at 5pm, Claude reads anything sent to that address and, for each new email:

- keeps the patient's words **in full and exactly as written**, leaving out greetings, sign-offs, contact details and any private clinical detail;
- chooses the short extract for the homepage, **copied word for word** from the quote (never rewritten);
- resizes and files any photo;
- publishes the testimonial, and emails Maria a confirmation showing exactly what is now on the site, with a link. Reply to that email with any correction, or "please remove", and it is done the next day.

Nothing is published if anything is unclear. Instead Maria gets a one-line email asking, for example, how the name should appear. In particular:

- **Name:** the `Name:` line always wins. Without it, Claude uses the name the patient signed off with, then the sender's name on the email. If the email came from a relative or a shared address and the name is still unclear, Claude asks rather than guesses.
- **Consent:** the forwarded thread should contain our request email and the patient's reply. If it doesn't (for example an unprompted thank-you), Claude asks Maria to confirm consent before publishing.
- **Year:** taken from the date the patient wrote; nothing to add.

An example of what Maria sends:

```
To:      ekslim+testimonials@gmail.com
Subject: Fwd: Would you be happy to share your experience?

Name: John Smith
Treatment: Day case lobectomy

---------- Forwarded message ----------
From: John Smith <john.smith@example.com>
Date: Tue, 4 Nov 2026 at 09:12
Subject: Re: Would you be happy to share your experience?

Dear Maria,

Of course, I'd be delighted. Please use my full name.

From the first appointment Professor Lim explained everything clearly and never
once made me feel rushed. I went home the same day as my operation, which I would
not have believed possible, and Michael and Sarah checked on me by phone the
following morning. I cannot thank the whole team enough.

Best wishes,
John

> On 3 Nov 2026, Maria Leung wrote:
> Dear Mr Smith, ...
```

Anyone on the team can use the address, not only Maria. The address is an alias of Professor Lim's own email, filed automatically into a folder, so the confirmation emails come from his address.

**Testimonials sent as a card or letter.** Photograph or scan it (both sides of a card, if written on both) and email the pictures to the same address with a `Name:` line. Because a card is usually unprompted, add how the patient agreed: either forward their email saying yes along with the pictures, or add a line such as `Consent: by telephone, 5 November 2026, full name`. Claude types out the handwriting exactly as written and emails the typed version to Maria **the same evening to check against the card**; reply "yes" (or with corrections) and it is published the following evening. One email per patient, even when photographing several cards at once, so each email is a complete record for that person. The card itself is not shown on the website, only the words.

```
To:      ekslim+testimonials@gmail.com
Subject: Testimonial card from Margaret Jones

Name: Margaret Jones
Consent: by telephone, 5 November 2026. Happy for full name to be used.

[card-front.jpg, card-inside.jpg attached]
```

Still to decide before this goes live: whether email testimonials are published first and checked afterwards (as described above), or checked by Maria first like cards; and whether Professor Lim is copied on every confirmation or only on questions.

### The easy way: ask Claude

1. Open Claude with access to the website.
2. Paste the patient's email (or forward or attach it) and write: **"Please add this testimonial to drericlim.com."** Attach their photo too, if they sent one.
3. Claude asks you to confirm the patient has agreed to publication. It then shows you exactly how the testimonial will read. It uses the patient's own words, unedited, and leaves out greetings, signatures, contact details and private clinical details. It also picks a short extract (a sentence or two, still in the patient's own words) for the rotating quotes on the homepage.
4. Reply **"yes"**. Claude saves it, and the website updates within a few minutes.

Claude also has a saved skill called **add-drericlim-testimonial** for this. Ask Professor Lim to share it with your Claude account.

### By hand, if you prefer (about 5 minutes, in your web browser)

1. Go to **github.com/drericlim/drericlim.github.io** and sign in.
2. Open the folder **`_data`**, then the file **`testimonials.yml`**, and click the **pencil icon** (Edit this file).
3. Find the line `# ---------- NEWEST FIRST ----------` and paste a new entry directly under it:

```yaml
- name: "Jane Smith"
  year: 2026
  treatment: ""
  photo: ""
  homepage: yes
  short: "I was home the same day and back walking the dog within a week."
  quote: |
    I was home the same day and back walking the dog within a week.

    Thank you to Professor Lim, Maria and the whole team.

```

4. Click **Commit changes…**, write a short note such as "Add testimonial from Jane Smith", and click **Commit changes** again. The site updates within a couple of minutes.

| Line | What to put | Required? |
|---|---|---|
| `name` | The patient's name as they want it shown, in quotation marks | Yes |
| `year` | The year they sent it, e.g. `2026` | Yes |
| `treatment` | Leave as `""`. The site no longer shows a patient's operation beside their name, for privacy (15 November 2026) | No |
| `photo` | The photo's file name, e.g. `"jane-smith.jpg"`, or `""` | No |
| `homepage` | `yes` to include the patient in the homepage's rotating quotes (the more patients the better), otherwise `no` | Yes |
| `short` | For the homepage: one or two sentences copied exactly from the quote, in quotation marks. Use … where words are left out | When `homepage` is `yes` |
| `quote` | The patient's own words, on the lines below `quote: \|` | Yes |

Rules that keep the file working:

- Every line of an entry starts with two spaces, and every line of the quote with **four** spaces. Copying the example keeps this right.
- Leave a blank line between paragraphs, and one blank line after each entry.
- Use the patient's words exactly; don't correct their grammar or spelling unless they ask.

If a mistake breaks the file, the website simply keeps showing the last good version until it is fixed.

### Adding a photo by hand

1. Rename the photo with the patient's name in lower case and hyphens, e.g. `jane-smith.jpg`. It should be at least 800 pixels wide and under 500 KB.
2. On GitHub, open **`assets/testimonials`**, click **Add file → Upload files**, drag the photo in, and click **Commit changes**.
3. In `testimonials.yml`, set `photo: "jane-smith.jpg"` on that patient's entry.

### Editing or removing a testimonial

Ask Claude, or open `testimonials.yml` with the pencil icon, find the patient's name (Ctrl+F or Cmd+F), change or delete their whole entry, and commit.

### Feedback on the virtual Grand Rounds

The virtual Grand Rounds page has its own "In their own words" section, with comments from attendees and speakers. They are kept in `_data/vgr-feedback.yml`, one entry each: the quote word for word, the person's name, whether they were an attendee or a speaker, and the year. To add one, ask Claude ("Please add this vGR feedback to drericlim.com") or copy an existing entry, change it, and commit. Newest go at the top; the page shuffles them on each visit.

---

### The virtual Grand Rounds programme (built 7 December 2026)

The programme on the virtual Grand Rounds page comes from Professor Lim's [vGR programme sheet](https://docs.google.com/spreadsheets/d/1E8TL6qWcpl7RqUT46GPLmxMvM08R-h863AVdJJajmJM). The website updates itself from it **every day at 5pm UK time**, so there is nothing to send or tell anyone.

- **The year tab (for example "2027")** is the working list; for a new year, add a tab named after it (such as "2028") with the same column names; it can be started at any time, and the website switches to it on 1 January (the year on the virtual Grand Rounds and For professionals pages changes with it). The tab holds: date, title, first speaker, the speaker's institution and country (for example "McGill University, Canada"), and private details such as email addresses. Only the first speaker is shown on the website. Weeks with a title but no speaker (a conference, Good Friday) are left off the website. The **Status** column decides whether a speaker is named: only when it starts with "Confirmed" are the speaker's name, institution and photo shown. For any other status, such as "Invited", the talk is listed with its title and "Speaker to be confirmed", so change it to "Confirmed" when the speaker accepts. Keep the column heading "Status". Write "TBC" when the speaker is not yet known: the website shows "Speaker to be confirmed". Anything in brackets after a name, such as "(500)", is never shown. Talks are always at 8am UK time, so only the date is needed.
- **Photos** is the list of speakers with a link to each one's photo. The best link is to the headshot the speaker sent, saved in the shared Google Drive folder "vGR speaker photos" (shared so that anyone with the link can view): the website downloads it, crops it square and shows it in a circle. A link to the speaker's page on their hospital or university website also works, but the website cannot fetch those by itself: ask Claude ("please get the vGR speaker photos") and it will save them. Until a photo arrives, the speaker shows a drawn placeholder. Speakers' names must be spelled the same on both tabs.
- **How it reaches the website:** a small script in Professor Lim's Google account copies the date, title, first speaker, institution and photo link (never the email addresses or any other column) to the website every day between 5pm and 6pm UK time. The sheet itself is not published or shared. Keep the column names **Date**, **Topic**, **Speaker 1** and **Institution 1** as they are; other columns can be added or moved freely.
- **To update straight away** rather than waiting for 5pm, ask Claude to update the vGR page, or open the script (script.google.com, "drericlim.com vGR programme sync"), choose **syncVgrProgramme** and press **Run**.
- If something looks wrong on the website after 5pm, check the sheet first. The Actions tab shows each day's run; a red cross means it failed, and Claude can look at why.

### The virtual Grand Rounds archive (built 7 December 2026)

The archive page (`/grand-rounds-archive`) lists every past lecture, one year at a time. Everything on it comes from one file, `_data/vgr-archive.yml`, which the team can edit in GitHub (or ask Claude: "please add this talk to the vGR archive").

- Each year starts with `- year: 2027` and lists its talks in date order. The newest year goes at the top of the file.
- Each talk has: `date` (written 2027-01-22), `title`, `speaker` (no Dr or Professor), `institution` ("Institution, Country", as it was at the time of the talk), `vimeo` (the number at the end of the Vimeo address), `spotify` (the code at the end of an open.spotify.com/episode/ address) and, for the talks the audience rated highest, `star: true`. Leave out `vimeo` or `spotify` if there is none yet; a talk with no Vimeo number shows "Recording to follow".
- Copy an existing talk, keep the spaces at the start of each line exactly as they are, and put words in "double quotes".
- At the end of each year, Claude can move the year's programme across from the programme sheet in one go.

## 6. Photos and logos

Every picture on the website is kept in GitHub, in the **`assets`** folder, with one folder for each kind of picture:

| Folder | What goes in it | Example file name |
|---|---|---|
| `assets/images/` | Photos of Professor Lim and the hospital, used across the site | `eric-lim-portrait.jpg` |
| `assets/team/` | Team photos for the About page (shown in a circle) | `sarah-booth.jpg` |
| `assets/awards/` | Award pictures for the About page | `laingbuisson-innovation-in-care-2025.jpg` |
| `assets/books/` | Book covers for the About page | `integrated-textbook-of-medicine-and-surgery.jpg` |
| `assets/partners/` | Partner and sponsor logos for the virtual Grand Rounds page | `medtronic.svg` |
| `assets/speakers/` | virtual Grand Rounds speaker headshots | `jane-smith.jpg` |
| `assets/testimonials/` | Photos patients sent with their testimonials | `jane-smith.jpg` |
| `assets/articles/` | Patient pages (the round graphic at the top of each page), articles and Thoracic Reflections | `your-recovery-stone.svg` and one for each of the other 22 patient pages, all in the layered paper style Professor Lim approved on 23 December 2026 | A graphic in the same style for each new page. Ask Claude to draw it, and show it to Professor Lim before it goes on the site |
| `assets/figures/` | Charts from Professor Lim's published papers, shown on patient pages with a credit in the caption | `violet-single-vs-multiport-pain.png` |

Each folder contains a short note listing what is in it, what is still needed, and the recommended size. GitHub shows that note below the list of files.

Appendix A at the end of this guide lists every folder and every file in it, and which page uses each one.

### Professor Lim's logo

The official logo is kept in `assets/icons/`, in two versions:

- **Dark version** (`logo-on-dark.svg`, or `logo-on-dark-1200.png` for Word, slides and emails): white and blue lungs, for dark or photo backgrounds.
- **Light version** (`logo-on-light.svg`, or `logo-on-light-1200.png`): navy and blue lungs, for white or pale backgrounds.

Always use these files rather than a screenshot or a copy from an email, so the logo looks the same everywhere. The small icon in browser tabs and on phone home screens is made from the light version, in a subtle pale circle; ask Claude to remake it if the logo ever changes.

### Naming photos

- Lower case, with hyphens instead of spaces, and no other punctuation: `sarah-booth.jpg`, not `Sarah Booth (1).JPG`.
- The name says what the picture is: a person's name, an award and year, a book title or a company name.

### Adding or replacing a photo

The pages already expect some photos by name. For example, the About page looks for `assets/team/sarah-booth.jpg` and shows Sarah's initials until it is there. To add or replace one of these:

1. On GitHub, open the right folder (e.g. `assets/team`).
2. Click **Add file → Upload files**, drag the photo in, and click **Commit changes**.
3. Make sure the file name matches **exactly** (rename it on your computer first). The photo appears on the site within a few minutes.

For a new photo that the pages don't yet expect, upload it to the right folder and ask Claude to place it on the page.

Keep photos under 500 KB where possible. Claude can resize a large photo if you ask.

---

### Rotating photos

Three spots on the site take turns showing a set of photos, so the site looks fresh for returning visitors:

| Spot | Folder |
|---|---|
| Homepage background photo | `assets/rotating/hero/` |
| Homepage About photo | `assets/rotating/home-profile/` |
| About page portrait | `assets/rotating/about-profile/` |

- **To add a photo to a rotation,** upload it into that folder. To take one out, delete it. Nothing else needs changing.
- **Photos take turns in file-name order,** so start each name with a number: `01-…`, `02-…`.
- **The photos change every Monday.** Every visitor sees the same photo that week. To change a spot to daily, open `_data/photo-rotation.yml`, change `weekly` to `daily` on that line, and commit.
- **Homepage background photos** must be wide (saved at 2400 by 1600 pixels), with Professor Lim on the **right**, because the headline sits on the left. Ask Claude to check and position them before they go in.
- **No repeats:** the homepage background, the homepage About photo and the About page portrait never show the same photo in the same week. This works because of the order of the photos, so the same photo keeps the same name in every folder (only the number differs). After adding, removing or renaming any rotating photo, ask Claude to run the photo check (`tools/check-photo-rotation.py`); it reports OK or tells you which photo would repeat.
- **The homepage About photo and the About page portrait share one set of photos,** so the two pages never show the same picture in the same week. Both folders hold the same photos, but the homepage is numbered one step ahead (the About page's `02` is the homepage's `01`, and the About page's `01` is the homepage's last). Add or remove a photo in **both** folders and keep this numbering, or simply ask Claude to do it.
- **About photos** (both of those spots) are upright 4:5, ideally 1200 by 1500 pixels, real photos only, with no colour effects.
- The picture shown when a page is shared on social media stays fixed on the main portrait (`assets/images/eric-lim-portrait.jpg`).
- Anyone else recognisable in a photo, patients especially, must have agreed to it being on the website.

---

### Films on the About page

The About page shows one film at a time beside the quote, taking turns weekly like the rotating photos. The films are listed in **`_data/about-films.yml`**:

```yaml
- vimeo: 231725351
  thumbnail: "vimeo-231725351.jpg"
  label: "Watch: my research on blood tests for cancer"
  title: "Professor Eric Lim on ctDNA research, blood tests for the early detection of cancer"
```

- `vimeo` is the number at the end of the film's Vimeo address (vimeo.com/**231725351**).
- `label` is the wording on the play button. `title` is a short description read out to visitors who use screen readers.
- **To preview a particular film** without waiting for its week, add `?film=` and its position in the list to the About page address, e.g. **www.drericlim.com/about/?film=2#film** for the second film.
- `thumbnail` is the cover picture shown behind the play button, kept in `assets/films/` (named `vimeo-` plus the film's number). Ask Claude to fetch it from Vimeo when adding a film.
- **To add a film,** copy a block, paste it at the end of the list, change the details and commit. Or simply give Claude the Vimeo link.
- **To remove one,** delete its block. Films take turns in the order listed.
- **In Vimeo, each film must be allowed to play on the website.** Open the film in Vimeo, go to **Settings → Privacy → "Where can this be embedded?"**, choose **Specific domains**, and add `drericlim.com` and `www.drericlim.com`. Otherwise the site shows a Vimeo message saying the video can't be played here.
- When a film finishes, the website puts the cover back automatically. In Vimeo, it's still worth setting each film's **End screen** to **Empty** (Share → Embed → End screen), so Vimeo never suggests other videos.
- To change how often the film changes, edit the `about-film` line in `_data/photo-rotation.yml` (`weekly` or `daily`).

### Films on the patient pages (added 23 December 2026)

Seven patient pages show one of Professor Lim's Vimeo films under the "In brief" box: Early lung cancer, Locally advanced lung cancer, Advanced lung cancer (stage IV), Mediastinal surgery, Pneumothorax, Pleural effusion and Day case thoracic surgery. The films are in English with Arabic subtitles.

- **To add, change or remove a film,** give Claude the Vimeo link and the name of the page.
- The films are kept in Professor Lim's Vimeo account, so **that account must stay open** for them to play.
- A new film must be allowed to play on the website: see the Vimeo setting described above.

---

## 7. Recently added, and still to come

Fuller sections will be added to the guide as each piece is finished:

- **The contact form:** connected on 23 December 2026 through Formspark, a form service. Each enquiry arrives as an email to Professor Lim and Maria, titled "Website enquiry" and the subject chosen. Press Reply to answer the person directly. Formspark also keeps a copy until someone deletes it in its dashboard, and holds suspected spam there for 30 days, so look there if a message seems to be missing. Formspark's terms do not allow health information to be collected, so please delete each message from its dashboard once it has been dealt with.
- **Privacy notice** (`/privacy`, built 23 December 2026): it makes promises that the team must keep. Delete each message from the Formspark dashboard **within one month**, and delete enquiry emails from people who do not become patients **after 12 months**. If someone asks to see, correct or delete their details, reply within one month; acknowledge a complaint about privacy within 30 days.
- **virtual Grand Rounds registration:** from 18 December 2026 every Register button on the virtual Grand Rounds page opens the series' Zoom Events registration page, set up in Professor Lim's Zoom account. Registration questions, reminder emails and branding are changed in Zoom, not on the website. If Zoom ever gives the series a new registration link, ask Claude: "Please change the vGR registration link to ...". (The programme and speaker photos update from the sheet: see section 5.)
- **Testimonials by email:** live on trial from 15 November 2026 for Professor Lim's own forwards (section 5); for Professor Lim's and Maria's forwards.
- **Roles and committees, and Awards (About page):** these come from A3, Professor Lim's academic record, not from anything the team types. Only the entries he ticks "Show on website" in A3 appear. To correct one, change it in A3, then ask Claude: "Please update the website from A3."
- **Publications (For professionals page):** the list also comes from A3. To add or correct a paper, change it in A3. The website updates itself from A3 on the 3rd of each month. To update it sooner, ask Claude: "Please update the website from A3."
- **Further papers under VIOLET and MARS 2 (For professionals page):** these short lists are chosen by Professor Lim and do not come from A3. To add or remove a paper, ask Claude and give the paper's title or DOI.
- **In the press page:** live from 24 December 2026. To add a news story, send Claude the link and say "Please add this to the press page". Every entry needs a working link, so that readers can check it. If a newspaper removes an old article, ask Claude to take the link off.
- **Thoracic Reflections:** shown as "Coming soon" until the first essays are ready. The full design for the section is saved in `docs/thoracic-reflections-section-v1.8.html`.
- **Articles:** publishing a new article or video. (Patient guides are now covered in section 4.)
- **Launch:** done on 24 December 2026. What was changed, and how to undo it, is in `docs/launch-plan.md`.

---

## Appendix A. Where every picture and file is kept

The master copy of everything on the website is in GitHub (**github.com/drericlim/drericlim.github.io**). Google Drive holds reference copies and the original photo library. **Whenever a picture or file is added, renamed or removed, update this appendix** (Claude does this automatically when it makes the change).

Last updated 6 November 2026.

### In GitHub: pictures (`assets/`)

| Folder | Used on | What is in it now | Still needed |
|---|---|---|---|
| `assets/images/` | Across the site, and the preview picture when a page is shared | `eric-lim-portrait.jpg`, `eric-lim-portrait-2.jpg`, `ward-round.jpg` | Higher-resolution portraits |
| `assets/rotating/hero/` | Homepage, large photo at the top (changes weekly) | 6 photos, all 2400 by 1600, Professor Lim on the right: `01-eric-lim-speaking-green.jpg`, `02-eric-lim-theatre.jpg`, `03-eric-lim-seated-theatre.jpg`, `04-eric-lim-speaking-slide.jpg`, `05-eric-lim-speaking-blue.jpg`, `06-eric-lim-theatre-team.jpg` | Nothing (theatre photos 02, 03, 06 are enlarged from the only copies available). The colleagues shown in 02 and 06 have agreed to appear |
| `assets/rotating/home-profile/` | Homepage, About section photo (changes weekly) | The same 9 photos as `about-profile/`, numbered one step ahead (see Rotating photos) | Nothing; add new About photos to both folders |
| `assets/rotating/about-profile/` | About page, portrait at the top (changes weekly) | 9 photos, all 1200 by 1500: `01-eric-lim-speaking-blue.jpg`, `02-eric-lim-theatre-profile.jpg`, `03-eric-lim-speaking-green.jpg`, `04-eric-lim-lab.jpg`, `05-eric-lim-theatre-red-screen.jpg`, `06-eric-lim-speaking-slide.jpg`, `07-eric-lim-theatre.jpg`, `08-eric-lim-speaking-podium.jpg`, `09-eric-lim-theatre-masked.jpg` (this one 500 by 749) | Nothing (theatre photos 02, 05, 07, 09 are enlarged from the only copies available) |
| `assets/awards/` | About page, Awards list (small 80px squares) | `laingbuisson-innovation-in-care-2025.jpg` (award evening photo), `iaslc-ginsberg-award.jpg` (IASLC logo), `scts-research-prizes.jpg` (SCTS crest) | None |
| `assets/team/` | About page, team list (circles). Originals and copies of the crops: Google Drive, Images > 2026 Team photos | `maria-leung.jpg`, `christopher-arumugam.jpg`, `paulo-de-sousa.jpg`, `abigail-palmares.jpg`, `sarah-booth.jpg` | 1 more team photo (Michael Evans) |
| `assets/books/` | About page, books | `integrated-textbook-of-medicine-and-surgery.jpg`, `churchills-pocketbook-of-differential-diagnosis.jpg` | None |
| `assets/films/` | About page, patient pages and In the press, cover pictures for the films | `vimeo-199325659.jpg`, `vimeo-199445739.jpg`, `vimeo-231725351.jpg` | None |
| `assets/partners/` | virtual Grand Rounds page, partner logos | `astrazeneca.svg`, `medtronic.svg` | Official Medtronic, AstraZeneca and Medela logos |
| `assets/speakers/` | virtual Grand Rounds page, speaker headshots | none yet | Saved by the daily sync from the sheet's Photos tab (400 by 400, named after the speaker); `sources.csv` records which link each came from |
| `assets/testimonials/` | Homepage quotes and the future testimonials page | `duilio-barbosa.jpg`, `erika-dwek.jpg`, `richard-warren.jpg`, `rachel-loye.jpg` | None |
| `assets/articles/` | Patient guides (the round picture at the top of each guide), articles and Thoracic Reflections | `single-keyhole-surgery-stone.jpg`, `personalised-care-stone.jpg`, `your-consultation-stone.jpg`, `your-operation-stone.jpg` (800 by 800; Your operation shows Professor Lim operating, his own choice; the others are stand-ins cropped from photos already on the site) | A picture of its own for each guide, square, at least 800 by 800, subject in the middle. Your recovery has none yet |
| `assets/figures/` | Single keyhole surgery | `violet-single-vs-multiport-pain.png` (pain scores, single vs several incisions, VIOLET; from Lim et al, JTCVS Open 2024) | A new chart from one of his papers, credited in its caption |
| `assets/icons/` | Every page: the logo beside Professor Lim's name, the browser-tab icon and phone icons | Logo files (`logo-on-dark.svg`, `logo-on-light.svg` and PNG copies), icon files (`favicon.ico`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`) and their sources | None |

### In GitHub: text the team edits (`_data/`)

| File | Used on | What it holds |
|---|---|---|
| `_data/testimonials.yml` | Homepage "In their own words" | Patient testimonials, newest first |
| `_data/vgr-programme.csv` | virtual Grand Rounds programme | What the website shows from the vGR programme sheet, saved daily at 5pm by the script; do not edit here |
| `_data/vgr-feedback.yml` | virtual Grand Rounds "In their own words" | Attendee and speaker quotes, newest first |
| `_data/vgr-archive.yml` | virtual Grand Rounds archive | Every past lecture: date, title, speaker, institution, Vimeo and Spotify links, stars |
| `_data/photo-rotation.yml` | Homepage and About | How often the rotating photos change |
| `_data/about-films.yml` | About page | The three Vimeo films and their cover pictures |
| `_data/positions.json`, `_data/awards.json` | About, Roles and committees and Awards | The entries he has ticked for the website in A3. Not edited by hand |
| `_data/award-pictures.json` | About, Awards | Which picture goes with which award |
| `_data/publications.json` | For professionals, Publications | Professor Lim's papers, from A3. Not edited by hand |

### In GitHub: records

| File | What it holds |
|---|---|
| `README.md` | Version register and full history of changes |
| `docs/managers-guide.md` | This guide |
| `CLAUDE.md` | Instructions Claude follows when the team asks it to make changes |
| `tools/publications/build.py` | The script that writes the publications list into the For professionals page |
| `docs/thoracic-reflections-section-v1.8.html` | The full Thoracic Reflections section, kept for when the series launches |
| `tools/drive-backup/` | The nightly script that saves Drive copies of the approved pages (with setup steps) |

### In Google Drive

| Folder | What is in it |
|---|---|
| **Personal website** folder (drive.google.com/drive/folders/1d-suhHutQ2Nndfd-cHDlm_kAuBiztmFl) | Reference copies of approved pages and logos, named by date and version, e.g. `20261220-homepage-v1.28.html`. Older copies end in `-superseded`. Saved automatically every night (between 11pm and midnight) by the script in `tools/drive-backup/` in GitHub, which runs in Professor Lim's Google account. Please don't add or rename page copies here by hand. |
| **Images** folder (drive.google.com/drive/folders/1MIgcWqehVYCUfLlW7_2Eu7OitVH7p38p) | Professor Lim's original photo library (theatre, clinic, portraits, awards and conferences, 2008 to 2026). Photos are chosen from here, resized, and the website copy is put in the right `assets/` folder above. The originals stay in Drive. |

