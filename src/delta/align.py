from difflib import SequenceMatcher
import math


class AlignmentEngine:
    """
    Align elements from Document A to Document B using:
    1. Same page
    2. Text similarity
    3. Bounding-box distance
    """

    def _text_similarity(self, text1, text2):
        return SequenceMatcher(
            None,
            text1.lower().strip(),
            text2.lower().strip()
        ).ratio()

    def _bbox_distance(self, box1, box2):
        x1 = (box1[0] + box1[2]) / 2
        y1 = (box1[1] + box1[3]) / 2

        x2 = (box2[0] + box2[2]) / 2
        y2 = (box2[1] + box2[3]) / 2

        return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

    def align(self, docA, docB):

        elementsA = []
        elementsB = []

        for page in docA.pages:
            elementsA.extend(page.elements)

        for page in docB.pages:
            elementsB.extend(page.elements)

        matches = []
        removed = []
        matched_indices = set()

        for elemA in elementsA:

            best_index = None
            best_score = 0

            for i, elemB in enumerate(elementsB):

                if i in matched_indices:
                    continue

                if elemA.page != elemB.page:
                    continue

                text_score = self._text_similarity(
                    elemA.text,
                    elemB.text
                )

                distance = self._bbox_distance(
                    elemA.bbox,
                    elemB.bbox
                )

                # Penalize elements that moved far away
                location_score = max(
                    0,
                    1 - distance / 250
                )

                final_score = (
                    0.7 * text_score +
                    0.3 * location_score
                )

                if final_score > best_score:
                    best_score = final_score
                    best_index = i

            if best_index is not None and best_score >= 0.75:

                matches.append({
                    "old": elemA,
                    "new": elementsB[best_index],
                    "score": round(best_score, 3)
                })

                matched_indices.add(best_index)

            else:
                removed.append(elemA)

        added = []

        for i, elemB in enumerate(elementsB):

            if i not in matched_indices:
                added.append(elemB)

        return matches, removed, added