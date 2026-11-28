#!/usr/bin/env python3
"""Local gate validator for the news-image-20261127 poster.

Checks the entry the way the bounty gate will: image size and dimensions,
story counts and regions, the date check, and that every drawn scene the
data names exists in the composer. Exits 0 only when every check passes.
"""
import json, os, struct, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" — " + detail) if detail else ""))
    if not ok:
        fails.append(name)

# --- image ---
png = os.path.join(HERE, "entry.png")
size = os.path.getsize(png)
check("image exists", os.path.exists(png))
check("image <= 1 MiB", size <= 1048576, f"{size} bytes")
with open(png, "rb") as f:
    head = f.read(33)
check("PNG signature", head[:8] == b"\x89PNG\r\n\x1a\n")
w, h = struct.unpack(">II", head[16:24])
check("dimensions 1024x1024", (w, h) == (1024, 1024), f"{w}x{h}")
# PNG chunk integrity: walk chunks, verify CRCs
with open(png, "rb") as f:
    data = f.read()
pos, ok_crc, saw_iend = 8, True, False
while pos < len(data):
    ln = struct.unpack(">I", data[pos:pos + 4])[0]
    typ = data[pos + 4:pos + 8]
    crc = struct.unpack(">I", data[pos + 8 + ln:pos + 12 + ln])[0]
    if zlib.crc32(typ + data[pos + 8:pos + 8 + ln]) & 0xFFFFFFFF != crc:
        ok_crc = False
    if typ == b"IEND":
        saw_iend = True
    pos += 12 + ln
check("PNG chunks whole + CRCs", ok_crc and saw_iend)

# --- data ---
d = json.load(open(os.path.join(HERE, "stories.json")))
n = len(d["leads"]) + len(d["mids"]) + len(d["also"])
check("40 stories", n == 40, f"{n}")
check("9 regions", len(d["regions"]) == 9, f"{len(d['regions'])}")
check("13 drawn scenes", len(d["leads"]) + len(d["mids"]) == 13)
check("date is Friday 27 November 2026",
      d["date"] == "Friday 27 November 2026", d["date"])
check("datecheck names the Friday",
      "Friday 27 November 2026" in d["datecheck"])
check("sources listed", len(d["sources"]) > 20)
check("7 timeline points", len(d["timeline"]) == 7)
check("9 map pins", len(d["pins"]) == 9)
scenes = set()
for s in d["leads"] + d["mids"]:
    scenes.add(s["scene"])
check("all scenes implemented",
      scenes <= {"kyiv", "hormuz", "eu", "refinery", "gaza", "kuwait", "nz",
                 "ebola", "cairo", "karachi", "storm", "usaf", "spain"},
      ",".join(sorted(scenes)))

# --- entrypoint ---
main = open(os.path.join(HERE, "main.ts")).read()
check("main.ts copies entry.png", "entry.png" in main and "MAKEFUN_OUTPUT_DIR" in main)

print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
