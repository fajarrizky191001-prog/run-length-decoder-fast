# Byte translation separates tallies from letters; repeats are tabled.
import os

filename = os.listdir("/input")[0]
with open("/input/" + filename, "rb") as handle:
    raw = handle.read()
tallies = raw.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()
letters = raw.translate(None, b"0123456789\n")
repeats = [[]] * 97 + [[bytes((code,)) * n for n in range(65)] for code in range(97, 123)]
pieces = []
for code, tally in zip(letters, tallies):
    if len(tally) == 1:
        pieces.append(repeats[code][tally[0] - 48])
    else:
        amount = int(tally)
        pieces.append(repeats[code][amount] if amount < 65 else bytes((code,)) * amount)
with open("/output/" + filename[:-3] + ".out", "wb") as handle:
    handle.write(b"".join(pieces) + b"\n")
