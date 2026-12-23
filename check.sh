#!/bin/sh
# Checks what the article says. No agent runs here: the sessions are those of strict-go-experiments, and reading/sessions.csv is what was taken from them.
set -e
cd "$(dirname "$0")"
for c in python3 node go; do command -v $c >/dev/null 2>&1 || { echo "$c not found" >&2; exit 1; }; done
t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
python3 reading/article.py | diff -u reading/expected.txt - && echo "ok: the numbers of the sessions"
[ "$(node wall/convention.mjs)" = "-5" ] && echo "ok: with an underscore, the stock ends at -5"
if node wall/private.mjs > "$t/out" 2>&1; then echo "private.mjs ran" >&2; exit 1; fi
grep -q "SyntaxError: Private field '#units' must be declared in an enclosing class" "$t/out" && echo "ok: with #, the same line is not even a program"
cd representation
go build -o "$t/list" . && go build -tags table -o "$t/table" .
"$t/list" > "$t/a" 2> "$t/a.time"; "$t/table" > "$t/b" 2> "$t/b.time"
cmp "$t/a" "$t/b" && echo "ok: the same main.go gives the same with a list ($(cat "$t/a.time")) and with a map ($(cat "$t/b.time"))"
go build -a -o "$t/inline" -tags table -gcflags=-m . 2>&1 | grep -q "inlining call to stock.(\*Stock).Of" && echo "ok: the compiler puts the call inside the one who calls"
