"""Example: Voice -> ChipDesignAgent workflow."""
import pavrix

if __name__ == "__main__":
    chip = pavrix.agents.ChipDesignAgent()
    print(chip.design("16-bit multiplier in Verilog", target_pdk="sky130"))
