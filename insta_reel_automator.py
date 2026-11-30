#!/usr/bin/env python3
"""
Automated Instagram Infographic Reel & 7-Slide Carousel Generator + Publisher
Styles:
  - watercolor : Cozy warm watercolor & gouache storybook illustration
  - popart     : Bold vibrant editorial pop-art magazine infographic
  - auto       : Alternates between watercolor (odd topic IDs) and popart (even topic IDs)

Formats:
  --format reel     : Slow-paced 1080x1920 (9:16) Infographic Reel with free edge-tts voiceover (6s+ per slide)
  --format carousel : 7-image swipeable 1080x1350 (4:5) Infographic Carousel
"""

import argparse
import asyncio
import base64
import io
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

try:
    import edge_tts
except ImportError:
    edge_tts = None

import numpy as np
import requests
from moviepy import AudioFileClip, ImageClip, concatenate_videoclips
from PIL import Image, ImageDraw, ImageFont, ImageOps

from finance_lesson_cards import FOLLOW, lesson_for

TOPICS_FILE = Path("finance_topics_10_to_80.json")
OUTPUT_DIR = Path("generated_reels")
OUTPUT_DIR.mkdir(exist_ok=True)

REEL_W, REEL_H = 1080, 1920
CAROUSEL_W, CAROUSEL_H = 1080, 1350
FPS = 24
SLIDE_SECONDS = 6.0
VOICE_NAME = os.getenv("VOICE_NAME", "en-IN-NeerjaNeural")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
IG_USER_ID = os.getenv("IG_USER_ID", "")
IG_ACCESS_TOKEN = os.getenv("IG_ACCESS_TOKEN", "")
PUBLIC_VIDEO_BASE_URL = os.getenv("PUBLIC_VIDEO_BASE_URL", "").rstrip("/")
GRAPH_API_VERSION = "v21.0"

STYLE_PROMPTS = {
    "watercolor": (
        "Cozy warm watercolor and gouache storybook illustration Instagram infographic slide, "
        "soft cream paper texture, charming hand-painted editorial style, warm sage green, "
        "honey gold, and terracotta accents, clean dark brown serif headline, crisp legible text, no watermarks."
    ),
    "popart": (
        "Bold vibrant modern editorial pop-art magazine Instagram infographic slide, "
        "sunny yellow and coral pink geometric color blocks, crisp flat vector illustration, "
        "bold navy sans-serif headline, high-contrast clean modern typography, no watermarks."
    ),
}


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def generate_ai_slide(prompt: str, width: int, height: int, aspect_ratio: str = "4:5") -> Image.Image | None:
    if not GEMINI_API_KEY:
        return None
    url = f"https://generativelanguage.googleapis.com/v1beta/models/imagen-3.0-generate-002:predict?key={GEMINI_API_KEY}"
    payload = {"instances": [{"prompt": prompt}], "parameters": {"sampleCount": 1, "aspectRatio": aspect_ratio}}
    resp = requests.post(url, json=payload, timeout=60)
    resp.raise_for_status()
    b64 = resp.json()["predictions"][0]["bytesBase64Encoded"]
    img = Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGB")
    return img.resize((width, height), Image.Resampling.LANCZOS)


def slide_plan(topic):
    hook, ideas = lesson_for(topic)
    recap = "  •  ".join(label for label, _ in ideas)
    return [
        ("Cover", topic["title"], "", topic["title"]),
        ("Question", hook, "", hook),
        *((f"Step {i}", label, line, line) for i, (label, line) in enumerate(ideas, 1)),
        ("Recap", "Remember these three", recap, "Remember: " + ", ".join(label for label, _ in ideas)),
        ("Your turn", "Keep this lesson handy", FOLLOW,
         "Save and share. Follow FinMinLove for money lessons from age ten to eighty."),
    ]


def draw_wrapped(draw, text, x, y, max_width, font, color, gap=12):
    line = ""
    ascent, descent = font.getmetrics()
    for word in text.split():
        candidate = (line + " " + word).strip()
        if line and draw.textlength(candidate, font=font) > max_width:
            draw.text((x, y), line, font=font, fill=color)
            y += ascent + descent + gap
            line = word
        else:
            line = candidate
    if line:
        draw.text((x, y), line, font=font, fill=color)
        y += ascent + descent + gap
    return y


def draw_diagram(draw, topic_id, ideas, active, top, ink, colors):
    centers = (207, 540, 873)
    baseline = top + 210
    if topic_id == 2:
        # Compare the same pair of objects throughout the lesson.
        for i, (cx, label) in enumerate(((316, "School shoes"), (764, "New game"))):
            stroke = 9 if active == i else 3
            draw.rounded_rectangle((cx-181, top+10, cx+181, baseline+65), 34,
                                   fill=colors[i], outline=ink, width=stroke)
            y = top + 72
            if i == 0:
                draw.polygon([(cx-93,y+44),(cx-78,y-15),(cx-35,y+6),(cx-9,y-6),
                              (cx+24,y+26),(cx+87,y+38),(cx+98,y+61),(cx-95,y+61)],
                             fill="#fffdf8", outline=ink, width=4)
                draw.line((cx-94,y+56,cx+94,y+56), fill=ink, width=5)
                for dx in (0,15,30):
                    draw.line((cx-25+dx,y+9+dx//2,cx-11+dx,y+2+dx//2),fill=ink,width=4)
            else:
                draw.rounded_rectangle((cx-97,y-4,cx+97,y+72), 35, fill="#fffdf8", outline=ink, width=5)
                draw.line((cx-68,y+33,cx-34,y+33), fill=ink, width=7)
                draw.line((cx-51,y+16,cx-51,y+50), fill=ink, width=7)
                for dx,dy in ((42,40),(61,22)):
                    draw.ellipse((cx+dx-6,y+dy-6,cx+dx+6,y+dy+6), fill=ink)
            draw.text((cx,baseline+17),label,anchor="mm",font=load_font(35,True),fill=ink)
        return
    if topic_id == 7:
        start = -90
        for share, color in zip((50, 30, 20), colors):
            draw.pieslice((420, top - 15, 660, top + 225), start, start + share * 3.6,
                          fill=color, outline=ink, width=3)
            start += share * 3.6
    for i, ((label, _), cx, color) in enumerate(zip(ideas, centers, colors)):
        stroke = 8 if active == i else 3
        if topic_id in (1, 23):
            draw.rounded_rectangle((cx-79, top+38, cx+79, baseline), 26, fill=color, outline=ink, width=stroke)
            for col, stack in enumerate((2, 3, 2)):
                for level in range(stack):
                    x = cx-36+col*36
                    y = baseline-26-level*18
                    draw.ellipse((x-19,y-8,x+19,y+8), fill="#ffe399", outline=ink, width=2)
            draw.rounded_rectangle((cx-65, top+24, cx+65, top+49), 9, fill=ink)
        elif topic_id == 3:
            bar = round(170 * (100, 110, 121)[i] / 121)
            draw.rounded_rectangle((cx-70, baseline-bar, cx+70, baseline), 7, fill=color, outline=ink, width=stroke)
            y = baseline - bar
            draw.line((cx,y,cx,y-35-8*i),fill=ink,width=4)
            draw.ellipse((cx-39,y-49-8*i,cx,y-29-8*i),fill="#709862",outline=ink,width=2)
            draw.ellipse((cx,y-60-8*i,cx+40,y-36-8*i),fill="#90b978",outline=ink,width=2)
        elif topic_id == 7:
            draw.ellipse((cx-92,baseline+30,cx-72,baseline+50),fill=color,outline=ink,width=2)
            label = f"{(50, 30, 20)[i]}% {label}"
        else:
            draw.rounded_rectangle((cx-111, top+57, cx+111, top+167), 24, fill=color, outline=ink, width=stroke)
            number = str(i+1)
            draw.text((cx, top+111), number, anchor="mm", font=load_font(56, True), fill=ink)
            if i < 2:
                draw.line((cx+120, top+112, cx+204, top+112), fill=ink, width=4)
                draw.polygon([(cx+205,top+112),(cx+193,top+104),(cx+193,top+120)], fill=ink)
        draw.text((cx, baseline+44), label, anchor="mm", font=load_font(37, True), fill=ink)


def make_slide_image(topic, style, idx, slide, is_carousel):
    width, height = (CAROUSEL_W, CAROUSEL_H) if is_carousel else (REEL_W, REEL_H)
    kind, headline, body, _ = slide
    warm = style == "watercolor"
    bg = "#fcf4df" if warm else "#ffdf61"
    ink = "#422e24" if warm else "#16254b"
    colors = ("#9db99d", "#efbf5b", "#df957d") if warm else ("#ff91ac", "#81c9f2", "#ffca52")
    img = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(img)
    serif = Path("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    title_font = ImageFont.truetype(str(serif), 64) if warm and serif.exists() else load_font(64, True)
    draw.rounded_rectangle((70, 84, 565, 158), 28, fill=colors[0])
    draw.text((102, 101), f"AGES {topic['age_group']}" if kind == "Cover" else f"AGES {topic['age_group']}    •    {kind.upper()}", font=load_font(32, True), fill=ink)
    title_end = draw_wrapped(draw, headline, 76, 209, width-152, title_font, ink)
    top = max(title_end+40, (height-1350)//2 + 490)
    _, ideas = lesson_for(topic)
    if 2 <= idx <= 5:
        draw_diagram(draw, topic["id"], ideas, idx-2, top, ink, colors)
    else:
        # Keep model-rendered text out of the artwork. All copy is drawn separately.
        prompt = (f"{STYLE_PROMPTS[style]} Illustrate this everyday lesson: {topic['title']}. "
                  f"Moment: {kind}, {headline}. A single clear scene. Artwork only, no lettering or numbers.")
        illustration = None
        if GEMINI_API_KEY:
            try:
                illustration = generate_ai_slide(prompt, 900, 420, aspect_ratio="16:9")
            except (requests.RequestException, ValueError, KeyError, IndexError, OSError):
                print("Illustration unavailable; using the lesson diagram.")
        if illustration is None:
            draw_diagram(draw, topic["id"], ideas, None, top, ink, colors)
        else:
            img.paste(ImageOps.fit(illustration, (900, 300)), (90, top))
    if kind == "Cover":
        body = "Swipe to learn →" if is_carousel else "Let’s try it together."
    elif kind == "Question":
        body = "What would you do?"
    if kind == "Recap" and topic["id"] == 3:
        body = "Example: ₹100 → ₹110 → ₹121 at 10% per year, with interest left in the account."
    if kind == "Recap" and topic["id"] == 7:
        body = "For every ₹100 in this example: ₹50 for needs, ₹30 for wants, ₹20 for savings."
    bottom = height - (125 if is_carousel else 340)
    draw.rounded_rectangle((62, bottom-315, width-62, bottom), 34, fill="#fffdf8", outline=ink, width=3)
    draw_wrapped(draw, body, 104, bottom-266, width-208, load_font(44), ink)
    return img


async def _synthesize_tts(text: str, out_mp3: Path) -> None:
    if edge_tts is None:
        raise ImportError("edge-tts is not installed. Run: pip install -r requirements.txt")
    await edge_tts.Communicate(text, VOICE_NAME).save(str(out_mp3))


def generate_audio_segment(text: str, out_mp3: Path) -> AudioFileClip:
    asyncio.run(_synthesize_tts(text, out_mp3))
    return AudioFileClip(str(out_mp3))


def build_reel_video(topic: dict, style: str) -> Path:
    topic_id, age_group, title = topic["id"], topic["age_group"], topic["title"]
    segments = slide_plan(topic)

    clips, audio_clips, temp_files = [], [], []
    for idx, slide in enumerate(segments):
        mp3_path = OUTPUT_DIR / f"_tmp_{topic_id}_{idx}.mp3"
        temp_files.append(mp3_path)
        audio_clip = generate_audio_segment(slide[3], mp3_path)
        if audio_clip.duration > SLIDE_SECONDS - 0.2:
            # Fit the whole spoken line, preserving pitch and its final word.
            fitted = mp3_path.with_suffix(".wav")
            temp_files.append(fitted)
            speed = audio_clip.duration / (SLIDE_SECONDS - 0.3)
            audio_clip.close()
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3_path),
                            "-af", f"atempo={speed:.6f}", str(fitted)], check=True)
            audio_clip = AudioFileClip(str(fitted))
        audio_clips.append(audio_clip)
        img = make_slide_image(topic, style, idx, slide, is_carousel=False)
        clips.append(ImageClip(np.array(img)).with_duration(SLIDE_SECONDS).with_audio(audio_clip))

    final_video = concatenate_videoclips(clips, method="compose")
    out_mp4 = OUTPUT_DIR / f"reel_{topic_id:02d}_age_{age_group}.mp4"
    final_video.write_videofile(str(out_mp4), fps=FPS, codec="libx264", audio_codec="aac", preset="medium", threads=4)

    final_video.close()
    for a in audio_clips:
        a.close()
    for f in temp_files:
        if f.exists():
            f.unlink()
    return out_mp4


def build_carousel_images(topic: dict, style: str) -> list[Path]:
    topic_id, age_group, title = topic["id"], topic["age_group"], topic["title"]
    out_paths = []
    for idx, slide in enumerate(slide_plan(topic), start=1):
        img = make_slide_image(topic, style, idx-1, slide, is_carousel=True)
        out_jpg = OUTPUT_DIR / f"carousel_{topic_id:02d}_slide_{idx}.jpg"
        img.save(out_jpg, quality=95)
        out_paths.append(out_jpg)
    return out_paths


def _poll_container(container_id: str) -> None:
    base_url = f"https://graph.facebook.com/{GRAPH_API_VERSION}"
    for attempt in range(24):
        resp = requests.get(f"{base_url}/{container_id}", params={"fields": "status_code,status", "access_token": IG_ACCESS_TOKEN}, timeout=15)
        resp.raise_for_status()
        status_code = resp.json().get("status_code")
        print(f"[IG API] Poll {attempt + 1}: {status_code}")
        if status_code == "FINISHED":
            return
        if status_code in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Container failed: {resp.json()}")
        time.sleep(5)
    raise TimeoutError("Timed out waiting for Instagram container processing.")


def publish_reel_to_instagram(video_url: str, caption: str) -> str:
    if not IG_USER_ID or not IG_ACCESS_TOKEN:
        raise ValueError("Missing IG_USER_ID or IG_ACCESS_TOKEN.")
    base_url = f"https://graph.facebook.com/{GRAPH_API_VERSION}"
    resp = requests.post(
        f"{base_url}/{IG_USER_ID}/media",
        data={"media_type": "REELS", "video_url": video_url, "caption": caption, "share_to_feed": "true", "access_token": IG_ACCESS_TOKEN},
        timeout=30,
    )
    if not resp.ok: print("META API ERROR:", resp.status_code, resp.text)
    resp.raise_for_status()
    cid = resp.json()["id"]
    _poll_container(cid)
    pub = requests.post(f"{base_url}/{IG_USER_ID}/media_publish", data={"creation_id": cid, "access_token": IG_ACCESS_TOKEN}, timeout=30)
    if not pub.ok: print("META API ERROR:", pub.status_code, pub.text)
    pub.raise_for_status()
    return pub.json()["id"]


def publish_carousel_to_instagram(image_urls: list[str], caption: str) -> str:
    if not IG_USER_ID or not IG_ACCESS_TOKEN:
        raise ValueError("Missing IG_USER_ID or IG_ACCESS_TOKEN.")
    base_url = f"https://graph.facebook.com/{GRAPH_API_VERSION}"
    child_ids = []
    for url in image_urls:
        c = requests.post(f"{base_url}/{IG_USER_ID}/media", data={"image_url": url, "is_carousel_item": "true", "access_token": IG_ACCESS_TOKEN}, timeout=30)
        if not c.ok: print("META API ERROR:", c.status_code, c.text)
        c.raise_for_status()   
        child_ids.append(c.json()["id"])

    parent = requests.post(f"{base_url}/{IG_USER_ID}/media", data={"media_type": "CAROUSEL", "children": ",".join(child_ids), "caption": caption, "access_token": IG_ACCESS_TOKEN}, timeout=30)
    if not parent.ok: print("META API ERROR:", parent.status_code, parent.text)
    parent.raise_for_status()
    pid = parent.json()["id"]
    _poll_container(pid)
    pub = requests.post(f"{base_url}/{IG_USER_ID}/media_publish", data={"creation_id": pid, "access_token": IG_ACCESS_TOKEN}, timeout=30)
    if not pub.ok: print("META API ERROR:", pub.status_code, pub.text)
    pub.raise_for_status()
    return pub.json()["id"]


def build_caption(topic: dict) -> str:
    hook, ideas = lesson_for(topic)
    bullets = "\n".join(f"✨ {line}" for _, line in ideas)
    tags = list(dict.fromkeys(t for t in topic["hashtags"].split() if t.startswith("#")))
    for tag in ("#FinMinLove", "#MoneyHabits", "#MoneyLessons", "#EverydayFinance", "#MoneyMadeSimple"):
        if tag.lower() not in {t.lower() for t in tags}:
            tags.append(tag)
    return (f"Ages {topic['age_group']} • {topic['title']}\n{hook}\n\n{bullets}\n\n"
            f"{FOLLOW}\n\n{' '.join(tags[:5])}")


def main():
    parser = argparse.ArgumentParser(description="Automate Watercolor & Pop-Art Finance Reels & 7-Slide Carousels")
    parser.add_argument("--format", choices=["reel", "carousel"], default="carousel", help="Post format")
    parser.add_argument("--style", choices=["auto", "watercolor", "popart"], default="auto", help="Visual theme")
    parser.add_argument("--dry-run", action="store_true", help="Generate locally without publishing")
    parser.add_argument("--age-group", type=str, help="Filter by age group (e.g. 10-15)")
    parser.add_argument("--topic-id", type=int, help="Run a specific topic ID")
    args = parser.parse_args()

    topics = json.loads(TOPICS_FILE.read_text(encoding="utf-8"))
    selected = next(
        (
            t for t in topics
            if (args.topic_id and t["id"] == args.topic_id)
            or (not args.topic_id and not t.get("posted") and (not args.age_group or t["age_group"] == args.age_group))
        ),
        None,
    )
    if not selected:
        print("No matching unposted topics found!")
        return

    style = args.style
    if style == "auto":
        style = "watercolor" if selected["id"] % 2 == 1 else "popart"

    caption = build_caption(selected)
    print(f"Topic #{selected['id']} [{selected['age_group']}] | Format: {args.format} | Style: {style}")

    if args.format == "carousel":
        files = build_carousel_images(selected, style)
        print(f"Generated {len(files)} carousel slides in {OUTPUT_DIR}")
        if args.dry_run:
            return
        if not PUBLIC_VIDEO_BASE_URL:
            raise ValueError("PUBLIC_VIDEO_BASE_URL is required to publish.")
        media_id = publish_carousel_to_instagram([f"{PUBLIC_VIDEO_BASE_URL}/{f.name}" for f in files], caption)
    else:
        mp4_path = build_reel_video(selected, style)
        print(f"Generated slow-paced Reel: {mp4_path}")
        if args.dry_run:
            return
        if not PUBLIC_VIDEO_BASE_URL:
            raise ValueError("PUBLIC_VIDEO_BASE_URL is required to publish.")
        media_id = publish_reel_to_instagram(f"{PUBLIC_VIDEO_BASE_URL}/{mp4_path.name}", caption)

    selected["posted"] = True
    selected["posted_at"] = datetime.now(timezone.utc).isoformat()
    selected["ig_media_id"] = media_id
    TOPICS_FILE.write_text(json.dumps(topics, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
