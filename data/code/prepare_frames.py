import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw


FRAME_COUNT = 20
FRAME_RATE = 5
FRAME_WIDTH = 1280
THUMBNAIL = (150, 84)


def run_ffmpeg(ffmpeg, *arguments):
    subprocess.run(
        [ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin", *arguments],
        check=True,
    )


def cut_clip(ffmpeg, source, start_time, clip_id, team, output):
    frame_dir = output / "frames" / clip_id
    frame_dir.mkdir(parents=True, exist_ok=True)
    filename = f"{team}_{clip_id}_%03d.jpg"
    run_ffmpeg(
        ffmpeg,
        "-y", "-ss", start_time, "-i", source, "-map", "0:v:0", "-an",
        "-vf", f"fps={FRAME_RATE},scale={FRAME_WIDTH}:-2",
        "-frames:v", str(FRAME_COUNT), "-q:v", "2", str(frame_dir / filename),
    )

    images = sorted(frame_dir.glob(f"{team}_{clip_id}_*.jpg"))
    if len(images) != FRAME_COUNT:
        raise ValueError(f"{clip_id}: cần 20 ảnh, có {len(images)} ảnh")
    hashes = set()
    for image_path in images:
        with Image.open(image_path) as image:
            if image.width != FRAME_WIDTH:
                raise ValueError(f"{image_path.name}: chiều ngang khác 1280 px")
            hashes.add(hashlib.sha256(image.tobytes()).digest())
    if len(hashes) != FRAME_COUNT:
        raise ValueError(f"{clip_id}: có frame trùng")

    clips_dir = output / "clips"
    clips_dir.mkdir(exist_ok=True)
    run_ffmpeg(
        ffmpeg,
        "-y", "-framerate", str(FRAME_RATE), "-i", str(frame_dir / filename),
        "-frames:v", str(FRAME_COUNT), "-c:v", "libx264", "-crf", "18",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(clips_dir / f"{clip_id}.mp4"),
    )
    return images


def build_contact_sheet(rows, output):
    cell_width = THUMBNAIL[0] + 6
    cell_height = THUMBNAIL[1] + 14
    block_width = 5 * cell_width + 16
    block_height = 4 * cell_height + 28
    canvas = Image.new("RGB", (2 * block_width, 5 * block_height), "#17191b")
    draw = ImageDraw.Draw(canvas)
    for index, (row, images) in enumerate(rows):
        left = index % 2 * block_width + 8
        top = index // 2 * block_height + 4
        label = row["clip_id"]
        if row["overlap"] == "yes":
            label += "  OVERLAP"
        draw.text((left, top), label, fill="white")
        for number, image_path in enumerate(images):
            x = left + number % 5 * cell_width
            y = top + 18 + number // 5 * cell_height
            with Image.open(image_path) as image:
                image.thumbnail(THUMBNAIL, Image.Resampling.LANCZOS)
                canvas.paste(image, (x, y))
            draw.text((x + 2, y + THUMBNAIL[1]), f"{number + 1:03d}", fill="white")
    canvas.save(output / "contact_sheet.jpg", quality=91)


def main():
    parser = argparse.ArgumentParser(description="Cắt ảnh và clip cho Task 0.")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--raw", type=Path, help="Thư mục chứa video nguồn. Mặc định là raw/ trong gói.")
    parser.add_argument(
        "--media-map", type=Path,
        help="JSON ánh xạ tên tệp sang đối tượng có path và start_time (nếu tệp đã được cắt).",
    )
    parser.add_argument("--team", default="teamA")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.team):
        parser.error("Tên nhóm chỉ gồm chữ Latin, chữ số, dấu gạch ngang hoặc gạch dưới.")

    raw = args.raw or args.output / "raw"
    mapped = json.loads(args.media_map.read_text()) if args.media_map else {}
    with (args.output / "sources.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 10 or len({row["video_file"] for row in rows}) != 10:
        parser.error("sources.csv phải có 10 video nguồn khác nhau.")
    if sum(row["overlap"] == "yes" for row in rows) != 2:
        parser.error("sources.csv phải có 2 clip overlap.")

    sheets = []
    for row in rows:
        override = mapped.get(row["video_file"], {})
        source = override.get("path", str(raw / row["video_file"]))
        start_time = override.get("start_time", row["start_time"])
        images = cut_clip(args.ffmpeg, source, start_time, row["clip_id"], args.team, args.output)
        sheets.append((row, images))
        print(f"{row['clip_id']}: {len(images)} ảnh", flush=True)
    build_contact_sheet(sheets, args.output)


if __name__ == "__main__":
    main()
