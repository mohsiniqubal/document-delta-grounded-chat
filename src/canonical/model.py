"""
Canonical Data Model

Every document (Native PDF, Scanned PDF, DWG)
will be converted into this common structure.
"""

from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Element:
    """
    Represents one piece of content extracted
    from the document.
    """

    id: str
    page: int
    element_type: str
    text: str
    bbox: List[float]
    confidence: float = 1.0
    metadata: Dict = field(default_factory=dict)


@dataclass
class Page:
    """
    Represents one page of a document.
    """

    page_number: int
    width: float
    height: float
    elements: List[Element] = field(default_factory=list)


@dataclass
class Document:
    """
    Complete document in canonical format.
    """

    pid: str
    file_name: str
    file_type: str
    pages: List[Page] = field(default_factory=list)

    def total_pages(self):
        return len(self.pages)

    def total_elements(self):
        return sum(len(page.elements) for page in self.pages)