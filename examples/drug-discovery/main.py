"""Example: DrugDiscoveryAgent workflow."""
import pavrix

if __name__ == "__main__":
    drug = pavrix.agents.DrugDiscoveryAgent()
    mols = drug.generate(target="EGFR", n=5)
    print(drug.rank(mols, ["binding", "admet"]))
