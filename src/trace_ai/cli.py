import argparse
import json
from .models import Claim, Source, new_id
from .engine import build_report
from .store import EvidenceStore


def demo():
    store = EvidenceStore("trace_ai_demo.db")
    s1 = Source(new_id("src"), "Example weather station", 0.8, "sensor")
    s2 = Source(new_id("src"), "Example manual report", 0.6, "human_report")
    store.add_source(s1)
    store.add_source(s2)
    store.add_claim(Claim(new_id("clm"), "Room A", "temperature", "22 C", s1.source_id))
    store.add_claim(Claim(new_id("clm"), "Room A", "temperature", "28 C", s2.source_id))
    claims, sources = store.get_all()
    print(json.dumps(build_report(claims, sources), indent=2))


def main():
    parser = argparse.ArgumentParser(prog="trace-ai")
    parser.add_argument("command", choices=["demo"])
    args = parser.parse_args()
    if args.command == "demo":
        demo()


if __name__ == "__main__":
    main()
