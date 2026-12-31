"""Offline checks for a clean checkout."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
READER = SKILLS / "choi-video-edit/scripts/doc_timeline.py"


class SkillTests(unittest.TestCase):
    def test_relative_links(self):
        for page in [ROOT / "README.md", *SKILLS.rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf8")):
                if "://" not in link:
                    self.assertTrue((page.parent / link).is_file(), (page, link))

    def test_shared_references(self):
        for name in ("choi-video-edit", "choi-code-to-capcut", "edit-recap"):
            skill = SKILLS / name / "SKILL.md"
            links = {(skill.parent / link).resolve() for link in
                     re.findall(r"\]\(([^)]+)\)", skill.read_text(encoding="utf8"))}
            for shared in ("references/antigravity.md", "references/delegation.md",
                           "references/edit-session.md", "scripts/doc_timeline.py"):
                self.assertIn(SKILLS / "choi-video-edit" / shared, links)

    def test_reader(self):
        data = {
            "width": 1080, "height": 1920, "fps": "30000/1001", "frames": 60,
            "audioEdits": {}, "draftID": "test",
            "assets": {"pic": {"kind": "image"}, "music": {"kind": "audio"}},
            "clips": [{"id": "a", "asset": "pic", "start": 0, "end": 30},
                      {"id": "b", "asset": "pic", "start": 30, "end": 60},
                      {"id": "c", "asset": "music", "start": 0, "end": 60}],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "timeline.json"
            source = json.dumps(data).encode()
            path.write_bytes(source)
            cmd = [sys.executable, str(READER), str(path), "--giay", "1.001", "2"]
            visual = json.loads(subprocess.check_output(cmd))
            audio = json.loads(subprocess.check_output(cmd + ["--audio"]))
            self.assertEqual([v["id"] for v in visual["visual_rows"]], ["b"])
            self.assertEqual([v["id"] for v in audio["audio_rows"]], ["c"])
            self.assertEqual(path.read_bytes(), source)
            path.write_bytes(b"{}")
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 2)
