"""ChipDesignAgent — From spec to silicon (RTL, testbench, SPICE, PPA)."""
from pavrix.agents.base import BaseAgent


class ChipDesignAgent(BaseAgent):
    name = "chip"

    def design(self, spec: str, target_pdk: str = "sky130", constraints: dict | None = None) -> dict:
        return {
            "agent": self.name,
            "spec": spec,
            "target_pdk": target_pdk,
            "constraints": constraints or {},
            "rtl": "// Phase 0 Verilog stub",
            "testbench": "// Phase 0 testbench stub",
        }

    def run(self, prompt: str) -> dict:
        out = self.design(prompt)
        return {
            **out,
            "response": f"**ChipDesignAgent (`{out['target_pdk']}`)** generated RTL & testbench scaffold for: *{prompt}*\n```verilog\nmodule pav_design(input logic clk, input logic rst_n);\n  // {prompt}\nendmodule\n```",
        }
