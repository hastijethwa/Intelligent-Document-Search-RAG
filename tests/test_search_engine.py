import sys
from pathlib import Path

# Add project root
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.search_engine import SearchEngine

print("=" * 50)
print("Testing Search Engine")
print("=" * 50)

engine = SearchEngine()

query = "What is Statistics?"

results = engine.search(query)

print("\nUser Query:")
print(query)

print("\nResults:")
print("-" * 60)

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print(f"Page : {result['page']}")
    print(f"Text : {result['text'][:250]}...")