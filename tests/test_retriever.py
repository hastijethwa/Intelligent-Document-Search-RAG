import sys
from pathlib import Path

# Add project root
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.retriever import Retriever

retriever = Retriever()

query = "What is Artificial Intelligence?"

results = retriever.retrieve(
    query=query,
    top_k=3
)

print("\nSearch Results\n")

for i, result in enumerate(results, start=1):

    print("=" * 60)
    print(f"Result #{i}")
    print("-" * 60)

    print(f"File Name  : {result['file_name']}")
    print(f"Page       : {result['page']}")
    print(f"Similarity : {result['similarity']} %")

    print("\nText:")
    print(result["text"][:250])

    print("=" * 60)