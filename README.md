# Free Amazon book visibility monitor (23 titles)

## What it does
- Rotates through the 23 supplied ASINs, checking one ASIN on each scheduled run.
- Uses a public DuckDuckGo HTML search page to observe whether public search results mention the ASIN/listing.
- Stores timestamped observations and publishes a simple GitHub Pages dashboard.
- Includes manual run support.

## Important limitations
- This is a lightweight public-search monitor, not a ranking manipulation tool.
- It does not generate fake searches, clicks, reviews, purchases, backlinks, or sales.
- It does not guarantee that Amazon will index a listing or improve its ranking.
- Search providers may block or rate-limit automated requests. A failed/empty parse is recorded as a limitation, not proof the book is absent.
- Amazon product pages are not scraped directly. The monitor observes search results and links to the Amazon listing.
- GitHub scheduled Actions are best-effort, can be delayed, and are subject to free-tier usage limits. A five-minute cron is a request, not a guaranteed execution time.
- One title is checked per run, so all 23 titles take about 115 minutes for one complete rotation.
- The dashboard is public if GitHub Pages is enabled on a public repository. Do not add private information.

## Setup (free)
1. Create/sign in to a GitHub account.
2. Create a **public** repository named `book-visibility-monitor`.
3. Upload all files and folders from this project to the repository's root.
4. In repository Settings -> Pages, select **Deploy from a branch**, branch `main`, folder `/docs`, then Save.
5. In Actions, enable workflows if prompted. Open **Book visibility monitor** and click **Run workflow** once.
6. The dashboard will appear at `https://YOUR-USERNAME.github.io/book-visibility-monitor/`.

## Notes
- No API key is required.
- Do not enable paid features or enter payment details.
- If Actions are disabled or scheduled runs do not execute, use the manual Run workflow button.
