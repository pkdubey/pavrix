import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python"))
sys.path.insert(0, str(ROOT))

import pavrix
from pavrix.cli import main as cli_main
from pavrix.model import build_pav1, build_pav7, build_pav70, build_pav_phone, rms_norm, swiglu
from pavrix.model.attention import GroupedQueryAttention
from pavrix.model.embeddings import UnifiedEmbedder
from pavrix.model.pav70 import PaV70Pipeline, sparsity_ratio
from pavrix.model.rope import apply_rope
from pavrix.model.ssm import SelectiveSSM
from pavrix.server import handle_chat_completions, handle_image_generation
from pavrix.tools.registry import ToolRegistry
from pavrix.training.trainer import PaVTrainer, TrainerConfig
from vision.clip_like import ContrastiveAligner
from vision.document import DocumentParser
from vision.encoder import VisionEncoder
from vision.multimodal import MultimodalPipeline
from vision.ocr import MultilingualOCR
from voice.asr.attention_decoder import AttentionDecoder
from voice.asr.conformer import ConformerEncoder
from voice.asr.ctc import CTCLoss
from voice.asr.streaming import StreamingASR
from voice.tts.prosody import ProsodyController
from voice.tts.vits import VITSSynthesizer
from voice.vad.model import VoiceActivityDetector
from voice.wake_word.cnn import WakeWordSpotter


class TestModelsAndMultimodal(unittest.TestCase):
    def test_pav_model_forward_all_tiers(self):
        for builder in (build_pav1, build_pav7, build_pav70, build_pav_phone):
            model = builder()
            out = model.forward([1, 2, 3, 4])
            self.assertEqual(len(out), 64)

    def test_rmsnorm_and_swiglu(self):
        normed = rms_norm([3.0, 4.0])
        self.assertEqual(len(normed), 2)
        gated = swiglu([1.0, 2.0, 3.0, 4.0])
        self.assertEqual(len(gated), 2)

    def test_voice_and_vision_modules(self):
        self.assertEqual(ConformerEncoder().encode([0.1, 0.2]), [0.1, 0.2])
        self.assertEqual(StreamingASR("hi").transcribe_chunk(b"123")["bytes"], 3)
        self.assertEqual(VITSSynthesizer().synthesize("Namaste", "hi")["sample_rate"], 24000)
        self.assertTrue(WakeWordSpotter().detect("Hey Pavrix, aaj ka weather?"))
        self.assertTrue(VoiceActivityDetector().is_speech(0.8))

        self.assertEqual(VisionEncoder().encode_patches(4)[0], 256)
        self.assertAlmostEqual(ContrastiveAligner().similarity([1.0, 2.0], [3.0, 4.0]), 11.0)
        self.assertEqual(MultilingualOCR().extract_text("doc.png", "hi")["lang"], "hi")
        self.assertEqual(DocumentParser().parse("paper.pdf")["doc_path"], "paper.pdf")

    def test_ssm_gqa_rope_trainer_and_server(self):
        out_ssm, state = SelectiveSSM().step([1.0, 2.0])
        self.assertEqual(len(out_ssm), 2)
        self.assertEqual(len(state), 2)

        attn_out = GroupedQueryAttention().attend([1.0, 0.0], [[1.0, 0.0], [0.0, 1.0]], [[2.0, 0.0], [0.0, 2.0]])
        self.assertEqual(len(attn_out), 2)

        roped = apply_rope([1.0, 0.0], position=3, extended=True)
        self.assertEqual(len(roped), 2)

        trainer = PaVTrainer(TrainerConfig())
        step_info = trainer.train_step([[1, 2, 3]])
        self.assertEqual(step_info["step"], 1)

        resp = handle_chat_completions({"model": "pav-1", "messages": [{"role": "user", "content": "Namaste"}]})
        self.assertEqual(resp["object"], "chat.completion")

        vecs = UnifiedEmbedder().embed([256, 10], dim=8)
        self.assertEqual(len(vecs), 2)
        self.assertGreaterEqual(CTCLoss().compute(10, 4), 0.0)
        self.assertEqual(AttentionDecoder().decode_tokens([1, 2]), [1, 2])
        self.assertEqual(ProsodyController().apply(1.1, 0.9)["pitch"], 1.1)

        reg = ToolRegistry()
        reg.register("echo", lambda x: x)
        self.assertEqual(reg.get("echo")("ok"), "ok")

    def test_pavdiffusion_image_generation(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out_file = Path(tmpdir) / "test_gen.png"
            res = pavrix.generate_image("Futuristic Indian semiconductor fab", out_path=str(out_file), width=32, height=32)
            self.assertEqual(res["format"], "png")
            self.assertTrue(out_file.exists())
            self.assertTrue(out_file.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))

            srv_res = handle_image_generation({"prompt": "Namaste", "out_path": str(Path(tmpdir) / "srv.png")})
            self.assertEqual(srv_res["data"][0]["format"], "png")
            self.assertEqual(cli_main(["image", "--prompt", "Pavrix", "--out", str(Path(tmpdir) / "cli.png")]), 0)

    def test_p1_p2_p3_p5_roadmap_pipelines(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            m1 = build_pav1()
            gen = m1.generate([1, 2, 3], max_new_tokens=3)
            self.assertEqual(len(gen), 6)
            ckpt = Path(tmpdir) / "pav1.json"
            m1.save_checkpoint(ckpt)
            loaded = m1.load_checkpoint(ckpt)
            self.assertEqual(loaded.config.vocab_size, 128_000)

        m7 = build_pav7()
        tool_res = m7.run_with_tools("Write Python code", ToolRegistry())
        self.assertTrue(tool_res["has_registry"])

        mm = MultimodalPipeline("hi").process("Namaste", audio_pcm=b"1234", num_image_patches=8)
        self.assertEqual(mm["vision_tokens"], 9)
        self.assertEqual(mm["asr"]["bytes"], 4)

        self.assertLess(sparsity_ratio(), 0.2)
        p70 = PaV70Pipeline()
        self.assertEqual(len(p70.encode_long_context_position([1.0, 0.0], position=900_000)), 2)
        self.assertEqual(p70.cluster_plan()["max_context"], 1_048_576)


if __name__ == "__main__":
    unittest.main()
