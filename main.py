import os

TEXT = "Char thick wedges from 1/2 cabbage in 40g foaming salted butter, untouched till mahogany; baste, squeeze over 1/2 lemon—silky, smoky-sweet, steakhouse-bright."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
