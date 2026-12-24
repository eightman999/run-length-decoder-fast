import os
import re


def decode(data):
    if data.endswith(b"\n"):
        data = data[:-1]
    toks = re.split(rb"(\d+)", data)
    return b"".join(
        toks[i] * int(toks[i + 1]) for i in range(0, len(toks) - 1, 2)
    )


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    name = os.listdir(idir)[0]
    with open(os.path.join(idir, name), "rb") as f:
        out = decode(f.read()) + b"\n"

    os.makedirs(odir, exist_ok=True)
    base = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(odir, base + ".out"), "wb") as f:
        f.write(out)


main()
