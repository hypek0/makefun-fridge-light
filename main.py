import os

os.umask(0o022)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
line = "3:04 a.m.: you ate your sister's rendang straight from the tub, called it 'quality control,' and at breakfast you'll blame the cat."
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")
os.chmod(path, 0o644)
