import sys
from pathlib import Path

def pins(path):
    out = {}
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "==" not in line:
            continue
        name, _ver = line.split("==", 1)
        out[name.strip().lower()] = line
    return out

def allow(path):
    text = Path(path).read_text(encoding="utf-8")
    pairs = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or " " not in line:
            continue
        name, lic = line.split(None, 1)
        pairs[name.lower()] = lic.strip()
    return pairs

def main():
    if len(sys.argv) != 4:
        print("usage: python license-new.py <requirements> <allow> <licenses>", file=sys.stderr)
        return 2
    req = pins(sys.argv[1])
    old = pins(sys.argv[2])
    lics = allow(sys.argv[3])
    rows = []
    for name in sorted(req):
        if name in old:
            continue
        lic = lics.get(name)
        if lic is None:
            rows.append(f"unknown license: {name}")
        else:
            rows.append(f"new: {name} {lic}")
    if not rows:
        print("license-new: none")
        return 0
    print("\n".join(rows))
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
