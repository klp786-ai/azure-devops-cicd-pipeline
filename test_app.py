import os
import unittest
from unittest import mock

import app


class HealthTest(unittest.TestCase):
    def test_status_is_ok(self):
        self.assertEqual(app.health()["status"], "ok")

    def test_environment_comes_from_variable(self):
        with mock.patch.dict(os.environ, {"APP_ENV": "dev"}):
            self.assertEqual(app.health()["environment"], "dev")


if __name__ == "__main__":
    unittest.main()
