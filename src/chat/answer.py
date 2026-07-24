from src.chat.index import DocumentIndex
from src.chat.llm import LLMClient


class GroundedChat:

    def __init__(self):
        self.index = DocumentIndex()
        self.llm = LLMClient()

    # --------------------------------------------------
    # Load Documents
    # --------------------------------------------------

    def load_documents(self, docA, docB):
        self.index.load_documents(docA, docB)

    def load_delta(self, delta_file):
        self.index.load_delta(delta_file)

    # --------------------------------------------------
    # Ask Question
    # --------------------------------------------------

    def ask(self, question):

        q = question.lower()

        summary_keywords = [
            "what changed",
            "change",
            "changes",
            "revision",
            "difference",
            "differences",
            "compare",
            "comparison",
            "summary",
            "summarize",
            "added",
            "removed",
            "modified"
        ]

        # --------------------------------------------------
        # Summary Questions
        # --------------------------------------------------

        if any(keyword in q for keyword in summary_keywords):

            delta_docs = [
                item
                for item in self.index.documents
                if item["pid"] == "DELTA_REPORT"
            ]

            if not delta_docs:
                return "No changes were found in the delta report."

            # Use more context for summary questions
            results = delta_docs[:100]

        else:

            results = self.index.search(question, top_k=10)

            if not results:
                return "No relevant information found."

        # --------------------------------------------------
        # Build Context
        # --------------------------------------------------

        context_lines = []
        citations = []

        for item in results:

            page = item.get("page", "?")
            text = item.get("text", "").strip()

            if not text:
                continue

            context_lines.append(
                f"[Page {page}] {text}"
            )

            citations.append(f"Page {page}")

        context = "\n".join(context_lines)

        # --------------------------------------------------
        # Debug (optional)
        # --------------------------------------------------

        print("\n" + "=" * 80)
        print("QUESTION:", question)
        print("=" * 80)
        print("TOTAL DOCUMENTS:", len(self.index.documents))

        delta_count = len(
            [
                d
                for d in self.index.documents
                if d["pid"] == "DELTA_REPORT"
            ]
        )

        print("DELTA DOCUMENTS:", delta_count)
        print("RESULTS:", len(results))

        print("=" * 80)
        print("CONTEXT SENT TO LLM")
        print("=" * 80)
        print(context)
        print("=" * 80)

        # --------------------------------------------------
        # Generate Answer
        # --------------------------------------------------

        answer = self.llm.generate(question, context)

        if not citations:
            return answer

        return (
            f"{answer}\n\n"
            f"Sources: {', '.join(sorted(set(citations)))}"
        )