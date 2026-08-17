import ast, os, sys

errors = []
files = (
    ["app.py", "config.py"] +
    [os.path.join("modules", f) for f in os.listdir("modules") if f.endswith(".py")]
)
for path in files:
    try:
        with open(path, encoding="utf-8") as fh:
            ast.parse(fh.read())
        print(f"  OK  {path}")
    except SyntaxError as e:
        print(f"  ERR {path}: {e}")
        errors.append(path)

if errors:
    print(f"\n{len(errors)} file(s) have syntax errors!")
    sys.exit(1)
else:
    print("\nAll files OK!")
