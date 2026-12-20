# Kobe Release Tracker

A responsive, static website for upcoming Nike Kobe sneaker releases.

## What's included
- Mobile-friendly release calendar with search and model filters.
- Price, colorway, style code, expected date, source link, and confidence label.
- Automatically refreshed Kobe sneaker news headlines.
- Daily GitHub Actions workflow (14:17 UTC) to update `data/news.json`.
- Manual refresh button and 15-minute in-page refresh.

## Publish it publicly for free with GitHub Pages
1. Create/sign in to a GitHub account.
2. Create a new **public** repository named `kobe-release-tracker`.
3. Upload the contents of this folder (not the ZIP file itself) to the repository root.
4. In the repository, open **Settings → Pages**.
5. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then Save.
6. Open the Pages URL GitHub provides (usually `https://YOUR-USERNAME.github.io/kobe-release-tracker/`).
7. Open **Settings → Actions → General** and make sure workflows are allowed. Run **Actions → Refresh Kobe sneaker news → Run workflow** once to test the news feed.

GitHub Pages may take a few minutes to publish the first time. The daily workflow updates the news headlines; the release calendar in `data/releases.json` is curated and should be reviewed before adding or changing dates. This avoids treating unverified RSS rumors as confirmed release dates.

## Updating the release calendar
Edit `data/releases.json` and add an object with:
`name`, `model`, `date` (YYYY-MM-DD), `dateLabel`, `price`, `sku`, `color`, `status`, `source`, `sourceName`.

Use status labels that clearly distinguish confirmed dates from reported dates and seasonal windows. The current seed entries are reports, not Nike-confirmed announcements. Dates and prices can change.

## Data source note
The news updater queries Google News RSS for Kobe/Nike release coverage. Headlines can contain rumors, duplicates, or inaccurate claims. It does not automatically modify release dates or prices. Verify launch details at Nike SNKRS: https://www.nike.com/launch.
