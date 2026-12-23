import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))

from pavrix import agents


class TestDomainAgents(unittest.TestCase):
    def test_all_eight_agents(self):
        for name in ("chip", "drug", "robotics", "research", "code", "content", "voice", "general"):
            agent = agents.get_agent(name)
            self.assertEqual(agent.name, name)

    def test_chip_design_agent(self):
        chip = agents.ChipDesignAgent()
        out = chip.design("8-bit adder", target_pdk="sky130")
        self.assertEqual(out["target_pdk"], "sky130")

    def test_drug_discovery_agent(self):
        drug = agents.DrugDiscoveryAgent()
        mols = drug.generate("EGFR", n=3)
        self.assertEqual(len(mols), 3)
        ranked = drug.rank(mols, ["binding", "admet"])
        self.assertEqual(len(ranked), 3)


if __name__ == "__main__":
    unittest.main()
