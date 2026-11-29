
import sys
import arxiv
import pandas as pd

# Add the cloned repository's src directory to Python's path
sys.path.append("3-1-Topological-Holon/src")

# Import your engine and loader (adjust class/function names if needed)
from loaders import load_from_csv_text
from engine import TopologicalHolonEngine

def fetch_arxiv_edges(query="cat:math.AT OR cat:cs.LG", max_results=50):
    """
    Fetches papers from arXiv and translates metadata into 
    3+1 Topological Holon relational edges.
    """
    client = arxiv.Client(page_size=50, delay_seconds=3.0, num_retries=3)
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    edges = []

    for result in client.results(search):
        paper_id = result.get_short_id()
        primary_cat = result.primary_category

        # 1. Domain Containment: Category CONTAINS Paper
        edges.append({
            "source": primary_cat,
            "target": paper_id,
            "relation": "CONTAINS",
            "weight": 1.0
        })

        # 2. Cross-Domain Bridges: Secondary categories AMPLIFY cross-pollination
        for cat in result.categories:
            if cat != primary_cat:
                edges.append({
                    "source": cat,
                    "target": paper_id,
                    "relation": "AMPLIFIES",
                    "weight": 0.5
                })

        # 3. Author Contributions: Authors TRANSFORM or produce the Paper
        for author in result.authors:
            edges.append({
                "source": f"author:{author.name}",
                "target": paper_id,
                "relation": "TRANSFORMS",
                "weight": 0.8
            })

        # 4. Version Lag: Multi-version papers introduce temporal DELAYS
        if "v1" not in paper_id:
            base_id = paper_id.split("v")[0]
            edges.append({
                "source": f"{base_id}v1",
                "target": paper_id,
                "relation": "DELAYS",
                "weight": 0.6
            })

    return pd.DataFrame(edges)

from kernel import Universal3Plus1Kernel
from engine import TopologicalHolonEngine
from loaders import load_from_csv_text

# 1. Initialize the invariant 3+1 Holographic Base Kernel
kernel = Universal3Plus1Kernel()

# 2. Pass the kernel into the Topological Holon Engine
engine = TopologicalHolonEngine(kernel=kernel)

# 3. Load the arXiv CSV payload
holon_data = load_from_csv_text(csv_payload)

# 4. Inspect available methods on engine & run discovery
print("Available engine methods:", [m for m in dir(engine) if not m.startswith("_")])
print("Loaded holon_data type:", type(holon_data))
