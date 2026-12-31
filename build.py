"""Publishes delvegrid.com. Cloudflare runs this file on every commit.

It unpacks delvegrid-site.zip into the "dist" folder, which is what goes live.
To update the site: upload a new delvegrid-site.zip to this repository.
"""
import glob
import os
import shutil
import sys
import zipfile

# Contact form: paste your access key from web3forms.com between the quotes.
FORM_KEY = "40cb2245-6b18-4799-923e-356020f46bec"

# Chat assistant (Cloudflare AI Search): paste both addresses between the quotes.
# Leave them empty to turn the chat bubble off.
CHAT_API = "https://00fd5347-0b9a-43d5-985e-77056a77c6e9.search.ai.cloudflare.com/"
CHAT_SCRIPT = "https://00fd5347-0b9a-43d5-985e-77056a77c6e9.search.ai.cloudflare.com/assets/v0.0.40/search-snippet.es.js"

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "dist")
NEEDED = ["index.html", "contact.html", "css/site.css", "js/site.js"]
EMPTY_KEY = "const ACCESS_KEY = '';"


def stop(message):
    # A failed build leaves the current live site in place.
    sys.exit("BUILD STOPPED: " + message)


zips = glob.glob(os.path.join(ROOT, "delvegrid-site*.zip"))
if not zips:
    stop("delvegrid-site.zip is missing. Upload the zip itself, next to build.py.")
if len(zips) > 1:
    names = ", ".join(sorted(os.path.basename(z) for z in zips))
    stop("more than one site zip found (" + names + "). Keep only the newest.")

with zipfile.ZipFile(zips[0]) as z:
    files = [n for n in z.namelist() if not n.endswith("/")]
    missing = [n for n in NEEDED if n not in files]
    if missing:
        stop("the zip does not contain " + ", ".join(missing) + " at its top level.")
    shutil.rmtree(OUT, ignore_errors=True)
    z.extractall(OUT)

script = os.path.join(OUT, "js", "site.js")
with open(script, encoding="utf-8") as f:
    code = f.read()
key = FORM_KEY.strip()
if key:
    if not all(c.isalnum() or c == "-" for c in key):
        stop("FORM_KEY has unexpected characters. Paste only the key.")
    if EMPTY_KEY in code:
        code = code.replace(EMPTY_KEY, "const ACCESS_KEY = '" + key + "';")
        with open(script, "w", encoding="utf-8") as f:
            f.write(code)
elif EMPTY_KEY in code:
    print("NOTE: the contact form has no key yet, so it cannot send messages.")

chat_api = CHAT_API.strip()
chat_script = CHAT_SCRIPT.strip()
if chat_api or chat_script:
    for name, value in (("CHAT_API", chat_api), ("CHAT_SCRIPT", chat_script)):
        if not value.startswith("https://") or any(c in value for c in "\"'<> "):
            stop(name + " must be a full https:// address with nothing else around it.")
    snippet = ('<script type="module" src="' + chat_script + '"></script>\n'
               '<chat-bubble-snippet api-url="' + chat_api + '"></chat-bubble-snippet>\n')
    added = 0
    for page in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        with open(page, encoding="utf-8") as f:
            html = f.read()
        if "<chat-bubble-snippet" in html or "</body>" not in html:
            continue
        with open(page, "w", encoding="utf-8") as f:
            f.write(html.replace("</body>", snippet + "</body>", 1))
        added += 1
    print("Chat assistant added to", added, "pages")

print("Published", len(files), "files from", os.path.basename(zips[0]))
