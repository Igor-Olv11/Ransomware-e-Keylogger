import json
import tempfile
import unittest
from pathlib import Path

from ransomware.encrypt import create_simulation_report
from ransomware.decrypt import simulate_recovery
from keylogger.keylogger import write_demo_log
from keylogger.email_sender import create_local_email_draft


class RansomwareSimulationTests(unittest.TestCase):
    def test_encrypt_simulation_reports_files_without_modifying_them(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            fixtures = root / "fixtures"
            fixtures.mkdir()
            sample = fixtures / "sample.txt"
            sample.write_text("conteudo original", encoding="utf-8")
            report = root / "report.json"

            result = create_simulation_report(fixtures, report)

            self.assertEqual(result["files_observed"], ["sample.txt"])
            self.assertFalse(result["originals_modified"])
            self.assertEqual(sample.read_text(encoding="utf-8"), "conteudo original")
            self.assertEqual(json.loads(report.read_text(encoding="utf-8")), result)

    def test_recovery_simulation_reports_originals_already_intact(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            report = root / "report.json"
            report.write_text(
                json.dumps({"files_observed": ["sample.txt"], "originals_modified": False}),
                encoding="utf-8",
            )

            result = simulate_recovery(report)

            self.assertEqual(result["status"], "originals_intact")
            self.assertEqual(result["files"], ["sample.txt"])


class KeyloggerSimulationTests(unittest.TestCase):
    def test_demo_log_is_fixed_and_does_not_capture_keyboard_input(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "keylog_demo.txt"

            result = write_demo_log(output)

            self.assertEqual(result, output)
            self.assertIn("simulação", output.read_text(encoding="utf-8").lower())
            self.assertIn("nenhuma tecla foi capturada", output.read_text(encoding="utf-8").lower())

    def test_email_is_saved_as_local_draft_without_sending(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "draft.eml"

            result = create_local_email_draft(output)

            self.assertEqual(result, output)
            body = output.read_text(encoding="utf-8").lower()
            self.assertIn("simulação local", body)
            self.assertIn("não foi enviado", body)


if __name__ == "__main__":
    unittest.main()
