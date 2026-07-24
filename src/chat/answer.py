from src.chat.index import DocumentIndex
from src.chat.llm import LLMClient


class GroundedChat:

    def __init__(self):
        self.index = DocumentIndex()
        self.llm = LLMClient()

    def load_documents(self, docA, docB):
        self.index.load_documents(docA, docB)

    def load_delta(self, delta_file):
        self.index.load_delta(delta_file)

    def ask(self, question):

        results = self.index.search(question)

        if not results:
            return "No relevant information found."

        context = ""
        citations = []

        for item in results[:5]:

            text = item.get("text", "")
            page = item.get("page", "?")

            context += f"[Page {page}] {text}\n"

            citations.append(f"Page {page}")

        answer = self.llm.generate(question, context)

        return (
            f"{answer}\n\n"
            f"Sources: {', '.join(sorted(set(citations)))}"
        )