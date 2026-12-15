# jSONion

**A new spec for Gen Alpha-readable data.**

Phone-first data interchange. No mandatory braces, brackets, quotes, commas or tabs. Just layers of sonion.

```text
sonion
. . title is Chemistry homework
. . aura is 9000
. . completed is cap
. . grade is bro vanished
. . dependencies is squad
. . . . Alula
. . . . Calamus
. . literal is yap 42
```

## Syntax

| Type | Representation |
| --- | --- |
| Object | sonion |
| Array | squad |
| String | Plain text |
| Forced string | yap followed by text |
| Empty string | yap |
| Number | JSON number syntax |
| True | fr |
| False | cap |
| Null | bro vanished |

Each nesting level is exactly period-space-period-space. Object entries use the delimiter ` is `. Array entries have no key. Containers end when the nesting level decreases. Empty containers have no children.

Use `yap` to distinguish strings from reserved words and numbers. Forced strings and keys use JSON-style escapes without surrounding quotes. The encoder escapes ambiguous key delimiters and dots.

## Usage

Python 3, standard library only.

```sh
python jsonion.py encode < data.json > data.sonion
python jsonion.py decode < data.sonion > data.json
```

```python
import jsonion

data = {"cooked": False, "aura": 9000}
assert jsonion.loads(jsonion.dumps(data)) == data
```

## Blackbaud example

[blackbaud-spec.sonion](blackbaud-spec.sonion) represents the synthetic [Corvus context fixture](https://github.com/hawk-2/Corvus/blob/main/fixtures/context.json), source blob `bb41d4430d623f7414ea28596819677f35c45a9c`. It is mock data, not an official Blackbaud specification or live student data.

```sh
python jsonion.py decode < blackbaud-spec.sonion
```

## Status

Experimental reference codec. Not a hardened parser; recursion depth, resource limits and strict malformed-input validation are not guaranteed.
