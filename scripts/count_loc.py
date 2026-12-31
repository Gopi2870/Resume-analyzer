from pathlib import Path

TARGET_LOC = 50_000
EXCLUDED_DIRS = {
    "node_modules", ".venv", "venv", "dist", "build", "__pycache__",
    ".git", ".pytest_cache", "uploads", "logs",
}
EXCLUDED_FILES = {"package-lock.json", "tsconfig.tsbuildinfo"}
SOURCE_EXTS = {
    ".py", ".ts", ".tsx", ".js", ".jsx", ".css", ".html",
    ".sql", ".yml", ".yaml", ".ps1", ".sh", ".conf",
}


def count_non_blank_lines(path: Path) -> int:
    try:
        with path.open("r", encoding="utf-8", errors="ignore") as f:
            return sum(1 for line in f if line.strip())
    except OSError:
        return 0


def categorize(rel: Path) -> str:
    parts = rel.parts
    if not parts:
        return "other"
    if "tests" in parts:
        return "tests"
    if parts[0] == "backend":
        if "ai" in parts:
            return "ai_nlp"
        return "backend"
    if parts[0] == "frontend":
        return "frontend"
    if parts[0] == "database":
        return "database"
    if parts[0] in ("infrastructure", ".github", "scripts"):
        return "infrastructure"
    return "other"


def main() -> None:
    root = Path(".").resolve()
    totals: dict[str, int] = {
        "backend": 0,
        "frontend": 0,
        "ai_nlp": 0,
        "database": 0,
        "tests": 0,
        "infrastructure": 0,
        "other": 0,
    }

    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in EXCLUDED_DIRS for part in path.parts):
            continue
        if path.name in EXCLUDED_FILES or path.suffix.lower() not in SOURCE_EXTS:
            continue
        rel = path.relative_to(root)
        cat = categorize(rel)
        totals[cat] += count_non_blank_lines(path)

    grand_total = sum(totals.values())
    remaining = max(0, TARGET_LOC - grand_total)
    pct = round((grand_total / TARGET_LOC) * 100, 2)

    print("=== AI Resume Analyzer LOC Report ===")
    for k, v in totals.items():
        print(f"  {k:<16}: {v:,}")
    print(f"  {'TOTAL':<16}: {grand_total:,} / {TARGET_LOC:,} ({pct}%)")
    print(f"  {'REMAINING':<16}: {remaining:,}")


if __name__ == "__main__":
    main()
