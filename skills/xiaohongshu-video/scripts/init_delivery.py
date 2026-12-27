#!/usr/bin/env python3
"""Create a fresh, editable Xiaohongshu-first video delivery workspace."""

from __future__ import annotations

import argparse
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
import math
import os
from pathlib import Path, PureWindowsPath
import sys
import unicodedata


FPS_CHOICES = (24, 25, 30, 50, 60)
AUDIO_MODES = ("narrated", "provided", "silent")
PLATFORMS = ("bilibili", "xiaohongshu")
DEFAULT_PLATFORMS = ("xiaohongshu",)
PLATFORM_DETAILS = {
    "bilibili": ("B站", 3840, 2160, "bilibili", "4k"),
    "xiaohongshu": ("小红书", 2160, 3840, "xiaohongshu", "portrait"),
}
DEFAULT_DURATION_SECONDS = 120
PCM_SAMPLE_RATE = 48_000


class InputError(ValueError):
    """A user-provided argument or source file is invalid."""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize a fresh 小红书 delivery folder by default."
    )
    parser.add_argument("--output-root", required=True, type=Path)
    parser.add_argument("--slug", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--script", required=True, type=Path)
    parser.add_argument("--fps", type=int, choices=FPS_CHOICES, default=60)
    parser.add_argument(
        "--duration-seconds", type=float, default=DEFAULT_DURATION_SECONDS,
        help="target duration in seconds (default: 120)",
    )
    parser.add_argument(
        "--audio-mode", choices=AUDIO_MODES, default="narrated"
    )
    parser.add_argument(
        "--platforms", nargs="+", choices=PLATFORMS, default=list(DEFAULT_PLATFORMS),
        help="target platform editions (default: xiaohongshu)",
    )
    return parser.parse_args()


def validate_slug(slug: str) -> None:
    if not slug or slug in {".", ".."}:
        raise InputError("--slug must be one non-empty directory name.")
    if "/" in slug or "\\" in slug:
        raise InputError("--slug must not contain a slash or backslash.")
    if PureWindowsPath(slug).drive or PureWindowsPath(slug).root:
        raise InputError("--slug must not be an absolute path or drive-qualified name.")
    if any(unicodedata.category(char) in {"Cc", "Cf"} for char in slug):
        raise InputError("--slug must not contain control or format characters.")


def read_script(path: Path) -> bytes:
    try:
        source_bytes = path.expanduser().read_bytes()
    except OSError as exc:
        raise InputError(f"Cannot read --script {path}: {exc}") from None
    if not source_bytes:
        raise InputError("--script must be a non-empty UTF-8 file.")
    try:
        source_text = source_bytes.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise InputError(f"--script is not valid UTF-8: {exc}") from None
    if not source_text.strip():
        raise InputError("--script must contain non-whitespace text.")
    return source_bytes


def target_duration(value: object, fps: int) -> tuple[Fraction, int]:
    """Validate T against the video-frame and PCM sample grids."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise InputError("--duration-seconds must be a finite positive number.")
    if (isinstance(value, float) and not math.isfinite(value)) or value <= 0:
        raise InputError("--duration-seconds must be a finite positive number.")
    try:
        duration = Fraction(str(value))
    except (ValueError, ZeroDivisionError):
        raise InputError("--duration-seconds must be a finite positive number.") from None
    frame_count = duration * fps
    sample_count = duration * PCM_SAMPLE_RATE
    if frame_count.denominator != 1:
        raise InputError("duration_seconds times --fps must be an integer frame count.")
    if sample_count.denominator != 1:
        raise InputError("duration_seconds times 48000 must be an integer PCM sample count.")
    return duration, int(frame_count)


def duration_value(duration: Fraction) -> int | float:
    if duration.denominator == 1:
        return duration.numerator
    return float(duration)


def duration_label(value: int | float) -> str:
    """Return a compact decimal label for output filenames."""
    label = format(Decimal(str(value)), "f")
    if "." in label:
        label = label.rstrip("0").rstrip(".")
    return label


def validate_platforms(value: object) -> tuple[str, ...]:
    if not isinstance(value, (list, tuple)) or not value:
        raise InputError("--platforms must select at least one platform.")
    if any(not isinstance(platform, str) or platform not in PLATFORMS for platform in value):
        raise InputError("--platforms contains an unknown platform.")
    if len(set(value)) != len(value):
        raise InputError("--platforms must not contain duplicates.")
    return tuple(value)


def build_manifest(
    *, slug: str, title: str, fps: int, audio_mode: str, script_bytes: bytes,
    duration_seconds: int | float = DEFAULT_DURATION_SECONDS,
    platforms: list[str] | tuple[str, ...] = DEFAULT_PLATFORMS,
) -> dict:
    selected_platforms = validate_platforms(platforms)
    duration, total_frames = target_duration(duration_seconds, fps)
    normalized_duration = duration_value(duration)
    label = duration_label(duration_seconds)
    outputs = {}
    reports = {}
    for key in selected_platforms:
        folder, width, height, platform_label, size_label = PLATFORM_DETAILS[key]
        outputs[key] = {
            "path": f"{folder}/{slug}-{platform_label}-{label}s-{size_label}.mp4",
            "width": width,
            "height": height,
        }
        reports[key] = f"review/visual-qc-{key}/report.json"
    return {
        "schema_version": 1,
        "title": title,
        "slug": slug,
        "platforms": list(selected_platforms),
        "duration_seconds": normalized_duration,
        "fps": fps,
        "total_frames": total_frames,
        "script": {
            "path": "source/script.md",
            "sha256": hashlib.sha256(script_bytes).hexdigest(),
        },
        "audio": {
            "mode": audio_mode,
            "master": "project/public/audio/master.wav",
        },
        "outputs": outputs,
        "publication_required": "xiaohongshu" in selected_platforms,
        **({"manual_handoff_version": 2} if "xiaohongshu" in selected_platforms else {}),
        "creative_review_required": "xiaohongshu" in selected_platforms,
        "qa": {
            "automated": "pending",
            "representative_frames": "pending",
            "continuous_human_review": "pending",
            "target_device_playback": "pending",
        },
        "visual_qc": {
            "required": True,
            "reports": reports,
        },
    }


def remove_created_items(
    target: Path, created_files: list[Path], created_dirs: list[Path]
) -> None:
    """Best-effort rollback without recursively deleting unexpected contents."""
    for path in reversed(created_files):
        try:
            path.unlink(missing_ok=True)
        except OSError:
            pass
    for path in reversed(created_dirs):
        try:
            path.rmdir()
        except OSError:
            pass
    try:
        target.rmdir()
    except OSError:
        pass


def create_delivery(args: argparse.Namespace) -> Path:
    validate_slug(args.slug)
    if not args.title.strip():
        raise InputError("--title must contain non-whitespace text.")
    if args.fps not in FPS_CHOICES:
        raise InputError(f"--fps must be one of {', '.join(map(str, FPS_CHOICES))}.")
    if args.audio_mode not in AUDIO_MODES:
        raise InputError(f"--audio-mode must be one of {', '.join(AUDIO_MODES)}.")
    duration_seconds = getattr(args, "duration_seconds", DEFAULT_DURATION_SECONDS)
    selected_platforms = validate_platforms(
        getattr(args, "platforms", DEFAULT_PLATFORMS)
    )
    # Reject invalid timing before reading or creating any delivery files.
    target_duration(duration_seconds, args.fps)

    # Read and validate every user-controlled input before creating directories.
    script_bytes = read_script(args.script)
    manifest = build_manifest(
        slug=args.slug,
        title=args.title,
        fps=args.fps,
        audio_mode=args.audio_mode,
        script_bytes=script_bytes,
        duration_seconds=duration_seconds,
        platforms=selected_platforms,
    )
    manifest_bytes = (
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    ).encode("utf-8")

    try:
        output_root = args.output_root.expanduser().resolve(strict=False)
    except OSError as exc:
        raise InputError(f"Cannot resolve --output-root: {exc}") from None
    target = output_root / args.slug

    # lexists also catches a dangling symlink at the requested target.
    if os.path.lexists(target):
        raise InputError(f"Target already exists; refusing to modify it: {target}")
    if output_root.exists() and not output_root.is_dir():
        raise InputError(f"--output-root is not a directory: {output_root}")

    created_dirs: list[Path] = []
    created_files: list[Path] = []
    target_created = False
    try:
        output_root.mkdir(parents=True, exist_ok=True)
        if os.path.lexists(target):
            raise InputError(f"Target already exists; refusing to modify it: {target}")
        target.mkdir(exist_ok=False)
        target_created = True

        platform_directories = [PLATFORM_DETAILS[key][0] for key in selected_platforms]
        for name in ("source", *platform_directories, "project", "review"):
            directory = target / name
            directory.mkdir()
            created_dirs.append(directory)

        script_destination = target / "source" / "script.md"
        with script_destination.open("xb") as stream:
            created_files.append(script_destination)
            stream.write(script_bytes)

        if "xiaohongshu" in selected_platforms:
            assets = Path(__file__).resolve().parents[1] / "assets"
            handoff = json.loads((assets / "publication-record-template.json").read_text(encoding="utf-8"))
            handoff.update(title=args.title, duration_seconds=manifest["duration_seconds"],
                           video_path=manifest["outputs"]["xiaohongshu"]["path"],
                           copy_file="小红书/publication-copy.md")
            templates = {
                "小红书/publication-package.json": (json.dumps(handoff, ensure_ascii=False, indent=2) + "\n").encode(),
                "小红书/manual-publish.md": (assets / "manual-publish.md").read_bytes(),
                "review/creative-review.json": (assets / "creative-review.json").read_bytes(),
            }
            for name, content in templates.items():
                destination = target / name
                with destination.open("xb") as stream:
                    created_files.append(destination)
                    stream.write(content)

        manifest_destination = target / "delivery.json"
        with manifest_destination.open("xb") as stream:
            created_files.append(manifest_destination)
            stream.write(manifest_bytes)
        return target
    except Exception:
        if target_created:
            remove_created_items(target, created_files, created_dirs)
        raise


def main() -> int:
    args = parse_args()
    try:
        target = create_delivery(args)
    except (InputError, OSError) as exc:
        print(f"init_delivery.py: error: {exc}", file=sys.stderr)
        return 2
    print(f"Initialized delivery: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
