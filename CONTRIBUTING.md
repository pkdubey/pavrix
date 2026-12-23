# Contributing to Pavrix

We are building a sovereign, from-scratch AI system. Collaborators, kernel engineers, Rust/Python developers, and Indic-language researchers are welcome!

## Engineering Rules

- ❌ **No** pre-trained AI weight imports
- ❌ **No** third-party AI API calls in core code
- ❌ **No** copy-pasted model architectures without a clean from-scratch implementation
- ✅ **Every** new agent requires sandboxed tests
- ✅ **Every** kernel change requires reproducible benchmarks
- ✅ **Every** PR requires a brief design note

## Workflow

1. Fork the repository and create your branch:
   ```bash
   git checkout -b feat/your-feature
   ```
2. Follow conventional commits (`feat(agent): ...`, `fix(pavtok): ...`, `perf(kernels): ...`).
3. Run tests locally:
   ```bash
   cargo test --workspace
   pytest
   ```
4. Open a Pull Request using the PR template.
