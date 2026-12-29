import sys

def main():
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    opening = {"(": ")", "[": "]", "{": "}"}
    closing = {")", "]", "}"}
    out = []
    for line in lines:
        stack = []
        ok = True
        for ch in line:
            if ch in opening:
                stack.append(opening[ch])
            elif ch in closing:
                if not stack or stack.pop() != ch:
                    ok = False
                    break
        out.append("true" if ok and not stack else "false")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))

if __name__ == "__main__":
    main()
