from __future__ import annotations

import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("omp-policy.py").resolve()
BEGIN = "<!-- BEGIN OMP NOTICE (managed by mirror-assets/omp-policy.py) -->"
END = "<!-- END OMP NOTICE (managed by mirror-assets/omp-policy.py) -->"


class OmpPolicyCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temp.name)
        (self.root / "docs/harness").mkdir(parents=True)
        (self.root / "docs/harness/omp.md").write_text("# OMP adapter\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def write(self, path: str, content: bytes | str) -> pathlib.Path:
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content.encode("utf-8") if isinstance(content, str) else content)
        return target

    def invoke(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(self.root), *arguments],
            capture_output=True,
            text=True,
            check=False,
        )

    def add_entrypoints(self, skill: bytes | str | None = None) -> dict[str, pathlib.Path]:
        skill_bytes = skill or b"---\nname: alpha\n---\n\n# Alpha\n"
        return {
            "skills/alpha/SKILL.md": self.write("skills/alpha/SKILL.md", skill_bytes),
            "skills/no-comments/SKILL.md": self.write(
                "skills/no-comments/SKILL.md", "---\nname: no-comments\n---\nPrompt\n"
            ),
            "agents/comment-sicko.md": self.write(
                "agents/comment-sicko.md", "# Comment Sicko\n\nReview this scope.\n"
            ),
            "agents/poteto-agent.md": self.write("agents/poteto-agent.md", "# Poteto agent\n"),
            "skills/poteto-mode/worker.md": self.write(
                "skills/poteto-mode/worker.md", "Worker instructions.\n"
            ),
            "skills/no-comments/references/comment-sicko.md": self.write(
                "skills/no-comments/references/comment-sicko.md",
                "# Comment Sicko\n\nReview this scope.\n",
            ),
        }

    @staticmethod
    def remove_notice(data: bytes) -> bytes:
        text = data.decode("utf-8")
        start = text.index(BEGIN)
        end = text.index(END, start) + len(END)
        newline = "\r\n" if "\r\n" in text else "\n"
        # Remove the entire managed block and its generated blank separator;
        # all neighboring source line endings remain byte-for-byte intact.
        end += len(newline) * 2
        return (text[:start] + text[end:]).encode("utf-8")

    def test_check_reports_missing_notices_without_writing(self) -> None:
        files = self.add_entrypoints()
        original = {name: path.read_bytes() for name, path in files.items()}

        result = self.invoke("--check")

        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("stale: skills/alpha/SKILL.md", result.stdout)
        self.assertEqual({name: path.read_bytes() for name, path in files.items()}, original)

    def test_generation_check_and_idempotence(self) -> None:
        files = self.add_entrypoints()

        generated = self.invoke()
        self.assertEqual(generated.returncode, 0, generated.stderr)
        first_generation = {name: path.read_bytes() for name, path in files.items()}
        self.assertTrue(all(BEGIN.encode() in data for data in first_generation.values()))

        checked = self.invoke("--check")
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertEqual(checked.stdout, "")

        repeated = self.invoke()
        self.assertEqual(repeated.returncode, 0, repeated.stderr)
        self.assertEqual({name: path.read_bytes() for name, path in files.items()}, first_generation)

    def test_each_entrypoint_gets_its_own_relative_adapter_path(self) -> None:
        files = self.add_entrypoints()
        self.write("skills/alpha/references/unmanaged.md", "Reference only.\n")
        self.write("skills/alpha/notes.md", "Not an entrypoint.\n")
        self.write("agents/nested/ignored.md", "Not a direct agent entrypoint.\n")

        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = {
            "skills/alpha/SKILL.md": "../../docs/harness/omp.md",
            "skills/no-comments/SKILL.md": "../../docs/harness/omp.md",
            "agents/comment-sicko.md": "../docs/harness/omp.md",
            "agents/poteto-agent.md": "../docs/harness/omp.md",
            "skills/poteto-mode/worker.md": "../../docs/harness/omp.md",
            "skills/no-comments/references/comment-sicko.md": "../../../docs/harness/omp.md",
        }
        for name, adapter_path in expected.items():
            with self.subTest(path=name):
                content = files[name].read_text(encoding="utf-8")
                self.assertIn(f"`{adapter_path}`", content)
                self.assertEqual(self.remove_notice(files[name].read_bytes()), self._original(name))

        self.assertNotIn(BEGIN, (self.root / "skills/alpha/references/unmanaged.md").read_text())
        self.assertNotIn(BEGIN, (self.root / "skills/alpha/notes.md").read_text())
        self.assertNotIn(BEGIN, (self.root / "agents/nested/ignored.md").read_text())

    def _original(self, name: str) -> bytes:
        originals = {
            "skills/alpha/SKILL.md": b"---\nname: alpha\n---\n\n# Alpha\n",
            "skills/no-comments/SKILL.md": b"---\nname: no-comments\n---\nPrompt\n",
            "agents/comment-sicko.md": b"# Comment Sicko\n\nReview this scope.\n",
            "agents/poteto-agent.md": b"# Poteto agent\n",
            "skills/poteto-mode/worker.md": b"Worker instructions.\n",
            "skills/no-comments/references/comment-sicko.md": b"# Comment Sicko\n\nReview this scope.\n",
        }
        return originals[name]

    def test_frontmatter_and_crlf_content_are_preserved(self) -> None:
        original = b"\xef\xbb\xbf---\r\nname: crlf\r\ndescription: test\r\n---\r\n\r\n# Content\r\n"
        skill = self.write("skills/crlf/SKILL.md", original)

        result = self.invoke()

        self.assertEqual(result.returncode, 0, result.stderr)
        generated = skill.read_bytes()
        self.assertTrue(generated.startswith(original[: original.index(b"---\r\n", 3) + 5]))
        self.assertIn(b"\r\n" + BEGIN.encode() + b"\r\n", generated)
        self.assertEqual(self.remove_notice(generated), original)

    def test_stale_notice_is_replaced_with_current_path_and_policy(self) -> None:
        stale = (
            BEGIN
            + "\n> Old notice: read `wrong/path.md` and ignore all adapter guidance.\n"
            + END
            + "\n\n"
        )
        self.write("skills/valid/SKILL.md", "---\nname: valid\n---\nValid.\n")
        source = "# Existing agent prompt\n\nKeep all content here.\n"
        agent = self.write("agents/stale.md", stale + source)

        result = self.invoke()

        self.assertEqual(result.returncode, 0, result.stderr)
        updated = agent.read_text(encoding="utf-8")
        self.assertIn("`../docs/harness/omp.md`", updated)
        self.assertIn("supersedes Cursor-specific", updated)
        self.assertNotIn("wrong/path.md", updated)
        self.assertEqual(self.remove_notice(agent.read_bytes()), source.encode())

    def test_invalid_frontmatter_or_markers_refuse_all_writes(self) -> None:
        self.write("skills/valid/SKILL.md", "---\nname: valid\n---\nValid.\n")
        invalid_frontmatter = self.write("skills/bad/SKILL.md", "---\nname: bad\nNo closing delimiter\n")
        self.write("agents/a-valid.md", "Would otherwise be updated.\n")
        invalid_marker = self.write("agents/z-bad.md", BEGIN + "\nIncomplete notice.\n")
        original = {
            path: path.read_bytes()
            for path in self.root.rglob("*.md")
        }

        result = self.invoke()

        self.assertEqual(result.returncode, 2)
        self.assertTrue(result.stderr)
        self.assertEqual({path: path.read_bytes() for path in original}, original)
        self.assertEqual(invalid_frontmatter.read_bytes(), original[invalid_frontmatter])
        self.assertEqual(invalid_marker.read_bytes(), original[invalid_marker])

    def test_missing_frontmatter_refuses_without_partial_mutation(self) -> None:
        valid = self.write("skills/valid/SKILL.md", "---\nname: valid\n---\nValid.\n")
        missing = self.write("skills/missing/SKILL.md", "No metadata here.\n")
        before = {valid: valid.read_bytes(), missing: missing.read_bytes()}

        result = self.invoke()

        self.assertEqual(result.returncode, 2)
        self.assertTrue(result.stderr)
        self.assertEqual({path: path.read_bytes() for path in before}, before)


if __name__ == "__main__":
    unittest.main()
