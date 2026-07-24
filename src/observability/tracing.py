import time


class Trace:

    def __init__(self):

        self.events = {}

    def start(self, stage):

        self.events[stage] = {
            "start": time.time()
        }

    def end(self, stage):

        self.events[stage]["end"] = time.time()

        self.events[stage]["duration"] = (
            self.events[stage]["end"]
            - self.events[stage]["start"]
        )

    def print_trace(self):

        print("\n========== TRACE ==========\n")

        for stage, info in self.events.items():

            print(
                f"{stage} : "
                f"{info['duration']:.3f} sec"
            )