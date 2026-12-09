import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.dataset_loader import DatasetLoader

loader = DatasetLoader()

documents = loader.load_dataset()

print("Total documents:", len(documents))
print(documents[0])