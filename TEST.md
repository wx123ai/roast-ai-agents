# Tests

## Run

```sh
python3 -m py_compile main.py
MAKEFUN_OUTPUT_DIR=/tmp/roast-out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/roast-out2 python3 main.py
```

## Checks

1. `py_compile` exits 0.
2. Both runs produce `/tmp/roast-out1/entry.txt` and `/tmp/roast-out2/entry.txt`
   that are byte-identical (`cmp /tmp/roast-out1/entry.txt /tmp/roast-out2/entry.txt`).
3. The entry is one line of UTF-8 text, 141 characters (plus a trailing
   newline, 142 bytes total), within the gate of 1–160 characters, and not
   only whitespace:

```sh
python3 -c "t = open('/tmp/roast-out1/entry.txt', encoding='utf-8').read(); print(len(t.strip()), repr(t.strip()))"
sha256sum /tmp/roast-out1/entry.txt /tmp/roast-out2/entry.txt
```

## Result

- `py_compile`: OK
- Two runs byte-identical: yes
- Entry: 141 characters, one line, one sentence, within 1–160
