#!/usr/bin/env python3
"""Puts one version of the Subway Clock online: ship.py <update file> [date].
Notes come from releases.json (newest first). Writes latest.json, which every clock reads, and the patch notes page."""
import hashlib, html, json, pathlib, re, shutil, sys, datetime
R = pathlib.Path(__file__).parent; P = R; rel = json.loads((R / "releases.json").read_text())
top = rel[0]; v = top["version"]
assert [r["version"] for r in rel] == sorted({r["version"] for r in rel}, reverse=True), "versions must go down, newest first"
assert all(top["notes"].get(k) for k in ("en", "ko")) and len(top["notes"]["en"]) == len(top["notes"]["ko"]) <= 8, "notes needed in both languages, 8 at most"
data = pathlib.Path(sys.argv[1]).read_bytes()
assert data[0] == 0xE9 and 500000 <= len(data) <= 0x400000, "that is not an update file"
assert b"SUBWAYCLOCK-VERSION-%d;" % v in data, f"that file is not version {v}"
name = f"subwayclock-{v}.bin"
if (P / name).exists(): assert (P / name).read_bytes() == data, f"version {v} is already online with other contents; use a new number"
shutil.copyfile(sys.argv[1], P / name)
out = {"version": v, "date": top["date"], "file": name, "size": len(data), "sha256": hashlib.sha256(data).hexdigest(), "notes": top["notes"]}
s = json.dumps(out, ensure_ascii=False, indent=1); assert len(s.encode()) < 8192; (P / "latest.json").write_text(s)
for f in P.glob("subwayclock-*.bin"):  # keep the last three
    if int(re.search(r"(\d+)", f.name)[1]) not in [r["version"] for r in rel[:3]]: f.unlink()
e = html.escape; day = lambda d: datetime.date.fromisoformat(d).strftime("%B %-d, %Y")
kday = lambda d: "{0.year}년 {0.month}월 {0.day}일".format(datetime.date.fromisoformat(d))
items = "".join(f'<article id="v{r["version"]}"><header><h2><span class="en">Version {r["version"]}</span><span class="ko" lang="ko" hidden>버전 {r["version"]}</span></h2><time datetime="{r["date"]}"><span class="en">{day(r["date"])}</span><span class="ko" lang="ko" hidden>{kday(r["date"])}</span></time></header>' + "".join(f'<ul lang="{l}" class="{l}">' + "".join(f"<li>{e(t)}</li>" for t in r["notes"][l]) + "</ul>" for l in ("en", "ko")) + "</article>" for r in rel)
page = (R / "page.html").read_text().replace("{{items}}", items); (P / "index.html").write_text(page)
(R / ".nojekyll").touch()
print("ready: version", v, len(data), "bytes")
