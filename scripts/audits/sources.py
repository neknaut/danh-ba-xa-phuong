"""Read-only check of published source URLs. Changes need manual review."""
import csv
import ipaddress
import json
import socket
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def observe(url):
    try:
        info = urlsplit(url)
        if info.scheme not in ("http", "https") or info.username or info.port not in (None, 80, 443):
            return {"status": "skipped"}
        if not all(ipaddress.ip_address(a[4][0]).is_global for a in socket.getaddrinfo(info.hostname, None)):
            return {"status": "skipped"}
        req = Request(url, method="HEAD", headers={"User-Agent": "VNAdministrativeData/1.0 source audit"})
        with build_opener(NoRedirect).open(req, timeout=8) as response:
            return {"status": response.status, "etag": response.headers.get("ETag"),
                    "modified": response.headers.get("Last-Modified")}
    except HTTPError as error:
        return {"status": error.code}
    except (OSError, ValueError) as error:
        return {"status": type(error).__name__}


def main():
    file = Path("observations.json")
    old = json.loads(file.read_text()) if file.exists() else {}
    with open("data/sources.csv", encoding="utf-8") as f:
        urls = {r["url"] for r in csv.DictReader(f) if r["url"]}
    with ThreadPoolExecutor(max_workers=4) as pool:
        current = dict(zip(urls, pool.map(observe, urls)))
    review = [{"url": url, "previous": old.get(url), "current": row}
              for url, row in current.items() if row["status"] != 200 or old.get(url) != row]
    file.write_text(json.dumps(current, indent=2, sort_keys=True))
    Path("review.json").write_text(json.dumps(review, indent=2))
    print(f"{len(current)} URL, {len(review)} cần xem. Lần đầu ghi mốc. HTTP HEAD chưa xác nhận nội dung.")


if __name__ == "__main__":
    main()
