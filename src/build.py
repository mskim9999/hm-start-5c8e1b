# 장 파일(ch0~ch4.html)을 shell.html에 끼워 index.html 한 파일로 만든다.
# 실행: python src/build.py  (신입사원_가이드 폴더에서)
import pathlib, re, sys

src = pathlib.Path(__file__).resolve().parent
out = src.parent / "index.html"
shell = (src / "shell.html").read_text(encoding="utf-8")
parts = []
for i in range(5):
    p = src / f"ch{i}.html"
    if p.exists():
        parts.append(p.read_text(encoding="utf-8"))
    else:
        print("없음:", p.name)
html = shell.replace("<!--CHAPTERS-->", "\n".join(parts))
out.write_text(html, encoding="utf-8", newline="\n")

ids = re.findall(r'class="sec" id="([^"]+)"', html)
dup = {i for i in ids if ids.count(i) > 1}
goes = set(re.findall(r'data-go="\d:([^"]+)"', html))
missing = goes - set(ids)
sys.stdout.reconfigure(encoding="utf-8")
print(f"index.html {out.stat().st_size:,}B · 절 {len(ids)}개 · 중복 id {sorted(dup)} · 없는 이동 대상 {sorted(missing)}")
