from src.ingest.pdf_native import PDFNativeAdapter
from src.delta.engine import DeltaEngine
from src.delta.report import DeltaReport
from src.chat.answer import GroundedChat

from src.observability.logging import JsonLogger
from src.observability.tracing import Trace


def print_document(document):
    print("\n" + "=" * 60)
    print("DOCUMENT INFORMATION")
    print("=" * 60)
    print(f"PID       : {document.pid}")
    print(f"File      : {document.file_name}")
    print(f"Type      : {document.file_type}")
    print(f"Pages     : {len(document.pages)}")


def print_delta_summary(delta):
    print("\n" + "=" * 60)
    print("DELTA SUMMARY")
    print("=" * 60)

    added = sum(1 for x in delta if x["type"] == "added")
    removed = sum(1 for x in delta if x["type"] == "removed")
    modified = sum(1 for x in delta if x["type"] == "modified")

    print(f"Total Changes : {len(delta)}")
    print(f"Added         : {added}")
    print(f"Removed       : {removed}")
    print(f"Modified      : {modified}")


def main():

    logger = JsonLogger()
    trace = Trace()

    adapter = PDFNativeAdapter()

    # ==========================================
    # INGESTION
    # ==========================================

    trace.start("ingestion")
    logger.log("ingestion", "Started PDF ingestion")

    docA = adapter.parse(
        "data/samples/Lift Gas compressor-P&ID.pdf",
        "PID_A"
    )

    docB = adapter.parse(
        "data/samples/Export Gas Compressor-P&ID (1).pdf",
        "PID_B"
    )

    trace.end("ingestion")
    logger.log("ingestion", "Completed PDF ingestion")

    print_document(docA)
    print_document(docB)

    # ==========================================
    # DELTA
    # ==========================================

    trace.start("delta")
    logger.log("delta", "Started delta comparison")

    engine = DeltaEngine()
    delta = engine.compare(docA, docB)

    trace.end("delta")
    logger.log("delta", "Completed delta comparison")

    print_delta_summary(delta)

    # ==========================================
    # REPORT
    # ==========================================

    trace.start("report")
    logger.log("report", "Generating reports")

    report = DeltaReport()
    report.generate(delta)

    trace.end("report")
    logger.log("report", "Reports generated")

    # ==========================================
    # CHAT
    # ==========================================

    trace.start("chat")
    logger.log("chat", "Loading chat")

    chat = GroundedChat()

    chat.load_documents(docA, docB)
    chat.load_delta("data/outputs/delta_report.json")

    trace.end("chat")
    logger.log("chat", "Chat ready")

    print("\n" + "=" * 60)
    print("GROUNDED CHAT")
    print("=" * 60)
    print("Type 'exit' to quit.\n")

    while True:

        question = input("Ask: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        trace.start("question")

        answer = chat.ask(question)

        trace.end("question")

        logger.log("question", question)

        print("\n" + "-" * 60)
        print(answer)
        print("-" * 60)

    # ==========================================
    # TRACE
    # ==========================================

    print("\n" + "=" * 60)
    print("TRACE SUMMARY")
    print("=" * 60)

    trace.print_trace()

    print("\nApplication completed successfully.")
    print("Reports : data/outputs/")
    print("Logs    : logs/app.log")


if __name__ == "__main__":
    main()