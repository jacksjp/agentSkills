from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

_CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def _find_chromium() -> str | None:
    for path in _CHROME_CANDIDATES:
        if Path(path).exists():
            return path
    return shutil.which("chrome") or shutil.which("chromium") or shutil.which("msedge")


def _html_to_pdf_weasyprint(html_path: Path, pdf_path: Path) -> None:
    from weasyprint import HTML  # noqa: PLC0415
    HTML(filename=str(html_path)).write_pdf(str(pdf_path))


def _html_to_pdf_chrome(html_path: Path, pdf_path: Path) -> None:
    chrome = _find_chromium()
    if not chrome:
        raise RuntimeError("No Chromium-based browser found for PDF generation.")
    subprocess.run(
        [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--print-to-pdf={pdf_path}",
            "--print-to-pdf-no-header",
            html_path.resolve().as_uri(),
        ],
        check=True,
        capture_output=True,
    )


def html_to_pdf(html_path: Path, pdf_path: Path) -> None:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        _html_to_pdf_weasyprint(html_path, pdf_path)
    except Exception:  # noqa: BLE001
        _html_to_pdf_chrome(html_path, pdf_path)
    print(f"PDF saved: {pdf_path}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("html_path")
    parser.add_argument("pdf_path")
    args = parser.parse_args()
    html_to_pdf(Path(args.html_path), Path(args.pdf_path))


if __name__ == "__main__":
    main()
