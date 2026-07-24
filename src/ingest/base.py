"""
Base adapter interface.

Every document format (PDF, Scanned PDF, DWG)
must implement this interface.
"""

from abc import ABC, abstractmethod
from src.canonical.model import Document


class BaseAdapter(ABC):
    """
    Abstract base class for all document adapters.
    """

    @abstractmethod
    def parse(self, file_path: str, pid: str) -> Document:
        """
        Convert a file into the canonical Document model.
        """
        pass