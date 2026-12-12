"""
ULTRON AI Media & Voice Studio — Automated Short-Form Video & ElevenLabs Pipeline Demo.
Zero external dependencies (Python 3.10+ stdlib). Generates multi-scene DE/EN/AR scripts,
ElevenLabs Multilingual v2 payloads, Whisper-compatible SRT subtitles, and FFmpeg NVENC commands.
"""

from __future__ import annotations

import json
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = 8910


def _fmt_srt_time(seconds: float) -> str:
    ms = int(round((seconds - int(seconds)) * 1000))
    total = int(seconds)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_pipeline(payload: dict) -> dict:
    topic = (payload.get("topic") or "AI Workflow Automation for Businesses").strip()
    lang = (payload.get("language") or "DE").upper()
    if lang not in {"DE", "EN", "AR"}:
        lang = "DE"
    style = (payload.get("style") or "2D Cartoon").strip()
    voice = (payload.get("voice_profile") or "ElevenLabs Multilingual v2 — Narrator").strip()
    duration = int(payload.get("duration_sec") or 45)
    duration = max(15, min(90, duration))
    resolution = (payload.get("resolution") or "1080x1920 (9:16 Full HD)").strip()

    templates = {
        "DE": [
            ("HOOK", f"Stopp! Wusstest du, wie {topic} in unter 60 Sekunden funktioniert?"),
            ("SCENE 1", f"Viele Teams verlieren täglich Stunden – dabei übernimmt eine KI-Pipeline den kompletten Ablauf."),
            ("SCENE 2", f"Skript via LLM, mehrstimmiges Voiceover mit ElevenLabs, automatische Whisper-Untertitel & FFmpeg-NVENC-Render."),
            ("CTA", f"Speicher dir das Reel & schreib mir für deine eigene {style}-Pipeline!"),
        ],
        "EN": [
            ("HOOK", f"Wait — here is how {topic} runs 100% automatically in under 60 seconds!"),
            ("SCENE 1", f"Most teams waste hours editing manually when an automated Python pipeline handles everything."),
            ("SCENE 2", f"LLM script generation, ElevenLabs multilingual voiceover, Whisper SRT captions, and GPU FFmpeg NVENC rendering."),
            ("CTA", f"Save this reel and reach out to build your custom {style} video pipeline!"),
        ],
        "AR": [
            ("HOOK", f"لحظة! شوف كيف {topic} بيشتغل تلقائياً بالكامل بأقل من 60 ثانية!"),
            ("SCENE 1", f"بدل ساعات مونتاج يدوي، نظام أتمتة بالـ Python والذكاء الاصطناعي بيجهّز كل شي لحاله."),
            ("SCENE 2", f"توليد سكربت بالـ LLM، تعليق صوتي بـ ElevenLabs، ترجمة Whisper، وريندر سريع بـ FFmpeg NVENC."),
            ("CTA", f"احفظ الفيديو وتواصل معي لنبني نظام {style} خاص بقناتك أو شركتك!"),
        ],
    }

    raw_scenes = templates[lang]
    step = duration / len(raw_scenes)
    scenes = []
    srt_lines = []
    for idx, (label, line) in enumerate(raw_scenes, start=1):
        t0 = round((idx - 1) * step, 2)
        t1 = round(idx * step, 2)
        scenes.append(
            {
                "index": idx,
                "label": label,
                "start_sec": t0,
                "end_sec": t1,
                "narration": line,
                "visual_cue": f"{style} · Dynamic 9:16 camera motion + animated kinetic captions",
            }
        )
        srt_lines.append(f"{idx}\n{_fmt_srt_time(t0)} --> {_fmt_srt_time(t1)}\n{line}\n")

    full_script = " ".join(s["narration"] for s in scenes)
    width, height = ("2160", "3840") if "4K" in resolution else ("1080", "1920")

    elevenlabs_payload = {
        "endpoint": "POST https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}",
        "model_id": "eleven_multilingual_v2",
        "voice_profile": voice,
        "text": full_script,
        "voice_settings": {"stability": 0.48, "similarity_boost": 0.80, "style": 0.35, "use_speaker_boost": True},
        "live_api_configured": bool(os.environ.get("ELEVENLABS_API_KEY")),
    }

    ffmpeg_cmd = (
        f"ffmpeg -y -i canvas_render.mp4 -i voiceover_elevenlabs.mp3 "
        f"-vf \"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},"
        f"subtitles=captions.srt:force_style='FontName=Segoe UI,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,Outline=2'\" "
        f"-af \"loudnorm=I=-14:TP=-1.5:LRA=11\" "
        f"-c:v h264_nvenc -preset p5 -cq 19 -c:a aac -b:a 192k -shortest final_reel_{lang.lower()}.mp4"
    )

    return {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "meta": {
            "topic": topic,
            "language": lang,
            "style": style,
            "voice_profile": voice,
            "duration_sec": duration,
            "resolution": resolution,
        },
        "scenes": scenes,
        "srt": "\n".join(srt_lines),
        "elevenlabs_payload": elevenlabs_payload,
        "ffmpeg_nvenc_command": ffmpeg_cmd,
    }


class MediaStudioHandler(BaseHTTPRequestHandler):
    def _send_json(self, code: int, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            html_bytes = (BASE_DIR / "index.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html_bytes)))
            self.end_headers()
            self.wfile.write(html_bytes)
        elif path == "/api/health":
            self._send_json(200, {"status": "ok", "service": "ULTRON AI Media & Voice Studio"})
        else:
            self._send_json(404, {"error": "Not found"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8") if length else "{}"
        try:
            data = json.loads(raw)
        except (json.JSONDecodeError, ValueError):
            self._send_json(400, {"error": "Invalid JSON payload"})
            return

        if self.path == "/api/generate":
            self._send_json(200, build_pipeline(data))
        else:
            self._send_json(404, {"error": "Not found"})

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print(f"ULTRON AI Media & Voice Studio running at http://{HOST}:{PORT}/")
    ThreadingHTTPServer((HOST, PORT), MediaStudioHandler).serve_forever()
