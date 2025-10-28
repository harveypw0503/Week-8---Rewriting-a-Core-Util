#!/usr/bin/env python3
# CS 310: Week 4 - Crontab Helper
# Harvey Walter
# created 10/27/2025

import sys
import re

def unescape(s: str) -> str:
    def repl(match):
        seq = match.group(0)
        # simple known escapes
        if seq == r"\\": return "\\"
        if seq == r"\a": return "\a"
        if seq == r"\b": return "\b"
        if seq == r"\f": return "\f"
        if seq == r"\n": return "\n"
        if seq == r"\r": return "\r"
        if seq == r"\t": return "\t"
        if seq == r"\v": return "\v"
        if seq == r"\?": return "?"
        if seq == r"\"": return "\""
        if seq == r"\'": return "'"
        # HEX escape
        m = re.match(r"\\x([0-9A-Fa-f]{1,2})", seq)
        if m:
            hexv = int(m.group(1), 16)
            return chr(hexv)
        m = re.match(r"\\0([0-7]{1,3})", seq)
        if m:
            octv = int(m.group(1), 8)
            return chr(octv)
        return seq[1:]

    pattern = re.compile(r"\\x[0-9A-Fa-f]{1,2}|\\0[0-7]{1,3}|\\.")
    return pattern.sub(repl, s)

def parse_args(argv):
    flags = {
        "no_newline": False,
        "interpret_escapes": False
    }
    args = []
    it = iter(range(len(argv)))
    i = 0
    stop_options = False
    while i < len(argv):
        a = argv[i]
        if stop_options:
            args.append(a)
            i += 1
            continue
        if a == "--":
            stop_options = True
            i += 1
            continue
        # optional cluster
        if a.startswith("-") and len(a) >= 2:
            cluster = a[1:]
            if all(c in ("n", "e") for c in cluster):
                for c in cluster:
                    if c == "n":
                        flags["no_newline"] = True
                    elif c == "e":
                        flags["interpret_escapes"] = True
                i += 1
                continue
            else:
                args.append(a)
                i += 1
                continue
        else:
            args.append(a)
            i += 1
    return flags, args

def main():
    argv = sys.argv[1:]
    flags, args = parse_args(argv)

    out = " ".join(args)

    if flags["interpret_escapes"]:
        out = unescape(out)

    end = "" if flags["no_newline"] else "\n"
    sys.stdout.write(out + end)

if __name__ == "__main__":
    main()