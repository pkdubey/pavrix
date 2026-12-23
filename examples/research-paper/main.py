"""Example: ResearchAgent workflow."""
import pavrix

if __name__ == "__main__":
    res = pavrix.agents.ResearchAgent()
    res.set_topic("Mamba vs Transformer long-context scaling")
    hyps = res.generate_hypotheses(n=2)
    print(res.write_paper(res.design_experiment(hyps[0])))
