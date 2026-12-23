import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))

import pavrix
from pavrix import PavGuard, PavTok, QuantumBackend, agents
from pavrix.agents.vla import PavVLA
from pavrix.cli import main as cli_main
from pavrix.engine import ContinuousBatcher, PagedKVCache, quantize_fp8, quantize_int4, quantize_int8, speculative_decode
from pavrix.eval import run_eval
from pavrix.memory import retention_score
from pavrix.memory.crypto import decrypt_at_rest, encrypt_at_rest
from pavrix.server import (
    authenticate_oauth,
    authenticate_user,
    create_server,
    handle_completions,
    handle_embeddings,
    handle_search,
    register_user,
    verify_session_token,
)
from pavrix.memory.episodic import EpisodicMemory
from pavrix.memory.procedural import ProceduralMemory
from pavrix.memory.semantic import SemanticMemory
from pavrix.model.pav_phone import PavPhoneConfig
from pavrix.reasoning.explain import AuditTrace
from pavrix.reasoning.indic import prepare_native_indic_prompt
from pavrix.reasoning.think import PavThink
from pavrix.reasoning.verify import verify_artifact
from pavrix.research.continuous_learning import ReplayBuffer, ewc_penalty
from pavrix.research.federated import aggregate_deltas
from pavrix.research.self_improve import SelfImprovementLoop, generate_self_training_sample
from pavrix.training.data_loader import StreamingDataLoader
from pavrix.training.trainer import PaVTrainer, TrainerConfig
from pavrix.tools.executors.python import execute_python
from pavrix.tools.executors.web import LocalWebIndex, rank_best_answer


class TestNovelFeaturesAndCore(unittest.TestCase):
    def test_pavtok_roundtrip_and_train(self):
        tok = PavTok()
        tok.train(["Namaste भारत", "Namaste भारत"])
        text = "Namaste भारत"
        ids = tok.encode(text)
        self.assertEqual(tok.decode(ids), text)
        self.assertGreater(tok.fertility(text), 0.0)

    def test_pavmem_three_tiers(self):
        epi = EpisodicMemory()
        epi.add("sky130 adder", [1.0, 0.0])
        epi.add("drug egfr", [0.0, 1.0])
        self.assertEqual(epi.search([0.9, 0.1], top_k=1)[0].text, "sky130 adder")

        sem = SemanticMemory()
        sem.assert_fact("Pavrix", "built_by", "SoftBenderAI")
        self.assertEqual(len(sem.query(subject="Pavrix")), 1)

        proc = ProceduralMemory()
        proc.register_policy("chip", ["parse_spec", "emit_rtl", "verify"])
        self.assertEqual(len(proc.get_policy("chip")), 3)

    def test_pavguard_and_formal_safe(self):
        guard = PavGuard()
        self.assertTrue(guard.zero_telemetry)
        self.assertFalse(guard.check_command("rm -rf /", human_approved=True))
        self.assertTrue(guard.check_command("echo ok", human_approved=True))
        self.assertFalse(guard.verify_safety_proof("mkfs")["safe"])

    def test_ten_novel_features(self):
        cert = verify_artifact("verilog", "module adder(input a); endmodule")
        self.assertTrue(cert.passed)

        trace = AuditTrace(query="2+2")
        trace.add_step("Add integers", tools_used=["math"], confidence=0.99)
        self.assertEqual(len(trace.steps), 1)

        indic = prepare_native_indic_prompt("भारत में एआई")
        self.assertIsNone(indic["pivot_language"])
        self.assertGreater(indic["indic_ratio"], 0.8)

        self.assertIsNone(generate_self_training_sample("q", "a", 0.5))
        self.assertIsNotNone(generate_self_training_sample("q", "a", 0.9))

        avg = aggregate_deltas([[1.0, 3.0], [3.0, 5.0]])
        self.assertEqual(avg, [2.0, 4.0])

        phone = PavPhoneConfig()
        self.assertEqual(phone.max_ram_gb, 4)

        research = agents.get_agent("research")
        coder = research.spawn("code")
        self.assertEqual(coder.name, "code")

        vla = PavVLA()
        act = vla.predict_action("pick cup")
        self.assertEqual(len(act.joint_deltas), 6)

        qb = QuantumBackend("simulator")
        self.assertTrue(qb.status()["ready"])

    def test_cli_commands(self):
        self.assertEqual(cli_main(["tokenizer", "train"]), 0)
        self.assertEqual(cli_main(["serve", "--port", "8080"]), 0)
        self.assertEqual(cli_main(["eval", "--benchmark", "hindi_mmlu"]), 0)
        self.assertEqual(cli_main(["bench"]), 0)

    def test_engine_think_memory_and_eval(self):
        cache = PagedKVCache()
        cache.append(0, [1.0, 2.0])
        self.assertEqual(len(cache.pages[0]), 1)

        batcher = ContinuousBatcher(max_batch_size=2)
        batcher.enqueue("a")
        batcher.enqueue("b")
        batcher.enqueue("c")
        self.assertEqual(batcher.next_batch(), ["a", "b"])

        self.assertEqual(speculative_decode([10, 20, 30], [True, True, False]), [10, 20])
        q8, _ = quantize_int8([1.0, -1.0])
        q4, _ = quantize_int4([1.0, -1.0])
        self.assertEqual(q8, [127, -127])
        self.assertEqual(q4, [7, -7])

        thought = PavThink().reason("2+2")
        self.assertEqual(len(thought["trace"]), 2)
        self.assertGreater(retention_score(10.0, 1.0), retention_score(10.0, 10.0))
        self.assertTrue(execute_python("print('hi')")["safe"])
        self.assertEqual(run_eval("hindi_mmlu")["benchmark"], "hindi_mmlu")

        qfp8, _ = quantize_fp8([1.0, -1.0])
        self.assertEqual(len(qfp8), 2)
        blob = encrypt_at_rest(b"pavrix-secret", b"0123456789abcdef0123456789abcdef")
        self.assertEqual(decrypt_at_rest(blob, b"0123456789abcdef0123456789abcdef"), b"pavrix-secret")
        self.assertEqual(handle_completions({"prompt": "hi"})["object"], "text_completion")
        self.assertEqual(handle_embeddings({"input": "Namaste"})["object"], "list")

        buf = ReplayBuffer(capacity=2)
        buf.add({"id": 1})
        buf.add({"id": 2})
        buf.add({"id": 3})
        self.assertEqual([x["id"] for x in buf.sample(2)], [2, 3])
        self.assertGreater(ewc_penalty([1.0], [0.0], [2.0]), 0.0)

        idx = LocalWebIndex()
        idx.index_page(
            "https://softbenderai.tech",
            "Pavrix sovereign AI",
            title="Pavrix Home",
            tags=["Sovereign AI", "PaV-Engine"],
            outbound_links=["https://softbenderai.tech/docs"],
        )
        rich = idx.search_rich("sovereign", live=False)
        self.assertEqual(len(rich["results"]), 1)
        self.assertEqual(len(idx.search_rich("what is php", live=False)["results"]), 0)
        best = rank_best_answer(
            "what is php",
            [
                {"title": "Other", "extract": "short text"},
                {"title": "PHP", "extract": "PHP is a popular general-purpose scripting language for web development."},
            ],
        )
        self.assertEqual(best["title"], "PHP")
        self.assertIn("https://softbenderai.tech/docs", rich["related_links"])
        self.assertIn("Sovereign AI", rich["related_queries"])

        top_search = pavrix.search("PavTok Hindi")
        self.assertGreaterEqual(len(top_search["results"]), 1)
        self.assertEqual(handle_search({"query": "Pavrix"})["query"], "Pavrix")
        self.assertEqual(cli_main(["search", "--query", "PavTok"]), 0)

        with tempfile.TemporaryDirectory() as tmpdir:
            tok = PavTok()
            tok.train(["Namaste भारत", "Namaste भारत"])
            tok_path = str(Path(tmpdir) / "pavtok.json")
            tok.save(tok_path)
            loaded = PavTok.load(tok_path)
            self.assertEqual(loaded.decode(loaded.encode("Namaste भारत")), "Namaste भारत")

        batches = list(StreamingDataLoader(batch_size=2).iter_batches([[1, 2], [3, 4], [5, 6]]))
        self.assertEqual(len(batches), 2)
        epoch_logs = PaVTrainer(TrainerConfig()).train_epoch(batches)
        self.assertEqual(len(epoch_logs), 2)
        self.assertIsInstance(pavrix.model.build_pav1().predict_next_token([1, 2, 3]), int)

        loop = SelfImprovementLoop()
        self.assertFalse(loop.run_cycle("q", "a", 0.5))
        self.assertTrue(loop.run_cycle("q", "a", 0.95))

    def test_web_ui_login_required_and_chat(self):
        srv = create_server("127.0.0.1", 0)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            html = urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode("utf-8")
            self.assertIn("PAVRIX", html)
            self.assertIn("/favicon.png", html)
            logo_bytes = urllib.request.urlopen(f"http://127.0.0.1:{port}/logo.png").read()
            self.assertTrue(logo_bytes.startswith(b"\x89PNG\r\n\x1a\n"))
            fav_bytes = urllib.request.urlopen(f"http://127.0.0.1:{port}/favicon.png").read()
            self.assertTrue(fav_bytes.startswith(b"\x89PNG\r\n\x1a\n"))

            req_unauth = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/ask",
                data=json.dumps({"prompt": "hi", "mode": "chat"}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                urllib.request.urlopen(req_unauth)
            self.assertEqual(ctx.exception.code, 401)

            register_user("pavan", "secret123")
            token = authenticate_user("pavan", "secret123")
            self.assertEqual(verify_session_token(token), "pavan")

            g_tok = authenticate_oauth("google", "pavan@gmail.com")
            self.assertEqual(verify_session_token(g_tok), "pavan@gmail.com")
            a_tok = authenticate_oauth("apple", "pavan@icloud.com")
            self.assertEqual(verify_session_token(a_tok), "pavan@icloud.com")

            req_auth = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/ask",
                data=json.dumps({"prompt": "Namaste", "mode": "chat"}).encode("utf-8"),
                headers={"Content-Type": "application/json", "Cookie": f"pavrix_session={token}"},
                method="POST",
            )
            resp = json.loads(urllib.request.urlopen(req_auth).read().decode("utf-8"))
            self.assertEqual(resp["agent"], "general")

            req_att = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/ask",
                data=json.dumps(
                    {
                        "prompt": "Explain this image and file",
                        "mode": "chat",
                        "attachments": [
                            {"name": "cam.png", "type": "image/png", "data_url": "data:image/png;base64,AA=="},
                            {"name": "notes.txt", "type": "text/plain", "text": "hello pavrix"},
                        ],
                    }
                ).encode("utf-8"),
                headers={"Content-Type": "application/json", "Cookie": f"pavrix_session={token}"},
                method="POST",
            )
            resp_att = json.loads(urllib.request.urlopen(req_att).read().decode("utf-8"))
            self.assertEqual(len(resp_att["attachments_processed"]), 2)
            self.assertEqual(resp_att["attachments_processed"][0]["kind"], "image")
            self.assertEqual(resp_att["attachments_processed"][1]["kind"], "file")
        finally:
            srv.shutdown()
            srv.server_close()


if __name__ == "__main__":
    unittest.main()
