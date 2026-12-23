# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in `PavGuard`, the sandbox, `PaV-Engine`, or any component of Pavrix:

**Do not** open a public GitHub issue.

Instead, report it privately via email:
- **Email:** `softbenderai@gmail.com`
- **Subject:** `[SECURITY] Pavrix — <short summary>`
- **Response time:** Within 72 hours
- **Recognition:** Public credit for serious findings under coordinated disclosure

## Scope

- Sandbox escape or namespace/seccomp bypass in `pav-guard`
- Memory corruption or arbitrary code execution in `pav-engine` / `cpp/kernels`
- Prompt-injection bypasses affecting tool permission gates
