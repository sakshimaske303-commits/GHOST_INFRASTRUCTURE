"""
download_v23_articles.py  --  the source texts needed to apply the v2.3 site rule (Development Log, Entry 21).

Run after download_v23_inputs.py, from the repository root:   python scripts/acquisition/download_v23_articles.py

Downloads:
  1. the German Wikipedia article text (wikitext, with revision id and time) of every Wikidata candidate
     inside each city whose name starts with Zeche, Schacht or Bergwerk, or contains Siedlung or Kolonie.
     The infobox of a colliery article gives the start and end of work and the mining method, which the
     rule needs. The revision ids record exactly which version of each article was used.
  2. the listing text (Begründung, PDF) of every settlement in the Bochum monument list, which says who
     built the settlement.

Outputs (data/sites_v23/raw/, kept out of git because the texts belong to Wikipedia and Stadt Bochum):
  <city>_dewiki_articles.json
  bochum_begruendung/<ID>.pdf
and data/sites_v23/v23_articles_metadata.json with the download times and counts.
"""
import datetime
import json
import os
import time
import urllib.parse

import geopandas as gpd
import pandas as pd
import requests

SITES = os.path.join("data", "sites_v23")
RAW = os.path.join(SITES, "raw")
API = "https://de.wikipedia.org/w/api.php"
USER_AGENT = "GhostInfrastructure/2.3 (https://github.com/sakshimaske303-commits)"
WAITS_S = [10, 30, 60, 120]
NAME_PATTERN = r"^(Zeche|Schacht|Bergwerk)|Siedlung|Kolonie"


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def http_get(label, url, **kw):
    for attempt, wait in enumerate([0] + WAITS_S):
        if wait:
            print(f"  waiting {wait} s before retrying {label} ...")
            time.sleep(wait)
        try:
            r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=120, **kw)
            r.raise_for_status()
            return r
        except Exception as e:
            print(f"  {label}: attempt {attempt + 1} failed: {type(e).__name__}: {str(e)[:150]}")
    raise SystemExit(f"{label}: all attempts failed. Run the script again later.")


def title_of(url):
    return urllib.parse.unquote(url.rsplit("/wiki/", 1)[-1]).replace("_", " ")


def fetch_articles(titles):
    out = {}
    for i in range(0, len(titles), 50):
        batch = titles[i:i + 50]
        r = http_get(f"Wikipedia batch {i // 50 + 1}", API, params={
            "action": "query", "prop": "revisions", "rvprop": "content|ids|timestamp", "rvslots": "main",
            "format": "json", "formatversion": "2", "redirects": "1", "titles": "|".join(batch)})
        data = r.json()["query"]
        redirect = {d["to"]: d["from"] for d in data.get("redirects", [])}
        for page in data.get("pages", []):
            if "revisions" not in page:
                continue
            rev = page["revisions"][0]
            asked = redirect.get(page["title"], page["title"])
            out[asked] = {"title": page["title"], "revid": rev["revid"], "timestamp": rev["timestamp"],
                          "wikitext": rev["slots"]["main"]["content"]}
        time.sleep(1)
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    meta = {"downloaded_utc": now_utc(), "cities": {}}
    for city in ["bochum", "essen"]:
        cand = pd.read_csv(os.path.join(SITES, f"{city}_wikidata_candidates.csv")).fillna("")
        cand = cand[cand["inside_boundary"].astype(str) == "True"]
        cand = cand[cand["label"].str.contains(NAME_PATTERN, case=False, regex=True) & (cand["dewiki"] != "")]
        titles = sorted({title_of(u) for u in cand["dewiki"]})
        arts = fetch_articles(titles)
        with open(os.path.join(RAW, f"{city}_dewiki_articles.json"), "w", encoding="utf-8") as f:
            json.dump(arts, f, ensure_ascii=False, indent=1)
        meta["cities"][city] = {"candidate_titles": len(titles), "articles_downloaded": len(arts)}
        print(f"{city}: {len(arts)} of {len(titles)} articles downloaded")

    pdf_dir = os.path.join(RAW, "bochum_begruendung")
    os.makedirs(pdf_dir, exist_ok=True)
    urls = sorted(set(gpd.read_file(os.path.join(SITES, "bochum_denkmal_siedlung.geojson"))["denkmal_ei"].dropna()))
    n = 0
    for url in urls:
        path = os.path.join(pdf_dir, url.rsplit("/", 1)[-1])
        if not os.path.exists(path):
            with open(path, "wb") as f:
                f.write(http_get(url.rsplit("/", 1)[-1], url).content)
            time.sleep(1)
        n += 1
    meta["bochum_begruendung_pdfs"] = n
    print(f"Bochum listing texts: {n} PDFs in {pdf_dir}")
    with open(os.path.join(SITES, "v23_articles_metadata.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    print("\nDone. Send the printed counts back.")


if __name__ == "__main__":
    main()
