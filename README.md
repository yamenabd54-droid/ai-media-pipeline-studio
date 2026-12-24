# KORTEX Media Studio: Short-Video Script & Command Generator (Side Project)

> **Portfolio / learning project.** Built and tested on my own machine. It is not used in production and has not been reviewed by a security or legal expert.

A small Python + HTML5 Canvas tool that **prepares** a 9:16 short video: script, ElevenLabs request, subtitles and FFmpeg commands. It does not call ElevenLabs or render the video itself.

![KORTEX AI Media & Voice Studio](studio_preview.png)

## Capabilities

- **Multilingual Script & Storyboard Generator (`DE` / `EN` / `AR`):** Generates a timed 4-scene script (Hook, Scene 1, Scene 2, CTA).
- **ElevenLabs Multilingual v2 Integration:** Outputs ElevenLabs TTS request bodies (`eleven_multilingual_v2`) with voice tuning parameters (`stability`, `similarity_boost`, `style`) — 100% faceless, zero personal voice recording required.
- **`.SRT` subtitles:** 1-click downloadable `.srt` subtitle tracks synced to scene durations.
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

**Mohamad Yamen Abdullah**: Junior AI Automation Developer (self-taught, trained chef IHK) · Stuttgart, Germany  
- Portfolio: https://lab-kortex.netlify.app/
- LinkedIn: https://www.linkedin.com/in/mohamad-yamen-abdullah-393909370/

## Limitations
- Generates requests and commands only; you run ElevenLabs and FFmpeg yourself.
- Subtitle timing is based on scene length, not on real speech recognition.

## What I learned
- The SRT subtitle format and FFmpeg options (NVENC, loudness normalisation, burn-in).
- Drawing animations with HTML5 Canvas.
