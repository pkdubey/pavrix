#pragma once

namespace pavrix::kernels {
enum class Backend { Cpu, Cuda, Rocm, Metal };
inline Backend active_backend() { return Backend::Cpu; }
}
