"""jSONion: phone-first, Gen Alpha-readable data interchange."""
import json
import re
import argparse
import sys

LAYER = ". . "
NUMBER = re.compile(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?")
RESERVED = {"sonion", "squad", "fr", "cap", "bro vanished", "yap"}

def escape(s):
    return json.dumps(s, ensure_ascii=True)[1:-1]

def unescape(s):
    return json.loads('"' + s + '"')

def scalar(s):
    if s == "yap":
        return ""
    if s.startswith("yap "):
        return unescape(s[4:])
    if s in ("fr", "cap", "bro vanished"):
        return {"fr": True, "cap": False, "bro vanished": None}[s]
    if NUMBER.fullmatch(s):
        return json.loads(s)
    return s

def dumps(value):
    lines = []
    def emit(v, depth, prefix=""):
        if isinstance(v, dict):
            token = "sonion"
        elif isinstance(v, list):
            token = "squad"
        elif v is None:
            token = "bro vanished"
        elif isinstance(v, bool):
            token = "fr" if v else "cap"
        elif isinstance(v, str):
            plain = (v and v not in RESERVED and not v.startswith("yap ")
                     and not v.startswith(LAYER)
                     and not NUMBER.fullmatch(v) and v.isprintable()
                     and v == v.strip())
            token = v if plain else ("yap " + escape(v) if v else "yap")
        else:
            token = json.dumps(v, allow_nan=False)
        lines.append(LAYER * depth + prefix + token)
        if isinstance(v, dict):
            for k, item in v.items():
                # Escape delimiter, backslashes, and structural leading dots.
                key = escape(k).replace(".", r"\u002e")
                if " is " in key:
                    key = key.replace(" ", r"\u0020")
                emit(item, depth + 1, key + " is ")
        elif isinstance(v, list):
            for item in v:
                emit(item, depth + 1)
    emit(value, 0)
    return "\n".join(lines)

def loads(source):
    rows = []
    for line in source.split("\n"):
        if not line.strip():
            continue
        depth = 0
        while line.startswith(LAYER):
            depth += 1
            line = line[len(LAYER):]
        rows.append((depth, line))
    i = 0
    def parse(depth, token):
        nonlocal i
        if token not in ("sonion", "squad"):
            return scalar(token)
        obj = token == "sonion"
        result = {} if obj else []
        while i < len(rows) and rows[i][0] > depth:
            d, body = rows[i]
            if d != depth + 1:
                raise ValueError("Skill issue: skipped sonion layer")
            i += 1
            if obj:
                key, sep, body = body.partition(" is ")
                if not sep:
                    raise ValueError("Skill issue: missing is")
                key = unescape(key)
                if key in result:
                    raise ValueError("Skill issue: duplicate key")
                result[key] = parse(d, body)
            else:
                result.append(parse(d, body))
        return result
    if not rows or rows[0][0] != 0:
        raise ValueError("Skill issue: missing root")
    i = 1
    result = parse(0, rows[0][1])
    if i != len(rows):
        raise ValueError("Skill issue: unexpected sonion layer")
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("direction", choices=["encode", "decode"])
    args = parser.parse_args()
    source = sys.stdin.read()
    print(dumps(json.loads(source)) if args.direction == "encode"
          else json.dumps(loads(source), indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
