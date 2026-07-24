import os
import fitz  # PyMuPDF

from src.ingest.base import BaseAdapter
from src.canonical.model import Document, Page, Element


class PDFNativeAdapter(BaseAdapter):

    def parse(self, file_path: str, pid: str) -> Document:

        pdf = fitz.open(file_path)

        document = Document(
            pid=pid,
            file_name=os.path.basename(file_path),
            file_type="native_pdf"
        )

        for page_number, page in enumerate(pdf):

            page_obj = Page(
                page_number=page_number + 1,
                width=page.rect.width,
                height=page.rect.height
            )

            words = page.get_text("words")

            if not words:
                document.pages.append(page_obj)
                continue

            # Sort words by vertical position and then horizontal position
            words = sorted(words, key=lambda w: (round(w[1], 1), w[0]))

            grouped_lines = []
            current_line = []
            current_y = None

            # Group nearby words into the same line
            for word in words:

                x0, y0, x1, y1, text = word[:5]

                text = text.strip()

                if not text:
                    continue

                if current_y is None:
                    current_y = y0

                # Same text line (tolerance = 5 points)
                if abs(y0 - current_y) <= 5:

                    current_line.append(word)

                else:

                    grouped_lines.append(current_line)

                    current_line = [word]
                    current_y = y0

            if current_line:
                grouped_lines.append(current_line)

            # Create one Element per grouped line
            for idx, line in enumerate(grouped_lines):

                line = sorted(line, key=lambda w: w[0])

                text = " ".join(w[4] for w in line)

                if len(text.strip()) < 2:
                    continue

                x0 = min(w[0] for w in line)
                y0 = min(w[1] for w in line)
                x1 = max(w[2] for w in line)
                y1 = max(w[3] for w in line)

                element = Element(
                    id=f"P{page_number+1}_L{idx}",
                    page=page_number + 1,
                    element_type="text",
                    text=text,
                    bbox=[x0, y0, x1, y1],
                    confidence=1.0
                )

                page_obj.elements.append(element)

            document.pages.append(page_obj)

        pdf.close()

        return document