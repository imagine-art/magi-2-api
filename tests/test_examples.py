"""Runs examples/python.py, curl.sh and node.mjs against a local mock API.

python -m unittest discover -s tests
The Node tests are skipped unless the SDK is installed: npm i --no-save @imagineartofficial/sdk
"""
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from mock_api import MockAPI

ROOT = Path(__file__).resolve().parent.parent
PENDING = (200, {"status": "success", "data": {"status": "processing"}})


class ExampleTests:
    command = []

    def setUp(self):
        self.api = MockAPI()
        self.addCleanup(self.api.close)

    def run_example(self, *args, timeout="20"):
        env = dict(os.environ, IMAGINE_API_KEY="test-key", IMAGINE_BASE_URL=self.api.url,
                   MAGI_TIMEOUT=timeout, MAGI_POLL_INTERVAL="1", NO_PROXY="127.0.0.1", no_proxy="127.0.0.1")
        return subprocess.run([*self.command, *args], cwd=ROOT, env=env, capture_output=True, text=True, timeout=90)

    def test_makes_a_frame_then_animates_it(self):
        result = self.run_example()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("/files/video-1", result.stdout)
        self.assertIn("video generation id: video-1", result.stderr)
        image, video = self.api.posts()
        self.assertEqual(video[2]["input"]["image_url"], f"{self.api.url}/files/image-1")
        self.assertEqual(video[3], "Bearer test-key")


class PollingTests(ExampleTests):
    """Behaviour the Python and curl examples implement themselves (the SDK covers Node)."""

    def test_retries_transient_status_errors(self):
        self.api.status = [(503, {}), (429, {}), (200, b"not json"), PENDING]
        result = self.run_example()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_gives_up_after_the_timeout_and_says_where_the_job_is(self):
        self.api.status = [PENDING] * 50
        result = self.run_example(timeout="2")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("/generations/image-1/status", result.stderr)
        self.assertEqual(len(self.api.posts()), 1)

    def test_shows_the_api_error_and_does_not_resend(self):
        self.api.post = [(402, {"message": "out of credits"})]
        result = self.run_example()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("HTTP 402: out of credits", result.stderr)
        self.assertEqual(len(self.api.posts()), 1)

    def test_does_not_resend_a_post_after_a_server_error(self):
        self.api.post = [(500, {})]
        result = self.run_example()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(len(self.api.posts()), 1)

    def test_resends_a_rate_limited_post(self):
        self.api.post = [(429, {})]
        result = self.run_example()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(self.api.posts()), 3)

    def test_failed_generation_exits_with_an_error(self):
        self.api.status = [(200, {"status": "success", "data": {"status": "failed"}})]
        result = self.run_example()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("generation image-1 failed", result.stderr)


class PythonTests(PollingTests, unittest.TestCase):
    command = [sys.executable, "examples/python.py"]


@unittest.skipUnless(shutil.which("bash") and shutil.which("jq") and shutil.which("curl"), "needs bash, curl, jq")
class CurlTests(PollingTests, unittest.TestCase):
    command = ["bash", "examples/curl.sh"]


@unittest.skipUnless(shutil.which("node") and (ROOT / "node_modules/@imagineartofficial/sdk").is_dir(),
                     "needs node and @imagineartofficial/sdk")
class NodeTests(ExampleTests, unittest.TestCase):
    command = ["node", "examples/node.mjs"]


if __name__ == "__main__":
    unittest.main()
