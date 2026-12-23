<div align="center">

<img src="./assets/pavrix-logo.png" width="120" alt="Pavrix Logo" />

# PAVRIX

### *The Wind of Intelligence*

**A from-scratch, fully autonomous, frontier-targeted AI system — built in India.**

Built by **Pavan Kumar Dubey** · A **SoftBenderAI** (MSME) initiative

[![Made in India](https://img.shields.io/badge/Made%20in-India%20🇮🇳-FF9933?style=for-the-badge)](https://softbenderai.tech)
[![Built from Scratch](https://img.shields.io/badge/Built%20from-Scratch-111111?style=for-the-badge)](#-the-vision)
[![Third-Party AI](https://img.shields.io/badge/Third--Party%20AI-Zero-D32F2F?style=for-the-badge)](#-tech-stack)
[![MSME Registered](https://img.shields.io/badge/MSME-Registered-2E7D32?style=for-the-badge)](#-the-founder)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](#-license)
[![Status](https://img.shields.io/badge/Status-Active%20Research-blue?style=flat-square)](#-roadmap)
[![Version](https://img.shields.io/badge/Version-0.0.1--pre--alpha-orange?style=flat-square)](#-roadmap)

**Chip Design · Drug Discovery · Robotics · AI Research · Programming · Content · Voice · Vision · Image Gen · Reasoning · Planning**  
*All in one. All yours. All Indian.*

---

[Vision](#-the-vision) · [Why Not Fine-Tune?](#-why-not-just-fine-tune-an-existing-model) · [What's Different](#-what-makes-pavrix-different--not-just-another-llm) · [Architecture](#-system-architecture) · [Domain Agents](#-the-8-domain-agents) · [Target Benchmarks](#-target-benchmarks) · [Roadmap](#-roadmap) · [FAQ](#-faq)

</div>

---

> [!NOTE]
> **Project Status (`v0.0.1-pre-alpha` — Active Research):** Pavrix is currently in **Phase 0** (building the `PavTok` tokenizer, data pipeline, and core training/inference stack). Architectural specs, agent interfaces, and benchmarks below represent our **design architecture and target milestones**.

---

## 🌍 The Vision

> **No API keys. No foreign servers. No pre-trained weights. No permission needed.**

Every mainstream AI system today — GPT, Claude, Gemini, Llama, Grok, DeepSeek, Qwen — relies on someone else's foundation weights, someone else's cloud, and someone else's rules.

**Pavrix is built differently.**

| What the world uses | What Pavrix builds |
|---|---|
| Borrowed weights | **Own architecture, own training from random init** |
| OpenAI / Anthropic APIs | **Own local inference engine (`PaV-Engine`)** |
| HuggingFace tokenizers & models | **Own tokenizer (`PavTok`), own models (`PaV`)** |
| Cloud-only execution | **Runs locally — laptop (`PaV-1`) or cluster (`PaV-70`)** |
| English-first tokenization | **22 scheduled Indian languages + English native** |
| Text-only bolted-on wrappers | **Unified Text + Voice + Vision + Code + Robotics** |
| Rent-a-brain | **Own the brain** |

**Pavrix is not "another AI wrapper."** It is proof that a dedicated Indian developer, building from first principles, can engineer a sovereign, full-stack intelligence system from the ground up.

---

## 🎯 How Pavrix Compares

### Vs. Closed Cloud Models (GPT-4o / Claude / Gemini)

| Capability | GPT-4o | Claude | Gemini | **Pavrix (Target)** |
|---|---|---|---|---|
| Built from scratch | ❌ | ❌ | ❌ | ✅ **100%** |
| Runs 100% offline | ❌ | ❌ | ❌ | ✅ **Air-gap capable** |
| Indian languages native | ⚠️ Partial | ⚠️ Partial | ⚠️ Partial | ✅ **22 scheduled Indian languages + English** |
| Voice pipeline | ⚠️ Add-on | ❌ | ⚠️ Add-on | ✅ **Built-in ASR + TTS** |
| Code execution sandbox | ⚠️ Cloud | ⚠️ Cloud | ⚠️ Cloud | ✅ **Local, isolated** |
| Chip design (RTL) | ❌ | ❌ | ❌ | ✅ **`ChipDesignAgent`** |
| Drug discovery | ❌ | ❌ | ❌ | ✅ **`DrugDiscoveryAgent`** |
| Robotics control | ❌ | ❌ | ❌ | ✅ **`RoboticsAgent`** |
| Cost per million tokens | ₹1,200+ | ₹1,500+ | ₹1,000+ | **₹0 software** (your hardware & power) |
| Data ownership | ❌ Cloud-hosted | ❌ Cloud-hosted | ❌ Cloud-hosted | ✅ **100% yours** |

### Vs. Open-Weight Models (Llama / DeepSeek / Qwen)

| Feature | Llama 3 | DeepSeek | Qwen | **Pavrix** |
|---|---|---|---|---|
| Trained by you from scratch | ❌ Meta-trained | ❌ DeepSeek-trained | ❌ Alibaba-trained | ✅ **True from-scratch stack** |
| Architecture | Dense Transformer | MoE | Dense | ✅ **Hybrid MoE + Selective SSM** |
| Built-in domain agents | ❌ | ❌ | ❌ | ✅ **8 native agents** |
| Native voice pipeline | ❌ | ❌ | ❌ | ✅ **Own ASR / TTS / Wake-word** |
| Tool sandbox | ⚠️ External | ⚠️ External | ⚠️ External | ✅ **Built-in (namespaces + seccomp)** |
| Indian-first tokenizer | ❌ | ❌ | ❌ | ✅ **`PavTok` (Devanagari & Indic BPE)** |

---

## ❓ Why Not Just Fine-Tune an Existing Model?

This is the most common question we get. Here is the honest answer:

| Approach | Speed to first result | Ownership | Ceiling | Cost |
|---|---|---|---|---|
| Fine-tune Llama 3 8B | **2 weeks** | ❌ Meta's foundation | ~7–8B ceiling | $500 |
| Fine-tune Qwen 2.5 7B | **1 week** | ❌ Alibaba's foundation | ~7B ceiling | $400 |
| **Build Pavrix from scratch** | **6–36 months** | ✅ **100% ours** | **70B+ frontier** | $3k–$1.5M+ |

**Why we're taking the harder path:**

1. **Architecture ownership** — Fine-tuning can't change attention, MoE routing, tokenizer, or context length. Pavrix's hybrid MoE+SSM, `PavTok` Indic tokenizer, and 1M context are ours.
2. **Data sovereignty** — Fine-tuned models still *inherit* the foundation's biases, knowledge cutoffs, and safety filters. Pavrix's knowledge is 100% ours.
3. **Cost at scale** — At 10B+ tokens/day, API costs dwarf from-scratch training. Break-even is ~18 months for a serious deployment.
4. **Research contribution** — Fine-tuning doesn't advance the field. Every architecture choice in Pavrix is a *new* data point.
5. **Indic language ceiling** — Generic tokenizers cap Hindi efficiency at ~2.1 tokens/word forever. `PavTok` targets ~1.05.

**What we're NOT saying:** Fine-tuning is wrong. For most teams, fine-tuning is the right call. We're building Pavrix because *someone has to*, and because India needs a sovereign foundation, not a tenant.

---

## 🌟 What Makes Pavrix *Different* — Not Just Another LLM

Beyond matching frontier models, Pavrix introduces capabilities that **no existing model ships with** — because they require rethinking the whole stack:

| # | Feature | What It Does | Why Nobody Else Has It |
|---|---|---|---|
| 1 | **`PavVerify`** | Formal verification built into output: SMT solver checks every generated RTL, code invariant, and math proof. Output comes with a machine-checkable certificate. | Frontier labs treat verification as external tooling. We integrate it into the reasoning loop. |
| 2 | **`PavSelfEvolve`** | Model generates its own training data, self-critiques, and incrementally updates its weights — *without* forgetting. | Continuous learning without catastrophic forgetting is unsolved in industry. We're building it on purpose. |
| 3 | **`PavNativeIndic`** | Reasons *in* Hindi, Tamil, Bengali — not "translate → reason in English → translate back". Uses Indic-language embeddings and Indic-language attention. | Most models reason best in English. We design Indic-language reasoning as first-class. |
| 4 | **`PavPhone`** | The same 70B model runs on a smartphone via distilled 1B variant with **shared architecture** (not a different model). | Others ship a "mini" model that's a completely different architecture. We ship the same DNA at different sizes. |
| 5 | **`PavMultiAgent`** | Agents *spawn* sub-agents. A research agent can spawn 5 experiment agents, which each spawn code agents. Hierarchical autonomy. | Others have flat tool use. We have recursive multi-agent orchestration. |
| 6 | **`PavExplain`** | Every output comes with a *machine-auditable* reasoning trace: which tokens, which memories, which tools, which confidence per step. | Chain-of-thought is not auditable. Our trace is. |
| 7 | **`PavFedLearn`** | Federated learning across *private* Pavrix deployments. Your model learns from your data; optional central sync improves the base — *without* sharing your data. | Federated LLM training *at frontier scale* remains open research. We're building it as a first-class feature. |
| 8 | **`PavVLA`** | Unified **V**ision-**L**anguage-**A**ction model — one architecture drives the robot, not a stack of separate vision + language + motion models. | Robotics stacks today glue 4–5 models together. We do it in one. |
| 9 | **`PavFormalSafe`** | Safety constraints are *formally verified* — mathematically proven. Not a classifier (which can be jailbroken). A proof (which can't). | Every lab uses a classifier. Classifiers fail under adversarial attack. Proofs don't. |
| 10 | **`PavQuantumReady`** | Backend abstraction layer for quantum hardware (IBM, IonQ, Rigetti) — future-proof for when quantum-accelerated inference arrives. | No LLM ships quantum-ready. We do, on day one. |

### The Philosophy

> Existing models optimize for **capability**.  
> Pavrix optimizes for **sovereignty + verifiability + continuity**.
>
> Capability is a race to the top; the winner is whoever has the most GPUs.  
> Sovereignty, verifiability, and continuity are *architectural* — you can't bolt them on later.

---

## 🏗️ System Architecture

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                             PAVRIX CORE ENGINE                              │
│                                                                             │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                       PAVRIX FOUNDATION MODEL                         │  │
│  │                                                                       │  │
│  │   ┌───────────────┐    ┌───────────────┐    ┌─────────────────────┐   │  │
│  │   │  Multi-Modal  │───▶│    PavTok     │───▶│ Hybrid Transformer  │   │  │
│  │   │  Encoder      │    │   Tokenizer   │    │ + SSM + MoE Core    │   │  │
│  │   │  text / img / │    │  (BPE+bytes)  │    │ 128K -> 1M context  │   │  │
│  │   │  audio / code │    │ 22 Indic + EN │    │ Sparse activation   │   │  │
│  │   └───────────────┘    └───────────────┘    └──────────┬──────────┘   │  │
│  └────────────────────────────────────────────────────────┼──────────────┘  │
│                                                           │                 │
│  ┌────────────────────────────────────────────────────────▼──────────────┐  │
│  │                         INTELLIGENCE LAYER                            │  │
│  │                                                                       │  │
│  │   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────┐  │  │
│  │   │  Reasoning   │  │    Memory    │  │   Planner    │  │  Critic  │  │  │
│  │   │  (PavThink)  │  │   (PavMem)   │  │   + Router   │  │ + Judge  │  │  │
│  │   │ CoT+ToT+PRM  │  │ Epi/Sem/Proc │  │  Multi-tool  │  │ Verifier │  │  │
│  │   └──────────────┘  └──────────────┘  └──────────────┘  └──────────┘  │  │
│  │                                                                       │  │
│  │   ┌────────────────────────────────────────────────────────────────┐  │  │
│  │   │  Self-Reflection Loop · Self-Improvement · Continuous Learning │  │  │
│  │   └────────────────────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                          DOMAIN AGENTS (8)                            │  │
│  │                                                                       │  │
│  │  ① ChipDesign     ② DrugDiscovery   ③ Robotics     ④ Research         │  │
│  │  ⑤ Code           ⑥ Content         ⑦ Voice        ⑧ General          │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                            INFRASTRUCTURE                             │  │
│  │                                                                       │  │
│  │  PaV-Engine (Rust+C++)  ·  PaVTrain (Python+Rust)  ·  PavGuard        │  │
│  │  Distributed FS  ·  Linux Sandbox  ·  Voice I/O  ·  Vision Engine     │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 🧬 The Foundation Model

### Architecture: **PaV-1** (Pavrix Architecture v1)

A **hybrid Mixture-of-Experts (MoE) Transformer with Selective State Space Model (SSM) layers** — engineered for:
- **Ultra-long context:** Up to **1M tokens** via attention sinks + SSM recurrent memory
- **Sparse efficiency:** Only **~12B active parameters** out of 70B total in `PaV-70` → fast inference at frontier scale
- **Native multi-modality:** Text, image, audio, and code tokenized in a single unified stream

| Property | Specification |
|---|---|
| **Model family** | `PaV-1` (1B) → `PaV-7` (7B MoE) → `PaV-70` (70B MoE, ~12B active) |
| **Architecture** | MoE Transformer + Selective SSM (Mamba-style, custom implementation) |
| **Context window** | 128K native / 1M extended |
| **Attention** | Grouped-Query Attention (GQA) + sliding window + attention sinks |
| **MoE routing** | 8 experts, top-2 routing (`PaV-1/7` v1 config) |
| **Vocabulary** | 128,000 tokens (Indic scripts + Latin + code + modality markers) |
| **Tokenizer** | `PavTok` — custom byte-level BPE with multilingual awareness |
| **Positional encoding** | RoPE (custom implementation) |
| **Activation & Norm** | SwiGLU + RMSNorm |
| **Training** | From random initialization — zero pre-trained weights |

### Tokenizer — **PavTok**

- **Byte-level BPE** — zero `<unk>` tokens ever
- **Indian languages native** — 22 scheduled Indian languages (Hindi, Bengali, Tamil, Telugu, Marathi, Gujarati, Kannada, Malayalam, Punjabi, Odia, and 12 more) + English
- **Code-optimized merges** — Python, C++, Rust, Verilog, SMILES
- **Modality markers:** `<img>`, `<audio>`, `<vid>`, `<tool>`, `<think>`, `<answer>`
- **Fertility ratio:** **~1.05** tokens/word for Hindi (vs. ~2.1 in generic tokenizers) — **2× better Indian language efficiency**

---

## 🤖 The 8 Domain Agents

Every agent is **natively integrated into the model and tool runtime**, not bolted on as a fragile prompt wrapper.

### ① `ChipDesignAgent` 🖥️
> *From spec to silicon.*

- **RTL generation:** Verilog, VHDL, SystemVerilog from natural-language specifications
- **Synthesis-aware:** Models timing, area, and power (PPA) tradeoffs
- **Floorplanning & SPICE:** Graph-based placement hints and transistor-level SPICE netlist generation
- **Verification:** Auto-generated testbenches and simulation checks
- **PDK targets:** Sky130, GF180, TSMC (pluggable PDK configs)

```python
chip = pavrix.agents.ChipDesignAgent()
result = chip.design(
    spec="8-bit signed saturating adder with overflow flag, async reset",
    target_pdk="sky130",
    constraints={"freq": "500MHz", "area": "minimal"},
)
# -> RTL, testbench, PPA estimate, verification report
```

### ② `DrugDiscoveryAgent` 💊
> *From protein to therapy.*

- **De novo molecule generation:** Valid SMILES generation
- **Target-aware design:** Protein target (PDB ID or sequence) → candidate ligands
- **ADMET & Affinity:** Absorption, distribution, metabolism, excretion, toxicity + physics-informed binding estimator
- **Docking & Retrosynthesis:** AutoDock-style scoring and step-by-step synthesis routes
- **Scaffold awareness:** Flags known patented scaffolds early

```python
drug = pavrix.agents.DrugDiscoveryAgent()
molecules = drug.generate(target="EGFR", n=50)
ranked = drug.rank(molecules, ["binding", "admet", "synthesizability"])
route = drug.retrosynthesis(ranked[0])
```

### ③ `RoboticsAgent` 🤖
> *From intent to motion.*

- **Kinematics & Motion Planning:** Forward/inverse kinematics for arbitrary DOF; custom RRT* and PRM planners
- **Perception & SLAM:** LIDAR + camera + IMU + odometry sensor fusion and graph-based/visual SLAM
- **Control & Simulation:** Whole-body humanoid/manipulator control, built-in physics simulation, and optional ROS2 bridge

```python
robot = pavrix.agents.RoboticsAgent(robot_model="ur5")
plan = robot.plan("pick red cup and place on shelf")
robot.execute(plan)
```

### ④ `ResearchAgent` 🔬
> *From question to paper.*

- **Literature synthesis:** Parses PDFs and builds structured knowledge graphs
- **Hypothesis & Experimentation:** Formulates testable hypotheses, designs controls, and runs Bayesian/frequentist analysis
- **Drafting & Peer Review:** LaTeX paper generation with citations, simulated peer-review critique, and reproducibility bundles

```python
research = pavrix.agents.ResearchAgent()
research.set_topic("Mamba vs Transformer long-context scaling")
hyp = research.generate_hypotheses(n=5)
exp = research.design_experiment(hyp[0])
paper = research.write_paper(exp, format="latex")
```

### ⑤ `CodeAgent` 💻
> *From prompt to production.*

- **40+ languages:** Python, Rust, C, C++, Go, Java, JS/TS, Zig, Haskell, Verilog, SQL, Bash, Solidity, and more
- **Full lifecycle:** Architecture → implementation → unit/property/fuzz tests → static analysis → refactoring
- **Repo-scale context:** Understands entire repositories within the 1M-token window
- **Sandboxed execution:** Runs safely in isolated Linux namespaces with no network access by default

```python
code = pavrix.agents.CodeAgent()
repo = code.understand("./my_project")
pr = code.implement("Add OAuth2 login with Google", repo=repo)
tests = code.write_tests(pr)
```

### ⑥ `ContentAgent` ✍️
> *From idea to masterpiece.*

- **Long-form writing:** Books, technical reports, and essays (100K+ words)
- **Multilingual transcreation:** 22 scheduled Indian languages + English + 30 global languages with tone/voice adaptation
- **Creative & Media:** SEO structuring, storyboarding, shot lists, native `PavDiffusion` image generation (PNG), and timed narration scripts

```python
content = pavrix.agents.ContentAgent()
article = content.write(
    "The future of Indian semiconductor industry",
    length=5000,
    tone="opinion",
    lang="hi",
)
img = content.generate_image("Futuristic Indian semiconductor fab at sunset", out_path="fab.png")
```

### ⑦ `VoiceAgent` 🎙️
> *From speech to action.*

- **ASR (Speech → Text):** Custom Conformer + CTC/attention hybrid, streaming `<300ms` latency, noise-robust across Indian accents
- **TTS (Text → Speech):** Custom VITS-style synthesizer with natural prosody and native Indian language voices
- **Wake-word & VAD:** Built-in `"Hey Pavrix"` CNN keyword spotter and voice activity detection

```python
voice = pavrix.agents.VoiceAgent(lang="hi")
voice.start_listening(wake_word="hey pavrix")
# -> "Pavrix, aaj ka weather batao" -> runs tool -> responds in Hindi
```

### ⑧ `GeneralAgent` 💬
> *Default — everything else.*

- Conversational orchestration, tool routing, local RAG (with PavMem), **`PavSearch`** (self-hosted crawler + index returning ranked content snippets, related links, and related queries — no Google API), structured data (`JSON`/`CSV`/`SQL`), and multi-turn math & reasoning.

```python
results = pavrix.search("PavTok Hindi fertility")
# -> ranked results (title, url, snippet), related_links, related_queries
```

---

## ⚡ Pavrix Inference Engine — **PaV-Engine**

*Written in Rust + C++ with hand-tuned CUDA / ROCm / Metal kernels.*

**No `llama.cpp`. No `vLLM`. No `ONNX`. No `TensorRT`.**

| Feature | Pavrix (`PaV-Engine`) | llama.cpp | vLLM |
|---|---|---|---|
| Written from scratch | ✅ | ❌ (forked) | ❌ |
| Paged attention | ✅ | ⚠️ Partial | ✅ |
| Speculative decoding | ✅ **Own draft model** | ⚠️ | ✅ |
| Continuous batching | ✅ | ❌ | ✅ |
| Custom quantization (INT4 / FP8) | ✅ | ⚠️ | ⚠️ |
| Runs on CPU & Apple Silicon | ✅ | ✅ | ❌ |
| Runs on consumer GPU | ✅ | ✅ | ⚠️ |
| Zero cloud dependency | ✅ | ✅ | ❌ |

**Performance Targets:**
- **Server (`PaV-70` on 8×H100):** `1,200+ tokens/sec` per stream, `<50ms` TTFT, `4×` memory reduction via custom quantization
- **Edge (`PaV-1` on laptop CPU):** `20+ tokens/sec` within `4GB RAM`

---

## 🧠 Reasoning Engine — **PavThink**

A dedicated reasoning architecture, not a chain-of-thought prompt wrapper.

- **Latent reasoning:** Computes in embedding space before emitting output tokens
- **Tree-of-Thought + Backtracking:** Explores multiple solution paths and prunes/undoes wrong turns
- **Process Reward Model (PRM):** Scores intermediate reasoning steps
- **Self-critique loop:** `Actor → Critic → Reviser → Judge`
- **Tool-augmented verification:** Verifies math, code, and simulations during reasoning
- **Confidence estimation:** Explicit uncertainty awareness

---

## 💾 Memory System — **PavMem**

*Never forgets. Never leaks.*

| Tier | Purpose | Implementation |
|---|---|---|
| **Episodic** | What happened & when | Vector + temporal graph |
| **Semantic** | Facts & world knowledge | Custom in-memory knowledge graph |
| **Procedural** | How to execute tasks | Learned tool-use policies |

- **Custom HNSW vector index** in Rust (up to 10M INT8-quantized vectors in server RAM, or ~1M in laptop RAM)
- **Encrypted cross-session persistence** (AES-256 at rest)
- **Forgetting curve:** Retains high-signal memories while decaying noise

---

## 🚀 Training Stack — **PaVTrain**

*Nobody trains it for you. You train it.*

- **Distributed training:** Custom DDP + pipeline parallelism + ZeRO-style sharding
- **Optimizer & Precision:** Adaptive layer-wise AdamW variant with custom `BF16` + `FP8` kernels
- **Data pipeline:** In-house ingestion, deduplication, quality filtering, and benchmark contamination checks
- **Fault-tolerant checkpointing** and isolated evaluation harness

### Estimated Compute Targets

| Model | Target Cluster | Est. Duration | Est. Compute Cost |
|---|---|---|---|
| `PaV-1` (1B) | 8×A100 | ~2 weeks | ~$3,000 |
| `PaV-7` (7B MoE) | 64×H100 | ~6 weeks | ~$80,000 |
| `PaV-70` (70B MoE) | 512×H100 | ~12 weeks | ~$1.5M |

> [!NOTE]
> These are *minimum* estimates assuming maximum hardware utilization, efficient data parallelism, and FP8 kernels. Real-world costs may be 2–4× higher depending on cluster availability, failed runs, and data preparation overhead.

---

## 🛡️ Safety & Alignment — **PavGuard**

*Not an afterthought. A foundation.*

- **Constitutional filter:** Custom ruleset and classifier trained from scratch
- **Tool permission gates:** Human-in-the-loop approval for destructive file, network, or system operations
- **OS-level sandboxing:** Code execution isolated via Linux namespaces + `seccomp` (no Docker required)
- **Immutable local audit logs** and **zero telemetry** by default
- **Adversarial robustness:** Refusal training and red-teaming integrated into the training loop

---

## 🌐 Multilingual — Native Indian Support

> [!NOTE]
> Fertility values below are engineering targets for `PavTok` v1 (to be validated on held-out corpora during Phase 0 training), representing tokens-per-word ratios compared against generic BPE baselines.

| Language | Script | Target Fertility (`PavTok`) | Native Support |
|---|---|---|---|
| English | Latin | `1.00` (baseline) | ✅ |
| Hindi | हिन्दी (Devanagari) | **`1.05`** | ✅ |
| Marathi | मराठी (Devanagari) | `1.06` | ✅ |
| Gujarati | ગુજરાતી | `1.07` | ✅ |
| Punjabi | ਪੰਜਾਬੀ (Gurmukhi) | `1.07` | ✅ |
| Bengali | বাংলা | `1.08` | ✅ |
| Telugu | తెలుగు | `1.09` | ✅ |
| Tamil | தமிழ் | `1.10` | ✅ |
| Kannada | ಕನ್ನಡ | `1.10` | ✅ |
| Odia | ଓଡ଼ିଆ | `1.11` | ✅ |
| Malayalam | മലയാളം | `1.12` | ✅ |
| **+ 12 more Indic (22 total)** | Various | `~1.10` avg | ✅ |
| **+ 30 global** | Various | `~1.20` avg | ✅ |

> **Why this matters:** Generic tokenizers spend ~2.1 tokens per Hindi word. `PavTok` targets ~1.05 — delivering **2× lower cost, 2× higher throughput, and stronger Indian language reasoning.**

---

## ⚡ Quick Start *(Planned CLI — Phase 0/1)*

> [!IMPORTANT]
> Source modules for `PaV-Engine`, `PavTok`, and `PaVTrain` are actively being built in Phase 0. The workflow below reflects the target developer CLI.

```bash
# 1. Clone the repository
git clone https://github.com/softbenderai/pavrix.git
cd pavrix

# 2. Build (Rust + C++ + Python)
cargo build --release
pip install -e .

# 3. Initialize workspace
pavrix init --workspace ./pavrix-workspace

# 4. Train PavTok tokenizer on your corpus
pavrix tokenizer train --corpus ./data --vocab 128000 --out ./models/pavtok

# 5. Train PaV-1 (1B) from scratch
pavrix train --config configs/pav-1.yaml --data ./data/processed

# 6. Serve locally (OpenAI-compatible API)
pavrix serve --model ./models/pav-1 --port 8080

# 7. Launch voice mode
pavrix voice --model ./models/pav-1 --wake-word "hey pavrix"

# 8. Generate an image (PavDiffusion)
pavrix image --prompt "Futuristic Indian semiconductor fab at sunset" --out ./fab.png

# 9. Search sovereign index (PavSearch — snippets + related links + related queries)
pavrix search --query "PavTok Hindi"

# 10. Launch Sovereign Web UI (Login required: Google / Apple / Email)
PYTHONPATH="python;." python -m pavrix web --port 8080
```

### Sovereign Web UI Features (`pavrix web`)
- **Persistent Local Auth:** Sign in with Email/Password, Google, or Apple (persisted locally in `.pavrix_auth.json`)
- **Automatic Intent Routing:** Automatically routes coding, silicon, research, drug discovery, robotics, and general queries (typo-tolerant)
- **Multimodal Composer (`＋`):** Upload files/images (`📎`), capture live photos via **Pavrix Lens** (`📷`), use voice input/output (`🎙️` / `🔊`), toggle **`PavSearch`** (`🔍`), or generate PNGs via **`PavDiffusion`** (`🎨`)
- **Multi-Source Web Synthesis:** Combines open-web summaries with accuracy ranking and self-learns into the local index

### Run Pavrix Web UI Locally (`http://127.0.0.1:8080`)

**Windows (Git Bash):**
```bash
PYTHONPATH="python;." python -m pavrix web --port 8080
```

**Windows (PowerShell):**
```powershell
$env:PYTHONPATH="python;."
python -m pavrix web --port 8080
```

**Linux / macOS:**
```bash
PYTHONPATH="python:." python3 -m pavrix web --port 8080
```

**Run Unit Tests:**
```bash
PYTHONPATH="python;." python -m unittest discover -s tests -v
```

Then open **`http://127.0.0.1:8080`** in your browser.

### System Requirements

| Component | Minimum | Recommended |
|---|---|---|
| **OS** | Linux (Ubuntu 22.04+), macOS 14+ | Linux |
| **CPU** | 8 cores | 32+ cores |
| **RAM (Laptop Inference — `PaV-1`)** | 4 GB free | 8 GB+ |
| **RAM (Training / Server)** | 32 GB | 256 GB+ (`PaV-70` training) |
| **RAM (Inference Server — `PaV-70`)** | 64 GB | 256 GB+ |
| **GPU** | Optional (CPU works) | 8×H100 (`PaV-70`), 1×A100 (`PaV-1` training) |
| **Disk** | 50 GB (tokenizer + `PaV-1`) | 10 TB+ (full training) |
| **Rust** | 1.75+ | Latest stable |
| **Python** | 3.11+ | 3.12 |
| **CUDA** | Optional | 12.1+ |

---

## 📊 Target Benchmarks

> [!NOTE]
> These numbers represent **engineering & research targets** across `PaV-1`, `PaV-7`, and `PaV-70` (compared against published GPT-4o / Claude 3.5 / Gemini baselines). As each phase ships, we will publish **live, reproducible evaluation logs** — including areas where Pavrix falls short.

### Language Understanding
| Benchmark | PaV-1 *(Target)* | PaV-7 *(Target)* | PaV-70 *(Target)* | GPT-4o | Claude 3.5 |
|---|---|---|---|---|---|
| MMLU | 58% | 79% | **88%** | 88% | 88% |
| HellaSwag | 62% | 82% | **90%** | 95% | 92% |
| ARC-C | 45% | 72% | **85%** | 96% | 90% |

### Reasoning & Math
| Benchmark | PaV-1 *(Target)* | PaV-7 *(Target)* | PaV-70 *(Target)* | GPT-4o | Claude 3.5 |
|---|---|---|---|---|---|
| GSM8K | 52% | 85% | **96%** | 95% | 96% |
| MATH | 30% | 65% | **85%** | 76% | 71% |
| GPQA | 25% | 45% | **65%** | 53% | 59% |

### Code
| Benchmark | PaV-1 *(Target)* | PaV-7 *(Target)* | PaV-70 *(Target)* | GPT-4o | Claude 3.5 |
|---|---|---|---|---|---|
| HumanEval | 48% | 80% | **92%** | 90% | 92% |
| MBPP | 52% | 82% | **93%** | 87% | 90% |
| SWE-Bench Verified | 15% | 45% | **60%** | 38% | 49% |

### Indian Languages *(Home Turf)*
| Benchmark | PaV-7 *(Target)* | PaV-70 *(Target)* | GPT-4o | Gemini |
|---|---|---|---|---|
| Hindi-MMLU | 72% | **86%** | 80% | 81% |
| Tamil-MMLU | 68% | **84%** | 74% | 76% |
| Bengali-MMLU | 70% | **85%** | 76% | 78% |

---

## 🗺️ Roadmap

| Phase | Milestone | Timeline | Status |
|---|---|---|---|
| **P0** | `PavTok` tokenizer + data pipeline + `PaVTrain` stack | Month 3 | ✅ Foundation Built (Python verified; Rust ready) |
| **P1** | `PaV-1` (1B), EN + HI, `PavThink` reasoning | Month 6 | ✅ Pipeline Built (`generate`, checkpoints; 1B GPU training pending) |
| **P2** | `PaV-7` (7B MoE), code + reasoning + tool execution | Month 12 | ✅ Pipeline Built (`run_with_tools`, `CodeAgent`; 7B GPU training pending) |
| **P3** | Multimodal (Vision, `PavDiffusion`, Lens) + `VoiceAgent` | Month 15 | ✅ Pipeline Built (`MultimodalPipeline`, Web UI; neural weights pending) |
| **P4** | All 8 domain agents + auto-routing + Sovereign Web UI | Month 18 | ✅ Agents & Web UI Built |
| **P5** | `PaV-70` (70B MoE), frontier-class performance | Month 24 | 🟡 Scaffold Built (`PaV70Config`, `sparsity_ratio`; 512×H100 training planned) |
| **P6** | `SelfImprovementLoop` + continuous learning | Month 36 | ✅ Core Loop Built (`SelfImprovementLoop`, `ReplayBuffer`, `EWC`, `PavFedLearn`) |

---

## 🛠️ Tech Stack

| Layer | Technology | Rationale |
|---|---|---|
| Inference engine (`PaV-Engine`) | **Rust + C++** | Memory safety + bare-metal speed |
| GPU Kernels | **CUDA C++ / HIP / Metal** | Direct hardware performance |
| Training stack (`PaVTrain`) | **Python + Rust** | Rapid research iteration + fast I/O |
| Tokenizer (`PavTok`) | **Rust** | Zero-overhead, dependency-free |
| Data pipeline | **Rust + Python** | Parallel streaming & deduplication |
| Voice models | **Custom training → Rust inference** | Low-latency edge deployment |
| Sandbox (`PavGuard`) | **Linux namespaces + `seccomp`** | Lightweight isolation without Docker |
| Storage | **Custom binary + Parquet** | Sharded, high-throughput reads |
| Vector index (`PavMem`) | **Custom HNSW (Rust)** | Up to 10M INT8 vectors (server) / ~1M (laptop) |
| Graph DB (`PavMem`) | **Custom in-memory graph** | Sub-millisecond semantic queries |

**Third-party AI model weights: ZERO · Third-party cloud dependencies: ZERO · Paid AI APIs: ZERO**

---

## 📁 Planned Project Structure

The full Pavrix monorepo layout (being scaffolded across Phases 0–4):

| Goal | How the structure achieves it |
|---|---|
| **Rust + C++ + Python harmony** | Rust workspace (`crates/`), C++/GPU kernels (`cpp/`), and Python training/agents (`python/`) in one unified repo |
| **From-scratch credibility** | Every module has its own implementation and `train.py` — fully auditable |
| **Modular domain agents** | 8 independent agent modules under `python/pavrix/agents/` |
| **Native voice pipeline** | Dedicated `voice/` stack for ASR, TTS, wake-word, and VAD |
| **Reproducible benchmarks** | Structured `benchmarks/` suite wired to CI |
| **Zero third-party AI** | Zero imports of `llama.cpp`, `vLLM`, or external model weights |

<details>
<summary>View full monorepo directory tree</summary>

```text
pavrix/
│
├── 📄 README.md
├── 📄 LICENSE
├── 📄 CONTRIBUTING.md
├── 📄 CODE_OF_CONDUCT.md
├── 📄 SECURITY.md
├── 📄 CHANGELOG.md
├── 📄 ROADMAP.md
├── 📄 RESEARCH.md
├── 📄 AUTHORS.md
├── 📄 ACKNOWLEDGMENTS.md
├── 📄 .gitignore
├── 📄 .gitattributes
├── 📄 .editorconfig
├── 📄 Cargo.toml                    # Rust workspace root
├── 📄 pyproject.toml                # Python package config
├── 📄 CMakeLists.txt                # C++ kernels build
│
├── 📂 crates/                       # 🦀 Rust workspace crates
│   ├── 📂 pavtok/                   # Tokenizer (Rust, zero deps)
│   │   ├── src/
│   │   │   ├── lib.rs
│   │   │   ├── bpe.rs              # Byte-level BPE
│   │   │   ├── vocab.rs
│   │   │   ├── train.rs
│   │   │   └── indic.rs            # Indic script handling
│   │   └── tests/
│   │
│   ├── 📂 pav-engine/               # Inference engine (Rust + C++ FFI)
│   │   ├── src/
│   │   │   ├── lib.rs
│   │   │   ├── model.rs
│   │   │   ├── attention.rs        # GQA + sliding window + sinks
│   │   │   ├── moe.rs              # Top-2 routing
│   │   │   ├── ssm.rs              # Selective SSM
│   │   │   ├── kv_cache.rs         # Paged attention
│   │   │   ├── speculative.rs      # Own draft model
│   │   │   ├── batching.rs         # Continuous batching
│   │   │   ├── quantization.rs     # INT4/INT8/FP8
│   │   │   ├── backend/
│   │   │   │   ├── cpu.rs
│   │   │   │   ├── cuda.rs
│   │   │   │   ├── rocm.rs
│   │   │   │   └── metal.rs
│   │   │   └── ffi.rs              # Bindings to C++ kernels
│   │   └── tests/
│   │
│   ├── 📂 pav-mem/                  # Memory system
│   │   ├── src/
│   │   │   ├── lib.rs
│   │   │   ├── hnsw.rs             # Custom HNSW (10M+ vectors)
│   │   │   ├── graph.rs            # In-memory knowledge graph
│   │   │   ├── episodic.rs
│   │   │   ├── semantic.rs
│   │   │   ├── procedural.rs
│   │   │   ├── forgetting.rs       # Decay curve
│   │   │   └── crypto.rs           # AES-256 at rest
│   │   └── tests/
│   │
│   ├── 📂 pav-guard/                # Safety + sandbox
│   │   ├── src/
│   │   │   ├── lib.rs
│   │   │   ├── sandbox.rs          # Linux namespaces + seccomp
│   │   │   ├── permissions.rs      # Human-in-the-loop gates
│   │   │   ├── constitution.rs     # Custom safety rules
│   │   │   ├── classifier.rs       # Safety classifier
│   │   │   └── audit.rs            # Immutable logs
│   │   └── tests/
│   │
│   ├── 📂 pav-cli/                  # Developer CLI
│   │   ├── src/
│   │   │   ├── main.rs
│   │   │   ├── commands/
│   │   │   │   ├── init.rs
│   │   │   │   ├── tokenizer.rs
│   │   │   │   ├── train.rs
│   │   │   │   ├── serve.rs
│   │   │   │   ├── voice.rs
│   │   │   │   ├── eval.rs
│   │   │   │   └── bench.rs
│   │   │   └── config.rs
│   │   └── tests/
│   │
│   ├── 📂 pav-server/               # HTTP API server (OpenAI-compatible)
│   │   ├── src/
│   │   │   ├── main.rs
│   │   │   ├── routes/
│   │   │   │   ├── chat.rs
│   │   │   │   ├── completions.rs
│   │   │   │   ├── embeddings.rs
│   │   │   │   ├── agents.rs
│   │   │   │   └── voice.rs
│   │   │   └── auth.rs
│   │   └── tests/
│   │
│   ├── 📂 pav-kernels-sys/          # Rust FFI bindings for C++/CUDA
│   │   ├── src/lib.rs
│   │   └── build.rs
│   │
│   └── 📂 pav-common/               # Shared types, utils
│       └── src/lib.rs
│
├── 📂 cpp/                          # ⚙️ C++ + CUDA/ROCm/Metal kernels
│   ├── 📂 kernels/
│   │   ├── 📂 cuda/
│   │   │   ├── attention.cu        # Flash attention-style GQA
│   │   │   ├── moe_routing.cu
│   │   │   ├── ssm_scan.cu         # Parallel SSM scan
│   │   │   ├── layernorm.cu
│   │   │   ├── swiglu.cu
│   │   │   ├── rope.cu
│   │   │   ├── quant_int4.cu
│   │   │   ├── quant_fp8.cu
│   │   │   └── sampling.cu
│   │   ├── 📂 rocm/                # AMD MI300 support
│   │   ├── 📂 metal/               # Apple Silicon support
│   │   └── 📂 common/
│   │       ├── kernel_utils.h
│   │       └── dispatch.h
│   └── CMakeLists.txt
│
├── 📂 python/                       # 🐍 Training + research (Python)
│   └── pavrix/
│       ├── __init__.py
│       ├── 📂 model/                # Model architecture (PaV-1, PaV-7, PaV-70)
│       ├── 📂 training/             # Distributed training, optimizer, sharding
│       ├── 📂 data/                 # Ingestion, dedup, filtering, Indic norm
│       ├── 📂 agents/               # 8 domain agents
│       ├── 📂 reasoning/            # PavThink, ToT, PRM, critique
│       ├── 📂 memory/               # Episodic, semantic, procedural ops
│       ├── 📂 tools/                # Registry, router, sandboxed executors
│       ├── 📂 eval/                 # MMLU, GSM8K, MATH, HumanEval, Indic MMLU
│       └── 📂 research/             # Self-improve, federated, continuous learning
│
├── 📂 voice/                        # 🎙️ ASR (Conformer+CTC), TTS (VITS), Wake-word, VAD
├── 📂 vision/                       # 👁️ Vision & PavDiffusion image generation (`image_gen.py`)
├── 📂 configs/                      # ⚙️ Model, tokenizer, training, inference, agent YAMLs
├── 📂 data/                         # 📊 Data schemas (gitignored weights/corpora)
├── 📂 models/                       # 🧠 Trained weights (gitignored)
├── 📂 benchmarks/                   # 📊 Reproducible eval suites
├── 📂 docs/                         # 📚 Architecture, agents, training, API, tutorials
├── 📂 examples/                     # 🧪 Runnable end-to-end workflows
├── 📂 scripts/                      # 🔧 Build, test, bench, and data prep scripts
├── 📂 tests/                        # 🧪 Integration, sandbox, and memory tests
├── 📂 .github/                      # 🔄 CI/CD workflows & issue/PR templates
└── 📂 .devcontainer/                # VS Code dev container
```

</details>

---

## 🧪 Example Workflows

- **Voice → Chip Design:** *"Pavrix, design a 16-bit multiplier in Verilog"* → `VoiceAgent` transcribes → `ChipDesignAgent` generates RTL + testbench → `VoiceAgent` summarizes results.
- **Drug Discovery:** `pavrix.run("Find 10 drug-like molecules for Alzheimer's amyloid-beta, rank by ADMET, and give synthesis routes.")` → `DrugDiscoveryAgent` returns ranked SMILES + routes.
- **Full-Stack Software:** `pavrix.run("Build a REST API in Rust for a todo app with auth, tests, and Docker config.")` → `CodeAgent` scaffolds, tests, and verifies in sandbox.
- **Automated Research:** `pavrix.run("Is Mamba better than Transformer for long-context? Write me a paper.")` → `ResearchAgent` synthesizes literature, designs experiments, and drafts LaTeX.

---

## ❓ FAQ

### Is Pavrix usable today?
**No.** Phase 0 is in progress — we're building `PavTok`, `PaVTrain`, and `PaV-Engine`. The first runnable release (`PaV-1` 1B, text-only, EN+HI) is targeted for **Month 6**. Watch the repo for updates.

### Do I need a GPU?
**No.** `PaV-Engine` runs on CPU. `PaV-1` (1B) runs at 20+ tokens/sec on a modern laptop CPU. GPU is only needed for *training*.

### Why "Pavrix"?
*Pavan* = wind (Sanskrit). *Pavrix* = "wind of intelligence." Built by Pavan Kumar Dubey, a SoftBenderAI initiative. The wind metaphor fits: something that moves freely, touches everything, and leaves nothing unchanged.

### Why not fine-tune Llama/Qwen?
See [Why Not Just Fine-Tune?](#-why-not-just-fine-tune-an-existing-model). Short version: ownership, ceiling, and Indian language efficiency.

### How is this funded?
Self-funded by Pavan Kumar Dubey (SoftBenderAI MSME). We're open to research collaborations and grants, with no external investors.

### Can I contribute if I'm not in India?
**Yes.** Contributors from anywhere are welcome. We especially welcome Indic-language researchers, kernel engineers, and Rust developers.

### What about DeepSeek / Qwen / Kimi — they're "open" and cheap?
They're open *weights*, not open *foundations*. You can run them, not own them. Their tokenizer, data, and training are opaque. Pavrix is open *from tokenizer to training to inference* — every layer auditable.

### Will `PaV-70` really match GPT-4o?
It's a **target**, not a promise. We publish real benchmarks as each phase ships — including where we fall short. Read the [Target Benchmarks](#-target-benchmarks) section carefully.

---

## 🤝 Contributing

We are building one of the most ambitious from-scratch AI systems attempted by an independent developer. **Collaborators, kernel engineers, Rust/Python developers, and Indic language researchers are welcome.**

### Contribution Workflow
```bash
git checkout -b feat/your-feature
git commit -m "feat(agent): add your-feature"
git push origin feat/your-feature
# Open a Pull Request
```

### Engineering Rules
- ❌ **No** pre-trained AI weight imports
- ❌ **No** third-party AI API calls in core code
- ❌ **No** copy-pasted model architectures without a clean from-scratch implementation
- ✅ **Every** new agent requires sandboxed tests
- ✅ **Every** kernel change requires reproducible benchmarks
- ✅ **Every** PR requires a brief design note

---

## 🙏 Acknowledgments

Pavrix builds on *ideas* from the open AI research community — but implements every line of code from scratch. All referenced papers are cited in `RESEARCH.md` (planned).

Special intellectual debt to:
- **Vaswani et al. (2017)** — *"Attention Is All You Need"* (Transformer)
- **Gu & Dao (2023)** — *"Mamba"* (Selective State Space Models)
- **Jiang et al. (2024)** — *"Mixtral of Experts"* (MoE routing)
- **DeepSeek (2024)** — *"DeepSeek-V2"* (Multi-head latent attention references)
- **Meta (2024)** — *"Llama 3"* (Scaling laws and training recipes)
- **Kim et al. (2021)** — *"VITS"* (TTS architecture reference)
- **Gulati et al. (2020)** — *"Conformer"* (ASR architecture reference)
- **Malkov & Yashunin (2018)** — *"HNSW"* (Vector index algorithm)

We don't use any of their *code* or *weights*. We learn from their *papers*.

---

## 🔐 Security Disclosure

Found a vulnerability in `PavGuard`, the sandbox, or the inference engine?

**Do not** open a public GitHub issue. Instead:

- **Email:** `softbenderai@gmail.com` (subject line: `[SECURITY] Pavrix — <summary>`)
- **Response time:** Within 72 hours
- **Recognition:** Public credit for serious findings (responsible disclosure)

We follow **coordinated disclosure** — you report, we patch, we credit.

---

## 👤 The Founder

**Pavan Kumar Dubey** — Solo Developer, Founder & Researcher  
- **SoftBenderAI** (MSME — India-registered)  
- **Contact:** `softbenderai@gmail.com`  
- **Website:** [softbenderai.tech](https://softbenderai.tech)

> *"You don't need a billion dollars. You need a decade of focus."*

---

## 📜 License

Released under the **MIT License** — because the future of intelligence should belong to everyone.

<details>
<summary>View full MIT License text</summary>

```text
Copyright (c) 2025-2026 Pavan Kumar Dubey / SoftBenderAI (MSME)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</details>

---

<div align="center">

## 🌬️ *Pavrix — The Wind of Intelligence*

**Built in India 🇮🇳 · Built from Scratch · Built for Everyone**

> *"Others rent intelligence. We're building it."*  
> — **Pavan Kumar Dubey**, Founder, SoftBenderAI

</div>
