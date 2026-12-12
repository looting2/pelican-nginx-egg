"""The app images (yolks/): Debian 13 bases, run as "container", and a startup that fills {{VARIABLES}} like Pelican's."""
import os
import pathlib
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class YolkImages(unittest.TestCase):
    def test_dockerfiles_use_debian_13_and_the_container_user(self):
        for d in ("python", "nodejs"):
            text = (ROOT / "yolks" / d / "Dockerfile").read_text()
            self.assertIn("trixie", text.split("FROM", 1)[1].splitlines()[0])
            self.assertIn("apt-get upgrade", text)
            self.assertIn("USER container", text)
            self.assertIn("/entrypoint.sh", text)
            self.assertIn("iputils-ping", text)  # the hub's ping monitors run ping

    def test_entrypoint_fills_variables_and_runs_the_command(self):
        with tempfile.TemporaryDirectory() as home:
            env = dict(os.environ, HOME=home, STARTUP='echo "hello {{WHO}}" && echo second', WHO="pelican")
            out = subprocess.run(["bash", str(ROOT / "yolks" / "entrypoint.sh")], env=env, capture_output=True, text=True, timeout=30)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertIn("hello pelican", out.stdout)
            self.assertIn("second", out.stdout)
            self.assertIn(':/home/container$ echo "hello ${WHO}"', out.stdout)

    def test_workflow_publishes_test_tags_off_main(self):
        text = (ROOT / ".github" / "workflows" / "yolks.yml").read_text()
        self.assertIn("ghcr.io/looting2/yolks:", text)
        self.assertIn("'-test'", text)


if __name__ == "__main__":
    unittest.main()
