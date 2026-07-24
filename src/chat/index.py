import json
import os


class DocumentIndex:

    def __init__(self):
        self.documents = []

    # -------------------------------
    # Load Documents
    # -------------------------------

    def load_documents(self, docA, docB):

        self.documents = []

        self.add_document(docA)
        self.add_document(docB)

    def add_document(self, document):

        for page in document.pages:

            for element in page.elements:

                self.documents.append({

                    "pid": document.pid,
                    "page": page.page_number,
                    "text": element.text

                })

    # -------------------------------
    # Load Delta Report
    # -------------------------------

    def load_delta(self, report_path):

        self.add_delta_report(report_path)

    def add_delta_report(self, report_path):

        if not os.path.exists(report_path):
            return

        with open(report_path, "r", encoding="utf-8") as f:

            data = json.load(f)

        for change in data:

            if change["type"] == "modified":
                text = change["new_text"]
            else:
                text = change["text"]

            self.documents.append({

                "pid": "DELTA_REPORT",
                "page": change["page"],
                "text": text

            })

    # -------------------------------
    # Search
    # -------------------------------

    def search(self, query):

        query = query.lower()

        results = []

        for item in self.documents:

            if query in item["text"].lower():

                results.append(item)

        return results