#!/usr/bin/env bash
set -e

cd "$(git rev-parse --show-toplevel)"
HOOK="$(git rev-parse --git-path hooks/pre-commit)"
mkdir -p "$(dirname "$HOOK")"

cat > "$HOOK" <<'HOOKEOF'
#!/usr/bin/env bash
set -e

cd "$(git rev-parse --show-toplevel)"

echo "=== Quality Gate ==="

echo "Checking Ruff lint..."
python -m ruff check .

echo "Checking formatting..."
python -m ruff format --check .

echo "Running tests..."
python -m pytest -q

echo "Quality Gate passed!"
HOOKEOF

chmod +x "$HOOK"

echo "Pre-commit hook installed!"
