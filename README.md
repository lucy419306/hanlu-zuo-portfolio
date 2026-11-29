# Hanlu Zuo portfolio website

Static, 22-page conversion using `Portfolio (14).pdf` as the base, the supplied single-page `Portfolio (19).pdf` for page 7, `Portfolio (16).pdf` for the contents page (page 3), and `Portfolio (18).pdf` for the songwriting page (page 21). The downloadable `portfolio.pdf` combines these pages. Each page is a 2560 × 1440 PNG rendered directly from the 1440 × 810 point PDF, with SVG links and media positioned in PDF coordinates. The site has no build step or backend.

Live site: https://lucy419306.github.io/hanlu-zuo-portfolio/

## Preview locally

From this folder, run:

```sh
python3 -m http.server 8765
```

Open `http://localhost:8765/`.

## Deploy to GitHub Pages

1. Put the **contents of this folder** at the root of a GitHub repository. Keep `.nojekyll` and all relative asset paths.
2. In the repository's **Settings → Pages**, choose **Deploy from a branch**, select the published branch, and select **/(root)**.
3. Wait for GitHub Pages to provide the public URL, then check that the PDF, videos, GIF, directory links, and external links load there.

The site is approximately 108 MiB, and no individual file exceeds GitHub's 100 MiB regular Git object limit. GitHub Pages lists a 1 GB maximum published site size. The live URL and all 30 checked assets returned HTTP 200 on 2026-11-28. [Pages source setup](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site), [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits), [repository file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).

## Structure

- `index.html`, `styles.css`, `site.js`: deployable site.
- `assets/pages/01.png`–`22.png`: original-PDF page renderings, in order.
- `assets/media/original/`: unchanged supplied MP4 and GIF files.
- `assets/media/posters/`: still images clipped from the PDF media areas.
- `portfolio.pdf`: complete downloadable PDF.
- `pages.json`: PDF-extracted text used for the visually hidden accessibility layer.
- `generate_site.py`: regenerates `index.html` after changing overlay coordinates or accessibility text.
- `reports/`: visual and functional QA findings.

## Display rules

The page width is `100%` of the browser content width, with a 16:9 aspect ratio. Pages have no added gap, margin, padding, border, radius, shadow, maximum width, or internal responsive rearrangement. Mobile uses the same page geometry and browser zoom. The PDF download link is outside the 22-page sequence.

Video playback begins only after a visitor activates the media area or P14's existing “Watch the Film” text. Controls stay inside the original media rectangle. The GIF loads when P11 approaches the viewport. Media source files are not trimmed, retimed, muted, or re-encoded.

## Technical notes

- The linked NetEase songs may restrict playback outside China. A successful redirect from this environment does not establish US playback availability.
- External game and song services are outside this repository and can change independently.
- The static PNG pages preserve the PDF appearance. The accessible text layer is visually hidden and is not selectable on the page image. The full PDF remains available to download.
