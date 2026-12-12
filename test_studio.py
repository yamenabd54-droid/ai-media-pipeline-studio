import unittest
from server import build_pipeline


class TestMediaPipelineStudio(unittest.TestCase):
    def test_generates_de_en_ar_pipelines(self):
        for lang in ("DE", "EN", "AR"):
            res = build_pipeline({"topic": "n8n Automation", "language": lang, "duration_sec": 45})
            self.assertEqual(res["meta"]["language"], lang)
            self.assertEqual(len(res["scenes"]), 4)
            self.assertIn("-->", res["srt"])
            self.assertEqual(res["elevenlabs_payload"]["model_id"], "eleven_multilingual_v2")
            self.assertIn("h264_nvenc", res["ffmpeg_nvenc_command"])

    def test_4k_resolution_scaling(self):
        res = build_pipeline({"topic": "AI Agents", "language": "EN", "resolution": "2160x3840 (9:16 4K NVENC)"})
        self.assertIn("scale=2160:3840", res["ffmpeg_nvenc_command"])


if __name__ == "__main__":
    unittest.main()
