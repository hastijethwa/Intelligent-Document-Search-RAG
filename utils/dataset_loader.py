import pandas as pd


class DatasetLoader:

    def __init__(self):

        self.dataset_path = (
            "data/dataset/arXiv_scientific_dataset.csv"
        )

    def load_dataset(self, limit=5000):

        df = pd.read_csv(self.dataset_path)

        # Keep only first N papers
        df = df.head(limit)

        # Keep only useful columns
        df = df[
            [
                "title",
                "summary",
                "authors",
                "category"
            ]
        ]

        documents = []

        for _, row in df.iterrows():

            document = {

                "title": row["title"],

                "authors": row["authors"],

                "category": row["category"],

                "text": (
                    f"Title: {row['title']}\n\n"
                    f"Authors: {row['authors']}\n\n"
                    f"Category: {row['category']}\n\n"
                    f"Summary:\n{row['summary']}"
                )

            }

            documents.append(document)

        return documents