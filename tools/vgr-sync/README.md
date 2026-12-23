# virtual Grand Rounds programme, from the sheet to the website

The programme on `/virtual-grand-rounds` comes from Professor Lim's [vGR programme sheet](https://docs.google.com/spreadsheets/d/1E8TL6qWcpl7RqUT46GPLmxMvM08R-h863AVdJJajmJM). It updates itself every day at 5pm UK time.

## How it works

1. **`Code.gs`** (Google Apps Script, in Professor Lim's Google account) runs every day between 5pm and 6pm UK time. It reads the programme tab (the tab named with the current year, such as **2027**, so it moves to a new year's tab on 1 January even if that tab was started earlier; before the site's first year, the next year's tab; otherwise the first tab: Date, Topic, Speaker 1, Institution 1) and the **Photos** tab, and keeps only what the website shows: date, title, first speaker (without anything in brackets), institution and photo link. **Email addresses and every other column stay in Google.** If the result differs from `_data/vgr-programme.csv` in GitHub, it saves the new file there. The sheet is never published or shared for this.
2. **`.github/workflows/vgr-sync.yml`** runs when that file changes (or by hand from the Actions tab). It runs **`sync.py`**, which rewrites the upcoming sessions, the year's programme, the lecture count and the JSON-LD on the page, and saves speaker photos. Nothing else on the page changes.

**Status (column J):** a speaker is named on the website only when their Status begins with **Confirmed** (so "Confirmed (needs new date)" counts). For any other status (Invited, To invite, New date needed, or blank) the talk is listed with its title and "Speaker to be confirmed": no name, institution or photo, and the name is not copied to GitHub. Change the Status to Confirmed when the speaker accepts, and they appear at the next 5pm update.

The year shown on the site follows the programme data by itself: the vGR page headings come from `sync.py`, and the For professionals button ("View the 2027 programme") and the archive's back link read the year from `_data/vgr-programme.csv` when GitHub Pages builds the site. Nothing needs changing by hand each January.

`sync.py` skips weeks with a title but no speaker (conferences, holidays), shows "TBC" as "Speaker to be confirmed", and treats every talk as 08:00 UK time. Photos: a Google Drive link (in the shared folder "vGR speaker photos", anyone with the link can view) is downloaded, cropped square and saved as `assets/speakers/firstname-lastname.jpg` at 400 by 400; any other link (a profile page) is listed in the workflow run's summary for Claude to fetch on request. `assets/speakers/sources.csv` records which link each photo came from.

The column names Date, Topic, Speaker 1, Institution 1 and Status must stay as they are; other columns can be added, moved or renamed freely.

## Setting it up (once, about ten minutes)

1. **A GitHub token** (lets the script save one file to the site). Signed in to GitHub, open **Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token**. Name it "vGR programme sync", resource owner **drericlim**, expiry one year, repository access **Only select repositories: drericlim.github.io**, permissions **Contents: Read and write**. Generate it and copy it (it is shown once).
2. Signed in to Google as Professor Lim, go to **script.google.com** and click **New project**. Rename it **drericlim.com vGR programme sync**.
3. Open [`Code.gs` on GitHub](https://github.com/drericlim/drericlim.github.io/blob/main/tools/vgr-sync/Code.gs), click **Copy raw file**, paste over everything in the Apps Script editor and save.
4. Click the cog (**Project Settings**) on the left. Under **Script properties**, click **Add script property**: property `GITHUB_TOKEN`, value the token from step 1. Save.
5. Back in the editor (**< >** on the left), choose **setUp** and click **Run**. Approve the permissions (as for the Drive copies: **Advanced**, then **Go to … (unsafe)**, then **Allow**). The script reads the sheet, saves to GitHub, sends you an email only if something fails, and runs on a schedule.
6. The **Execution log** should end with "Programme saved to GitHub" or "No change to the programme". The clock icon (**Triggers**) shows one daily trigger, `syncVgrProgramme`.

To update the website straight away at any time: in Apps Script choose **syncVgrProgramme** and click **Run**, or ask Claude to update the vGR page. The token expires after a year: generate a new one and replace the script property.

## Testing

`sync.py` was tested on 7 Dec 2026 against the 2027 sheet (38 talks): weeks without a speaker skipped, bracketed notes removed, TBC shown as "Speaker to be confirmed", UK summer-time offsets in the JSON-LD, a profile-page link flagged, and a Drive picture (simulated) cropped to 400 by 400 and not downloaded again while its link is unchanged. `Code.gs` has not yet been run in Apps Script.
