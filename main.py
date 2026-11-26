import os

# One-line review a dog gives the mailman: a jealous grievance, told in a
# dog's voice (smell first), with the punch at the end. One line, no
# trailing newline, 114 characters (gate: 1-200 UTF-8 chars).
ENTRY = "One star. He visits every house on the street and smells like forty other dogs' front doors. I am not sharing him."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
