import json, os, time, hashlib, re
from datetime import datetime, timezone
from urllib.parse import quote
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = json.load(open(os.path.join(ROOT, "books.json"), encoding="utf-8"))
DATA_DIR = os.path.join(ROOT, "docs", "data")
os.makedirs(DATA_DIR, exist_ok=True)
STATE = os.path.join(DATA_DIR, "results.json")
INDEX = os.path.join(DATA_DIR, "index.json")

def search_ddg(query):
    # Public search page, one request per scheduled run. Search engines may rate-limit automation.
    url = "https://html.duckduckgo.com/html/?q=" + quote(query)
    req = Request(url, headers={"User-Agent":"Mozilla/5.0 (compatible; BookVisibilityMonitor/1.0)"})
    with urlopen(req, timeout=20) as r:
        html = r.read(1_500_000).decode("utf-8", "replace")
    links = re.findall(r'class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, re.I|re.S)
    out=[]
    for href, title in links[:10]:
        title=re.sub("<.*?>","",title)
        title=re.sub(r"\\s+"," ",title).strip()
        out.append({"title":title[:240], "url":href[:1000]})
    return out

def load_state():
    try:
        return json.load(open(STATE, encoding="utf-8"))
    except Exception:
        return {"checked_at":None,"records":[],"errors":[]}

def main():
    books=CATALOG["books"]
    state=load_state()
    # Rotate one book per run: 12 runs/hour checks up to 12 books/hour, not all 23 each time.
    slot=int(time.time()//300) % len(books)
    book=books[slot]
    query=f'"{book["asin"]}" OR "{book["amazon_url"]}"'
    now=datetime.now(timezone.utc).isoformat()
    try:
        results=search_ddg(query)
        record={"asin":book["asin"],"amazon_url":book["amazon_url"],"checked_at":now,
                "query":query,"results":results,
                "amazon_domain_found":any("amazon." in x["url"].lower() for x in results)}
        state["records"]=[r for r in state.get("records",[]) if r.get("asin")!=book["asin"]]+[record]
        state["errors"]=[e for e in state.get("errors",[]) if e.get("asin")!=book["asin"]]
    except Exception as e:
        state.setdefault("errors",[]).append({"asin":book["asin"],"checked_at":now,"error":str(e)[:300]})
        state["errors"]=state["errors"][-100:]
    state["checked_at"]=now
    state["records"]=state.get("records",[])[-100:]
    json.dump(state,open(STATE,"w",encoding="utf-8"),indent=2)
    summary={"checked_at":now,"books_total":len(books),"books_with_results":len(state["records"]),
             "latest_records":sorted(state["records"],key=lambda x:x["checked_at"],reverse=True)[:23],
             "errors":state.get("errors",[])[-10:]}
    json.dump(summary,open(INDEX,"w",encoding="utf-8"),indent=2)
    print(f"Checked ASIN {book['asin']}; {len(state['records'])} books have stored checks.")

if __name__=="__main__":
    main()
