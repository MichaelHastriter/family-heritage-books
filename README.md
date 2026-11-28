# Family Heritage Library

A static, dependency-free GitHub Pages website for four 32-page family books. Susan's full manuscript is included; other books are coming soon.

## Publish
1. Create a repository, e.g. `family-heritage-books`. Use a separate repository from Master Arcade.
2. Extract the ZIP and upload its CONTENTS (index.html, books/, books.json, README.md, .nojekyll) to the root of the repo. Commit.
3. In repository Settings → Pages, choose Deploy from a branch, `main`, `/ (root)` and Save. The repository Pages settings will show the live address once published.
4. GitHub Pages sites are normally public even when some plans allow a private source repository. Only publish family content and pictures with permission. Do not put private genealogy notes or family records in the website.

## Susan's illustrations
The reader includes all 32 pages of manuscript text. Although earlier artwork is listed in the user's Library, the original image bytes could not be retrieved in this session. No final artwork is included in the ZIP. Add the actual finished page images (with words included) to `books/susan/` using these filenames: `page-01.png` through `page-32.png` (or .webp/.jpg/.jpeg, lowercase). Do not include multiple versions of a page. The site automatically detects images and displays them as full book pages, preserving aspect ratio. If an image is missing, the exact manuscript page is shown as text. The Read text button always shows the manuscript, even if the image contains a spelling error. Review the selected artwork against the manuscript before publishing.

If artwork is image-only, first add the approved words to the picture using your existing production workflow. The reader expects complete page artwork, not a separate illustration and text layer.

## Reading
Open book; on desktop: cover 1, spreads 2–3, 4–5, …, 30–31, then page 32. On phones in portrait, one page at a time is the default; switch to Two pages whenever desired. Tap an artwork page to focus it, use +/− to magnify, and scroll to pan. Swipe left/right or use Previous/Next or keyboard arrows. Jump directly to any page using the selector. The current page is saved locally on that device; the URL can also be shared to a specific page.

## Add the remaining books
Each book has its own folder in `books/`. Add final page images there. Edit the embedded JSON in `index.html` (script id `book-data`) to replace the chosen entry with its 32 pages and set status to `available`; each page object needs `n`, `title`, `paragraphs`. `books.json` is an editable copy for convenience, not dynamically loaded; keep it synchronized. `update_catalog.py` regenerates the embedded JSON from books.json. Pauline and Mike titles are provisional.

All HTML/CSS/JS lives in index.html, so it can also be opened locally without a server. A browser may restrict some local-file features; GitHub Pages provides normal web behavior. No external libraries, accounts, tracking, or backend.
