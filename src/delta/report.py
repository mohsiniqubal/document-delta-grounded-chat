import json
import os
from collections import Counter


class DeltaReport:

    def __init__(self, output_dir="data/outputs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def generate(self, changes):

        counts = Counter(change["type"] for change in changes)

        md_path = os.path.join(self.output_dir, "delta_report.md")
        json_path = os.path.join(self.output_dir, "delta_report.json")

        # ---------- Markdown ----------
        with open(md_path, "w", encoding="utf-8") as f:

            f.write("# Delta Report\n\n")

            f.write("## Summary\n\n")
            f.write(f"Total Changes : {len(changes)}\n\n")
            f.write(f"- Added : {counts.get('added', 0)}\n")
            f.write(f"- Removed : {counts.get('removed', 0)}\n")
            f.write(f"- Modified : {counts.get('modified', 0)}\n\n")

            current_page = None

            for change in changes:

                if current_page != change["page"]:
                    current_page = change["page"]
                    f.write(f"\n---\n\n## Page {current_page}\n\n")

                f.write(f"### {change['type'].upper()}\n")

                if change["type"] == "modified":
                    f.write(f"Old Text : {change['old_text']}\n\n")
                    f.write(f"New Text : {change['new_text']}\n\n")
                else:
                    f.write(f"Text : {change['text']}\n\n")

                f.write(f"Confidence : {change['confidence']:.2f}\n\n")

        # ---------- JSON ----------
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(changes, f, indent=4)

        print(f"\nMarkdown report saved to: {md_path}")
        print(f"JSON report saved to: {json_path}")