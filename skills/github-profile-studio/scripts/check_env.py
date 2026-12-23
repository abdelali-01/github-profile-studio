"""Reports what this machine is missing. Installs nothing."""
import importlib, shutil, sys

NEED = {"fontTools": "fonttools", "uharfbuzz": "uharfbuzz", "PIL": "pillow", "markdown_it": "markdown-it-py", "playwright": "playwright"}


def main():
    missing = []
    for mod, pkg in NEED.items():
        try:
            importlib.import_module(mod)
        except ImportError:
            missing.append(pkg)
    print("python", sys.version.split()[0], "ok" if sys.version_info >= (3, 9) else "TOO OLD, needs 3.9+")
    print("git", "ok" if shutil.which("git") else "MISSING")
    if missing:
        print(f'packages MISSING. Install with:\n  "{sys.executable}" -m pip install {" ".join(missing)}')
    else:
        print("packages ok")
    if "playwright" not in missing:
        from playwright.sync_api import sync_playwright
        try:
            with sync_playwright() as p:
                p.chromium.launch().close()
            print("browser ok")
        except Exception:
            print(f'browser MISSING. Install with:\n  "{sys.executable}" -m playwright install chromium')
            missing.append("chromium")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
