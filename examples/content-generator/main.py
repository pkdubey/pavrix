"""Example: ContentAgent Hindi workflow."""
import pavrix

if __name__ == "__main__":
    content = pavrix.agents.ContentAgent()
    print(content.write("Indian semiconductor future", length=5000, tone="opinion", lang="hi"))
