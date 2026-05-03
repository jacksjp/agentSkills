import importlib.util
import io
import sys
import tempfile
import types
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


MODULE_PATH = Path(__file__).resolve().parents[1] / "html_to_pdf.py"
SPEC = importlib.util.spec_from_file_location("invoice_html_to_pdf", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class HtmlToPdfTests(unittest.TestCase):
    def test_find_chromium_returns_first_existing_candidate(self) -> None:
        first_candidate = MODULE._CHROME_CANDIDATES[0]

        with patch.object(
            MODULE.Path,
            "exists",
            autospec=True,
            side_effect=lambda path_obj: str(path_obj) == first_candidate,
        ), patch.object(MODULE.shutil, "which") as which_mock:
            browser = MODULE._find_chromium()

        self.assertEqual(browser, first_candidate)
        which_mock.assert_not_called()

    def test_find_chromium_falls_back_to_path_lookup(self) -> None:
        with patch.object(
            MODULE.Path,
            "exists",
            autospec=True,
            return_value=False,
        ), patch.object(
            MODULE.shutil,
            "which",
            side_effect=[None, "chromium-binary", None],
        ) as which_mock:
            browser = MODULE._find_chromium()

        self.assertEqual(browser, "chromium-binary")
        self.assertEqual(which_mock.call_count, 2)

    def test_html_to_pdf_weasyprint_writes_pdf(self) -> None:
        html_ctor = unittest.mock.MagicMock()
        html_instance = unittest.mock.MagicMock()
        html_ctor.return_value = html_instance
        fake_weasyprint = types.SimpleNamespace(HTML=html_ctor)

        with patch.dict(sys.modules, {"weasyprint": fake_weasyprint}):
            MODULE._html_to_pdf_weasyprint(Path("input.html"), Path("out.pdf"))

        html_ctor.assert_called_once_with(filename="input.html")
        html_instance.write_pdf.assert_called_once_with("out.pdf")

    def test_html_to_pdf_chrome_raises_without_browser(self) -> None:
        with patch.object(MODULE, "_find_chromium", return_value=None):
            with self.assertRaises(RuntimeError):
                MODULE._html_to_pdf_chrome(Path("input.html"), Path("out.pdf"))

    def test_html_to_pdf_chrome_invokes_subprocess(self) -> None:
        html_path = Path("input.html")
        pdf_path = Path("out.pdf")

        with patch.object(
            MODULE,
            "_find_chromium",
            return_value=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        ), patch.object(MODULE.subprocess, "run") as run_mock:
            MODULE._html_to_pdf_chrome(html_path, pdf_path)

        run_args = run_mock.call_args.args[0]
        self.assertIn("--headless=new", run_args)
        self.assertIn(f"--print-to-pdf={pdf_path}", run_args)
        self.assertIn(html_path.resolve().as_uri(), run_args)
        self.assertTrue(run_mock.call_args.kwargs["check"])
        self.assertTrue(run_mock.call_args.kwargs["capture_output"])

    def test_html_to_pdf_prefers_weasyprint(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            html_path = Path(tmp_dir) / "invoice.html"
            pdf_path = Path(tmp_dir) / "out" / "invoice.pdf"
            html_path.write_text("<html></html>", encoding="utf-8")

            with patch.object(MODULE, "_html_to_pdf_weasyprint") as weasy_mock, patch.object(
                MODULE,
                "_html_to_pdf_chrome",
            ) as chrome_mock, io.StringIO() as stdout, redirect_stdout(stdout):
                MODULE.html_to_pdf(html_path, pdf_path)
                output = stdout.getvalue()

            self.assertTrue(pdf_path.parent.exists())

        weasy_mock.assert_called_once_with(html_path, pdf_path)
        chrome_mock.assert_not_called()
        self.assertIn("PDF saved:", output)

    def test_html_to_pdf_falls_back_to_chrome(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            html_path = Path(tmp_dir) / "invoice.html"
            pdf_path = Path(tmp_dir) / "out" / "invoice.pdf"
            html_path.write_text("<html></html>", encoding="utf-8")

            with patch.object(
                MODULE,
                "_html_to_pdf_weasyprint",
                side_effect=Exception("weasyprint failed"),
            ), patch.object(MODULE, "_html_to_pdf_chrome") as chrome_mock, io.StringIO() as stdout, redirect_stdout(stdout):
                MODULE.html_to_pdf(html_path, pdf_path)
                output = stdout.getvalue()

        chrome_mock.assert_called_once_with(html_path, pdf_path)
        self.assertIn("PDF saved:", output)

    def test_main_parses_args_and_calls_converter(self) -> None:
        with patch.object(MODULE, "html_to_pdf") as convert_mock, patch.object(
            sys,
            "argv",
            ["html_to_pdf.py", "invoice.html", "invoice.pdf"],
        ):
            MODULE.main()

        call_args = convert_mock.call_args.args
        self.assertEqual(call_args[0], Path("invoice.html"))
        self.assertEqual(call_args[1], Path("invoice.pdf"))


if __name__ == "__main__":
    unittest.main()
