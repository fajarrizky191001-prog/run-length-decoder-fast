# Split counts from letters by byte translation, then repeat each letter.
import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()
counts = data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()
letters = data.translate(None, b"0123456789\n")
table = [[]] * 97 + [[bytes((c,)) * n for n in range(65)] for c in range(97, 123)]
out = []
for c, n in zip(letters, counts):
    if len(n) == 1:
        out.append(table[c][n[0] - 48])
    else:
        k = int(n)
        out.append(table[c][k] if k < 65 else bytes((c,)) * k)
with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(b"".join(out) + b"\n")
