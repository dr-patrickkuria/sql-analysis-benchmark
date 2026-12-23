import json
from pathlib import Path
from sqlbench.core import experiment

if __name__ == "__main__":
    results = experiment()
    Path("results.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))
