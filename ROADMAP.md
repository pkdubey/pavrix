# Pavrix Roadmap

| Phase | Milestone | Timeline | Status |
|---|---|---|---|
| **P0** | `PavTok` tokenizer + data pipeline + `PaVTrain` stack | Month 3 | ✅ Foundation Built (Python verified; Rust ready) |
| **P1** | `PaV-1` (1B), EN + HI, `PavThink` reasoning | Month 6 | ✅ Pipeline Built (`generate`, checkpoints; 1B GPU training pending) |
| **P2** | `PaV-7` (7B MoE), code + reasoning + tool execution | Month 12 | ✅ Pipeline Built (`run_with_tools`, `CodeAgent`; 7B GPU training pending) |
| **P3** | Multimodal (Vision, `PavDiffusion`, Lens) + `VoiceAgent` | Month 15 | ✅ Pipeline Built (`MultimodalPipeline`, Web UI; neural weights pending) |
| **P4** | All 8 domain agents + auto-routing + Sovereign Web UI | Month 18 | ✅ Agents & Web UI Built |
| **P5** | `PaV-70` (70B MoE), frontier-class performance | Month 24 | 🟡 Scaffold Built (`PaV70Config`, `sparsity_ratio`; 512×H100 training planned) |
| **P6** | `SelfImprovementLoop` + continuous learning | Month 36 | ✅ Core Loop Built (`SelfImprovementLoop`, `ReplayBuffer`, `EWC`, `PavFedLearn`) |
