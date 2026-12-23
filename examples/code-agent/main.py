"""Example: CodeAgent workflow."""
import pavrix

if __name__ == "__main__":
    code = pavrix.agents.CodeAgent()
    print(code.implement("REST API in Rust for todo app"))
