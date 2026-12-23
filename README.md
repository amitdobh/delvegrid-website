# DelveGrid Cloud Solutions website

Cloudflare Pages builds this site automatically every time a change is saved here.

- **Build command:** `python3 build.py`
- **Build output directory:** `dist`

## Change a service

1. Open `content.py` and click the pencil icon (Edit).
2. Find the service by its `title=` line and change the text between the quotes.
3. Click **Commit changes**. The live site updates in about a minute.

Each service has:

| Field | Where it shows |
|---|---|
| `title`, `card`, `highlights` | Its card on the home page |
| `h1`, `intro`, `glance` | Top of its own page |
| `included` | "What's included" (title, description pairs) |
| `start` | The "how to start" panel |
| `steps`, `faq` | "How it runs" and its questions |

**Add a service:** copy one whole `dict(...)` block, including the comma after it, and give it a new `slug` (used in the web address, e.g. `managed-services`). The home card, page, footer link and "Other services" links are created automatically. Also add its name to `OPTIONS` in `build.py` so it appears in the contact form.

**Remove a service:** delete its whole `dict(...)` block.

**Home page questions:** edit `HOME_FAQ` at the bottom of `content.py`.

## Rules for editing

- Keep the quotes and commas. Use ’ (curly apostrophe) inside text, or the text will end early.
- If a change breaks the build, the live site stays on the previous version. In Cloudflare, open the failed deployment's log to see the line, or undo the commit on GitHub.

## Other files

- `build.py`: the layout, styles, illustrations and script. It turns `content.py` into the pages.
- `src/preview-restore.html`: used only for the Claude preview; it is left out of the live site.
