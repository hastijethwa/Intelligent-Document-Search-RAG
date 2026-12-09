from utils.dataset_retriever import DatasetRetriever

retriever = DatasetRetriever()

results = retriever.retrieve(
    "machine learning",
    top_k=3
)

for i, result in enumerate(results, 1):

    print("=" * 60)

    print("Result", i)

    print("Title :", result["title"])

    print("Category :", result["category"])

    print("Similarity :", result["similarity"])

    print()

    print(result["text"][:300])

    print()