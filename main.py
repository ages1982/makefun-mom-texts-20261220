import os
ENTRY = 'HELLO?? CAN YOU HEAR THIS TEXT?? I PRESSED SEND TWICE SO IT IS TWICE AS URGENT. CALL YOUR MOTHER. -MOM'
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(os.path.join(out, "entry.txt"), 0o644)
except OSError:
    pass
print(ENTRY)
