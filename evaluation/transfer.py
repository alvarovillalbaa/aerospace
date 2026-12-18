"""Check fuel properties and re-export the independent aircraft comparison."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
source = (root / "aviation-biofuels/studies/AE-09/result.json").read_bytes()
result = json.loads(source)
cards = json.loads((root / "propulsion-architectures/studies/saf-comparators.json").read_bytes())
expected = {
    "producer": result["study"] + "/" + result["version"],
    "location": "main.comparators", "result_sha256": sha256(source).hexdigest(),
    "cards": result["main"]["comparators"]
}
if expected != cards:
    raise ValueError("fuel projection differs from AE-09")
print("Confirmed fuel comparators from first grid, separate from the continuous blend refinement")
subprocess.run([sys.executable, "-I", "-S", "-B", "export.py", "--source-root", root, "--verify"],
               cwd=root / "coupled-flight-validation/studies/AE-06", check=True, timeout=90)
