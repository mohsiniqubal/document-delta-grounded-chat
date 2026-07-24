import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer


class DocumentIndex:

    def __init__(self):
        self.documents = []
        self.embeddings = []

        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    # --------------------------------------------------
    # Load Documents
    # --------------------------------------------------

    def load_documents(self, docA, docB):

        self.documents = []
        self.embeddings = []

        self.add_document(docA)
        self.add_document(docB)

        self.build_embeddings()

    def add_document(self, document):

        for page in document.pages:

            for element in page.elements:

                text = element.text.strip()

                if not text:
                    continue

                self.documents.append({

                    "pid": document.pid,
                    "page": page.page_number,
                    "text": text

                })

    # --------------------------------------------------
    # Load Delta Report
    # --------------------------------------------------

    def load_delta(self, report_path):

        self.add_delta_report(report_path)

        self.build_embeddings()

    def add_delta_report(self, report_path):

        if not os.path.exists(report_path):
            return

        with open(report_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        for change in data:

            if change["type"] == "modified":
                text = change.get("new_text", "")
            else:
                text = change.get("text", "")

            text = text.strip()

            if not text:
                continue

            self.documents.append({

                "pid": "DELTA_REPORT",
                "page": change["page"],
                "text": f"{change['type'].upper()}: {text}"

            })

    # --------------------------------------------------
    # Build Embeddings
    # --------------------------------------------------

    def build_embeddings(self):

        if not self.documents:
            self.embeddings = []
            return

        texts = [doc["text"] for doc in self.documents]

        self.embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

    # --------------------------------------------------
    # Semantic Search
    # --------------------------------------------------

    def search(self, query, top_k=5, threshold=0.35):

        if not self.documents:
            return []

        query_embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        similarities = np.dot(self.embeddings, query_embedding)

        ranked = sorted(
            zip(self.documents, similarities),
            key=lambda x: x[1],
            reverse=True
        )

        results = []

        for doc, score in ranked:

            if score >= threshold:

                results.append({

                    "pid": doc["pid"],
                    "page": doc["page"],
                    "text": doc["text"],
                    "score": round(float(score), 3)

                })

            if len(results) >= top_k:
                break

        return results