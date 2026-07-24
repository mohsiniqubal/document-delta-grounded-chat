from src.delta.align import AlignmentEngine


class DeltaEngine:
    """
    Compare two canonical documents and produce
    Added / Removed / Modified changes.
    """

    def __init__(self):
        self.aligner = AlignmentEngine()

    def compare(self, docA, docB):

        matches, removed, added = self.aligner.align(docA, docB)

        changes = []

        # ---------- Modified ----------
        for match in matches:

            old = match["old"]
            new = match["new"]

            if old.text.strip() != new.text.strip():

                changes.append({
                    "type": "modified",
                    "page": old.page,
                    "old_text": old.text,
                    "new_text": new.text,
                    "bbox": old.bbox,
                    "confidence": match["score"]
                })

        # ---------- Removed ----------
        for elem in removed:

            text = elem.text.strip()

            # Ignore tiny text fragments
            if len(text) < 2:
                continue

            changes.append({
                "type": "removed",
                "page": elem.page,
                "text": text,
                "bbox": elem.bbox,
                "confidence": 1.0
            })

        # ---------- Added ----------
        for elem in added:

            text = elem.text.strip()

            # Ignore tiny text fragments
            if len(text) < 2:
                continue

            changes.append({
                "type": "added",
                "page": elem.page,
                "text": text,
                "bbox": elem.bbox,
                "confidence": 1.0
            })

        # Sort by page and change type
        changes.sort(key=lambda x: (x["page"], x["type"]))

        return changes