#!/usr/bin/env bash
# Which catalog skills and which programs are present.
#   check_skills.sh [--missing] [--tools]
# Reads catalog.md next to this script's parent folder. Skills are found by folder name or by the
# `name:` in their SKILL.md under ~/.claude/skills, ~/.claude/plugins and ~/.agents/skills.
# Names with a colon (plugin skills) are listed as "plugin, not checked". Installs nothing.
here="$(cd "$(dirname "$0")/.." && pwd)"
missing_only=0; tools=0
for a in "$@"; do case "$a" in --missing) missing_only=1;; --tools) tools=1;; -h|--help) sed -n '2,6p' "$0"; exit 0;; esac; done
python3 - "$here/catalog.md" "$missing_only" <<'PY'
import os, re, sys
cat, missing_only = sys.argv[1], sys.argv[2] == "1"
roots = [os.path.expanduser(p) for p in ("~/.claude/skills", "~/.agents/skills")]
names = set()
def add_tree(root):
    for dp, dn, fn in os.walk(root):
        if "SKILL.md" in fn:
            names.add(os.path.basename(dp))
            try:
                t = open(os.path.join(dp, "SKILL.md"), encoding="utf-8", errors="ignore").read(3000)
                m = re.search(r"^name:\s*[\"']?([^\"'\n]+)", t, re.M)
                if m: names.add(m.group(1).strip().replace(" ", "-"))
            except OSError:
                pass
            dn[:] = []
        if dp.count(os.sep) - root.count(os.sep) > 7:
            dn[:] = []
for r in roots:
    if os.path.isdir(r): add_tree(r)
plug = os.path.expanduser("~/.claude/plugins")
if os.path.isdir(plug): add_tree(plug)
try:
    text = open(cat, encoding="utf-8").read()
except OSError:
    print("cannot read " + cat); sys.exit(0)
want = []
for line in text.split("\n"):
    m = re.match(r"^\| ((?:`[^`]+`(?:, )?)+) \|", line)
    if m:
        want += re.findall(r"`([^`]+)`", m.group(1))
    elif line.startswith("- **"):
        want += re.findall(r"`([^`]+)`", line.split("**:", 1)[-1])
builtin = {"artifact-design", "artifact-capabilities"}
seen, have, miss, plugin = set(), [], [], []
for n in want:
    if n in seen: continue
    seen.add(n)
    if ":" in n or n in builtin: plugin.append(n)
    elif n.startswith("/") or n.startswith("-"): continue
    elif n in names: have.append(n)
    else: miss.append(n)
print("catalog skills: %d unique; installed %d; missing %d; plugin (not checked) %d" % (len(seen), len(have), len(miss), len(plugin)))
if miss:
    print("missing: " + ", ".join(miss))
if not missing_only:
    print("installed: " + ", ".join(have))
if len(have) < 5:
    print("NOTE: very few catalog skills are installed. everythinglearn still works with its built-in loop; see catalog.md for sources.")
PY
if [ "$tools" = 1 ]; then
  echo "--- tools"
  for t in python3 node git uv pandoc ffmpeg; do
    if command -v "$t" >/dev/null 2>&1; then printf '%-8s %s\n' "$t" "$($t --version 2>&1 | head -1)"; else printf '%-8s missing\n' "$t"; fi
  done
  python3 -c 'import sys; print("python ok" if sys.version_info >= (3,9) else "python too old: need 3.9+")'
fi
exit 0
