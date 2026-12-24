# Approach: read the only file in the input directory as bytes and strip one
# trailing LF. Split the line on digit runs with re.split so letter segments and
# counts alternate, then multiply each letter byte-run by its count. Join the
# parts, append one LF, and write the result to a .out file.
# Splitting at digit runs keeps parsing in C-speed regex code and avoids a Python-level character loop.
import os, re
def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(idir)[0]
    data = open(os.path.join(idir, name), "rb").read()
    if data.endswith(b"\n"):
        data = data[:-1]
    toks = re.split(rb"(\d+)", data)
    # toks: letter-run bytes, count, letter-run, count, ... letters may be multi-char runs of distinct letters? No: each token before a count is exactly the letters since last count, which is a single letter char possibly repeated pattern like 'ab' for a-count then b... actually split on digits keeps the letter segments between counts; each segment is exactly 1 char.
    parts = []
    ap = parts.append
    for i in range(0, len(toks) - 1, 2):
        ap(toks[i] * int(toks[i + 1]))
    out = b"".join(parts) + b"\n"
    os.makedirs(odir, exist_ok=True)
    base = name[:-3] if name.endswith(".in") else name
    open(os.path.join(odir, base + ".out"), "wb").write(out)
main()
