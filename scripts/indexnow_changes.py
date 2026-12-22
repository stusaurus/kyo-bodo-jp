"""Compute IndexNow notifications before deployment; send only after deployment."""
import hashlib
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

BASE = "https://choice-kurashi.com/kyo-bodo-jp/"
HOST = "choice-kurashi.com"
MANIFEST = "indexnow-content-manifest.json"
PLAN = Path("indexnow-plan.json")
RECEIPT = Path("indexnow-receipt.txt")
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def validate_url(url):
    parts = urlsplit(url)
    if not url.startswith(BASE) or parts.query or parts.fragment:
        raise ValueError("URL outside site scope")
    relative = unquote(url[len(BASE):])
    if "\\" in relative or any(x in (".", "..") for x in relative.split("/")):
        raise ValueError("unsafe path")
    return relative

def sitemap_urls(data):
    root = ET.fromstring(data)
    if root.tag != NS + "urlset":
        raise ValueError("unexpected sitemap")
    urls = [node.text for node in root.findall(NS + "url/" + NS + "loc")]
    if not urls or len(urls) != len(set(urls)):
        raise ValueError("empty or duplicate sitemap")
    for url in urls:
        validate_url(url)
    return urls

def manifest_for(site):
    urls = sitemap_urls((site / "sitemap.xml").read_bytes())
    result = {}
    for url in urls:
        rel = validate_url(url)
        path = site / rel
        if not rel or rel.endswith("/"):
            path = path / "index.html"
        result[url] = digest(path.read_bytes())
    return result

def changes(previous, current):
    return sorted(url for url in previous.keys() | current.keys()
                  if previous.get(url) != current.get(url))

def read_public(url):
    with urlopen(Request(url, headers={"Cache-Control": "no-cache",
                                       "User-Agent": "kyo-bodo-indexnow/1.0"}), timeout=30) as r:
        return r.read()

def previous_manifest(current):
    try:
        raw = read_public(BASE + MANIFEST)
        payload = json.loads(raw)
        previous = payload["pages"]
        pending = payload["pending"]
        if not isinstance(pending, list) or len(pending) != len(set(pending)):
            raise ValueError("invalid pending URLs")
        for url in pending:
            validate_url(url)
        acknowledged = RECEIPT.exists() and RECEIPT.read_text().strip() == digest(raw)
        pending = [] if acknowledged else pending
    except HTTPError as exc:
        # 404: no manifest yet. 522: Cloudflare has no route for this path yet
        # (first deployment to a new address).
        if exc.code not in (404, 522):
            raise
        # First deployment with a manifest: compare real live HTML, not guesses.
        from concurrent.futures import ThreadPoolExecutor
        try:
            urls = sitemap_urls(read_public(BASE + "sitemap.xml"))
        except HTTPError as missing:
            if missing.code not in (404, 522):
                raise
            # Nothing is published at this address yet: every page is new.
            return {}, []
        previous = {url: "removed" for url in urls if url not in current}
        common = [url for url in urls if url in current]
        with ThreadPoolExecutor(max_workers=4) as pool:
            previous.update(zip(common, pool.map(lambda u: digest(read_public(u)), common)))
        return previous, []
    if not isinstance(previous, dict) or not previous:
        raise ValueError("invalid previous manifest")
    for url, checksum in previous.items():
        validate_url(url)
        if not isinstance(checksum, str) or len(checksum) != 64 or any(c not in "0123456789abcdef" for c in checksum):
            raise ValueError("invalid checksum")
    return previous, pending

def prepare():
    site = Path("site")
    current = manifest_for(site)
    previous, pending = previous_manifest(current)
    urls = sorted(set(changes(previous, current)) | set(pending))
    manifest_bytes = (json.dumps({"pages": current, "pending": urls}, sort_keys=True) + "\n").encode()
    (site / MANIFEST).write_bytes(manifest_bytes)
    PLAN.write_text(json.dumps({"manifest_sha256": digest(manifest_bytes),
                                "urls": urls}, indent=2), encoding="utf-8")
    print("IndexNow plan:", len(urls), "changed/added/deleted URLs;", len(current), "current pages")

def notify():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    if digest(read_public(BASE + MANIFEST)) != plan["manifest_sha256"]:
        raise RuntimeError("published manifest does not match deployment")
    urls = plan["urls"]
    if len(urls) != len(set(urls)):
        raise ValueError("duplicate notification URLs")
    for url in urls:
        validate_url(url)
    if not urls:
        print("IndexNow: no changed URLs; notification skipped")
        RECEIPT.write_text(plan["manifest_sha256"] + "\n")
        return
    key = os.environ["INDEXNOW_KEY"]
    key_url = BASE + key + ".txt"
    if read_public(key_url).decode().strip() != key:
        raise RuntimeError("IndexNow key verification failed")
    for start in range(0, len(urls), 10000):
        batch = urls[start:start+10000]
        request = Request("https://api.indexnow.org/IndexNow",
                          data=json.dumps({"host": HOST, "key": key,
                                           "keyLocation": key_url, "urlList": batch}).encode(),
                          headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
        with urlopen(request, timeout=30) as response:
            if response.status not in (200, 202):
                raise RuntimeError("unexpected IndexNow response")
            print("IndexNow", response.status, "changed URLs", len(batch))
    RECEIPT.write_text(plan["manifest_sha256"] + "\n")

if __name__ == "__main__":
    import sys
    {"prepare": prepare, "notify": notify}[sys.argv[1]]()
