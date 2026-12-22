# KORTEX AI Media & Voice Studio

Automated **9:16 Short-Form Video & ElevenLabs Voiceover Pipeline Studio** built in pure Python + HTML5 Canvas (zero external dependencies).

![KORTEX AI Media & Voice Studio](studio_preview.png)

## Capabilities

- **Multilingual Script & Storyboard Generator (`DE` / `EN` / `AR`):** Generates timed 4-scene viral reels (Hook, Scene 1, Scene 2, CTA).
- **ElevenLabs Multilingual v2 Integration:** Outputs ready-to-execute ElevenLabs TTS API payloads (`eleven_multilingual_v2`) with voice tuning parameters (`stability`, `similarity_boost`, `style`) — 100% faceless, zero personal voice recording required.
- **Whisper-Compatible `.SRT` Subtitles:** 1-click downloadable `.srt` subtitle tracks synced to scene durations.
- **GPU-Accelerated FFmpeg NVENC Command Builder:** Generates `h264_nvenc` + EBU R128 `loudnorm` + subtitle burn-in commands for both **1080×1920 Full HD** and **2160×3840 4K** vertical formats.
- **Live 9:16 HTML5 Canvas Preview:** Interactive animated waveform & kinetic caption player directly in the browser.

## Quick Start

```bash
python server.py
```
Open `http://127.0.0.1:8910/` in your browser.

## Run Tests

```bash
python -m unittest test_studio.py -v
```

## Author

**Mohamad Yamen Abdullah** — AI Solutions Engineer (`n8n`, `Python`, `Ollama`, `FFmpeg NVENC`, `ElevenLabs`) · Stuttgart, Germany  
- Portfolio: https://lab-kortex.netlify.app/
- LinkedIn: https://www.linkedin.com/in/mohamad-yamen-abdullah-393909370/
