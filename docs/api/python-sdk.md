# Python SDK Reference

```python
import pavrix

# Top-level routing
pavrix.run("Namaste Pavrix!")

# Domain agents
chip = pavrix.agents.ChipDesignAgent()
drug = pavrix.agents.DrugDiscoveryAgent()
robot = pavrix.agents.RoboticsAgent("ur5")
research = pavrix.agents.ResearchAgent()
code = pavrix.agents.CodeAgent()
content = pavrix.agents.ContentAgent()
voice = pavrix.agents.VoiceAgent("hi")

# Core subsystems
tok = pavrix.PavTok()
guard = pavrix.PavGuard()
qb = pavrix.QuantumBackend("simulator")
```
