import os

notice = "Your session has expired. Please log in again"
setup = "your password manager filled in the password in 0.4 seconds"
turn = "the site accepted it"
punch = "then logged you out again for logging in too fast"

ENTRY = f"{notice} — {setup}, {turn}, {punch}."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
