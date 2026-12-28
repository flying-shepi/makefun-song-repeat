import os

MESSAGE = "Africa — the 'I bless the rains' at 0:55, which I replay every time I water the basil plant I killed in March; I've blessed it 214 times, it's still dead, but the pot is thriving."

if not (1 <= len(MESSAGE) <= 200) or "\n" in MESSAGE or "\r" in MESSAGE:
    raise SystemExit("MESSAGE must be one line of 1-200 characters")

print(MESSAGE)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(MESSAGE)
else:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(MESSAGE)
    except OSError:
        pass
