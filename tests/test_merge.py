from mergers.merge import merge_candidates
from models.candidate import create_candidate

a = create_candidate()
b = create_candidate()

a["emails"] = ["a@gmail.com"]
b["emails"] = ["b@gmail.com"]

merged = merge_candidates(a, b)

assert len(merged["emails"]) == 2

print("Merge test passed.")