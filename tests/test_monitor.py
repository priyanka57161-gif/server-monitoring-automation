import unittest
import os
import json
import tempfile

from monitoring.monitor import get_server_health, save_report


class TestServerMonitoring(unittest.TestCase):

    def test_server_health_returns_data(self):
        health = get_server_health()

        self.assertIsInstance(health, dict)
        self.assertIn("hostname", health)
        self.assertIn("operating_system", health)
        self.assertIn("disk_usage_percent", health)

    def test_hostname_is_not_empty(self):
        health = get_server_health()

        self.assertTrue(health["hostname"])

    def test_disk_usage_is_valid(self):
        health = get_server_health()

        self.assertGreaterEqual(health["disk_usage_percent"], 0)
        self.assertLessEqual(health["disk_usage_percent"], 100)

    def test_report_is_saved(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            original_directory = os.getcwd()

            try:
                os.chdir(temp_dir)
                health = get_server_health()
                save_report(health)

                report_path = os.path.join(
                    "reports", "server_health_report.json"
                )

                self.assertTrue(os.path.exists(report_path))

                with open(report_path, "r") as file:
                    report = json.load(file)

                self.assertIn("hostname", report)

            finally:
                os.chdir(original_directory)


if __name__ == "__main__":
    unittest.main()
  
