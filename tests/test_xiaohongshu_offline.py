"""Exercise manual handoff and local evidence without contacting a platform."""
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1] / "skills" / "xiaohongshu-video"


def module(name):
    spec = importlib.util.spec_from_file_location(name, SKILL / "scripts" / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


init = module("init_delivery")
validator = module("validate_delivery")
feedback = module("feedback")
scan = module("scan_visual_qc")


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def write(file, data):
    file.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


class HandoffTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name).resolve()
        script = base / "script.md"
        script.write_text("一段虚构旁白。", encoding="utf-8")
        self.args = init.argparse.Namespace(output_root=base, slug="sample", title="试片",
                                            fps=60, audio_mode="narrated", script=script)
        self.root = init.create_delivery(self.args)
        self.folder = self.root / "小红书"
        self.manifest = json.loads((self.root / "delivery.json").read_text())
        self.record = self.folder / "publication-package.json"
        self.handoff = json.loads(self.record.read_text())
        self.form = self.root / "review" / "creative-review.json"
        self.review = json.loads(self.form.read_text())
        self.video = self.root / self.handoff["video_path"]
        self.video.write_bytes(b"fictional media")
        self.media = {"path": self.handoff["video_path"], "sha256": digest(self.video),
                      "measurements": {"video": {"duration_seconds": 120}}}
        self.cover = self.folder / "cover.ppm"
        self.cover.write_bytes(b"P6\n1 1\n255\n\x88\x22\x33")
        self.copy = self.root / self.handoff["copy_file"]
        self.copy.write_text("示例文案", encoding="utf-8")

    def prepare(self):
        self.handoff.update(status="READY_FOR_MANUAL_PUBLICATION", prepared=True,
                            cover_path=self.cover.name, cover_sha256=digest(self.cover),
                            video_sha256=digest(self.video), video_size_bytes=self.video.stat().st_size,
                            copy_sha256=digest(self.copy))
        write(self.record, self.handoff)

    def validate(self):
        # Do not spawn a browser or require a platform, credentials, or codecs.
        with patch.object(validator.subprocess, "run", return_value=subprocess.CompletedProcess(
                [], 0, stdout=b"RGB")) as run:
            result = validator.validate_package(self.root, self.manifest, self.media)
        for call in run.call_args_list:
            command = call.args[0]
            self.assertEqual(command[0], "ffmpeg")
            self.assertEqual(command[command.index("-protocol_whitelist") + 1], "pipe")
        return result

    def check_review(self):
        write(self.form, self.review)
        return validator.validate_creative_review(
            self.root, self.manifest, self.media, {"cover_sha256": digest(self.cover)})

    def finish_review(self):
        for name in ("opening", "thumbnail", "narration", "memory", "series"):
            self.review[name].update(decision="reviewed", evidence="Synthetic observation " + name)
        self.review["narration"].update(spoken_characters=90, active_seconds=30)
        self.review.update(video_sha256=digest(self.video), cover_sha256=digest(self.cover))

    def test_init_is_pending_and_never_certifies_publication(self):
        self.assertEqual(self.handoff["account_access"], "none")
        self.assertFalse(self.handoff["prepared"])
        self.assertEqual(self.validate()["status"], "FAIL")
        self.assertEqual(self.check_review()["status"], "INCOMPLETE")
        self.prepare()
        self.assertEqual(self.validate()["status"], "PASS")
        self.assertNotIn("publication_verified", self.handoff)
        self.assertTrue((self.folder / "manual-publish.md").stat().st_size)

    def test_no_xhs_handoff_for_other_platform(self):
        self.args.slug = "other"
        self.args.platforms = ["bilibili"]
        root = init.create_delivery(self.args)
        self.assertFalse((root / "小红书").exists())
        self.assertFalse((root / "review" / self.form.name).exists())

    def test_refuse_account_access_or_automation(self):
        self.prepare()
        for change in ({"account_access": "read_only"}, {"publication_mode": "automatic"},
                       {"planned_publisher": "agent"}, {"account_access": None}):
            with self.subTest(change=change):
                write(self.record, {**self.handoff, **change})
                self.assertEqual(self.validate()["status"], "FAIL")
        for change in ({"scheduled": True}, {"submission_attempted": True},
                       {"final_action_actor": "agent"}, {"publication_verified": True}):
            write(self.record, {**self.handoff, **change})
            self.assertTrue(self.validate()["status_conflicts"])

    def test_stale_copy_and_cover_escape(self):
        self.prepare()
        self.copy.write_text("changed")
        self.assertEqual(self.validate()["status"], "FAIL")
        outside = self.root.parent / "outside"
        outside.write_bytes(self.cover.read_bytes())
        self.cover.unlink()
        self.cover.symlink_to(outside)
        self.assertIn("publication_package", str(self.validate()["failures"]))

    def test_historical_rejection_is_preserved(self):
        data = {"input_file": {"path": self.media["path"], "bytes": self.video.stat().st_size,
                               "sha256": digest(self.video), "duration_seconds": 120},
                "submission_attempted": True, "submission_status": "PLATFORM_REJECTED"}
        write(self.record, data)
        self.assertEqual(self.validate()["status"], "FAIL")
        self.manifest = {}
        self.assertEqual(self.validate()["status"], "LEGACY_VIDEO_ONLY")
        self.assertEqual(json.loads(self.record.read_text()), data)
        self.media["sha256"] = "0" * 64
        self.assertEqual(self.validate()["status"], "FAIL")

    def test_review_binds_both_files_and_all_five_observations(self):
        self.finish_review()
        result = self.check_review()
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["spoken_characters_per_active_second"], 3)
        for key in ("opening", "thumbnail", "narration", "memory", "series"):
            self.review[key]["decision"] = "revise"
            self.assertEqual(self.check_review()["status"], "INCOMPLETE")
            self.review[key]["decision"] = "reviewed"
        for key in ("video_sha256", "cover_sha256"):
            self.review[key] = "0" * 64
            self.assertEqual(self.check_review()["status"], "INCOMPLETE")
            self.finish_review()

    def test_exemptions_and_unmeasured_narration(self):
        self.finish_review()
        self.review["narration"]["active_seconds"] = 0
        self.assertEqual(self.check_review()["status"], "INCOMPLETE")
        self.review["narration"]["decision"] = "not_applicable"
        self.review["series"]["decision"] = "not_applicable"
        self.assertEqual(self.check_review()["status"], "INCOMPLETE")
        self.manifest["audio"]["mode"] = "silent"
        self.assertEqual(self.check_review()["status"], "COMPLETE")
        self.review["series"]["evidence"] = " "
        self.assertEqual(self.check_review()["status"], "INCOMPLETE")


class OfflineMetricsTests(unittest.TestCase):
    def test_measured_denominators_only(self):
        rows = [
            dict(id="a", variant="v", hours=2, plays=10, completed=4, saves=2,
                 impressions=40, cover_clicks=5, avg_watch_seconds=3),
            dict(id="b", variant="v", hours=2, plays=30, completed=6, avg_watch_seconds=5),
            dict(id="a", variant="v", hours=24, plays=100),
            dict(id="c", variant="w", hours=2, plays=0, saves=0),
        ]
        first, empty, day = feedback.summarize(rows)
        self.assertEqual(first["completed"]["per_play"], .25)
        self.assertEqual(first["saves"]["per_play"], .2)
        self.assertEqual(first["avg_watch_seconds"]["per_play"], 4.5)
        self.assertEqual(first["cover_clicks"]["per_impression"], .125)
        self.assertIsNone(empty["saves"]["per_play"])
        self.assertIsNone(day["completed"]["per_play"])

    def test_invalid_or_duplicate_input(self):
        row = dict(id="a", variant="v", hours=2, plays=10)
        for change in ({"plays": True}, {"completed": 11}, {"hours": 0}, {"saves": -1},
                       {"cover_clicks": 5}, {"avg_watch_seconds": float("nan")}):
            with self.assertRaises(ValueError):
                feedback.summarize([{**row, **change}])
        with self.assertRaises(ValueError):
            feedback.summarize([row, {**row, "variant": "different"}])
        with self.assertRaises(ValueError):
            feedback.read_rows(Path("https://example.invalid/input.csv"))

    def test_csv_json_cli_match_with_missing_fields(self):
        with tempfile.TemporaryDirectory() as folder:
            row = dict(id="a", variant="v", hours=2.5, plays=10, completed=None, shares=1)
            data = Path(folder) / "metrics.json"
            write(data, [row])
            with data.with_suffix(".csv").open("w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(row))
                writer.writeheader()
                writer.writerow(row)
            for file in (data, data.with_suffix(".csv")):
                run = subprocess.run([sys.executable, "-B", feedback.__file__, str(file)],
                                     capture_output=True, check=True, text=True)
                self.assertEqual(json.loads(run.stdout), feedback.summarize([row]))


@unittest.skipUnless(scan.np is not None and scan.Image and shutil.which("ffmpeg")
                     and shutil.which("ffprobe"), "media tools required")
class FlashTests(unittest.TestCase):
    def test_short_excursions_and_permanent_cut(self):
        # Real encoded frames. A 2-frame and a 3-frame flash followed by a cut.
        levels = [0] * 4 + [255] * 2 + [0] * 5 + [255] * 3 + [0] * 5 + [255] * 5
        with tempfile.TemporaryDirectory() as temp:
            video = Path(temp) / "flashes.mkv"
            target = Path(temp) / "scan"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "gray",
                            "-s", "96x96", "-i", "pipe:0", "-c:v", "ffv1", str(video)],
                           input=b"".join(bytes([level]) * (96 * 96) for level in levels), check=True)
            run = subprocess.run([sys.executable, "-B", scan.__file__, "--media", str(video),
                            "--output-dir", str(target), "--width", "96", "--expected-frames",
                            str(len(levels))], capture_output=True, text=True)
            self.assertEqual(run.returncode, 3, run.stderr)  # complete, with flags
            self.assertEqual(json.loads(run.stdout)["flagged_frames"], 5)
            with (target / "metrics.csv").open() as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), len(levels))
            flagged = [(i, int(row["short_return_frames"])) for i, row in enumerate(rows)
                       if int(row["short_return_frames"])]
            self.assertEqual(flagged, [(4, 2), (5, 2), (11, 3), (12, 3), (13, 3)])
