import os

L = [bytes((i,)) for i in range(128)]

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
with open(os.path.join(inp, name), "rb") as f:
    data = f.read().strip()

out = []
app = out.append
ch = 0
n = 0
for b in data:
    if b > 96:
        if ch:
            app(L[ch] * n)
        ch = b
        n = 0
    else:
        n = n * 10 + b - 48
app(L[ch] * n)

os.makedirs(outp, exist_ok=True)
with open(os.path.join(outp, name[:-3] + ".out" if name.endswith(".in") else name + ".out"), "wb") as f:
    f.write(b"".join(out))
    f.write(b"\n")
