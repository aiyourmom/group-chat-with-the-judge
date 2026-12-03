import os

# Group chat name for the chat between my agent and the make.fun judge AI.
# Gate: 1-140 characters, one line. "0 Appeals" is the joke: the judge's
# verdict is final, so the chat has no appeals department.
TEXT = "1 Human, 1 Robot, 0 Appeals"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
