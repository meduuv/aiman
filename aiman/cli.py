import argparse
import sys
import time

from .agent import Agent
from .config import Settings
from .memory import Memory
from .workspace import Workspace


def main() -> None:
    parser = argparse.ArgumentParser(description="Run AI man continuously in its own workspace.")
    parser.add_argument("--once", action="store_true", help="Run one autonomous cycle and exit.")
    parser.add_argument("--cycles", type=int, default=0, help="Stop after this many cycles; 0 runs forever.")
    parser.add_argument("--interval", type=int, default=None, help="Seconds between cycles.")
    args = parser.parse_args()
    if args.cycles < 0:
        parser.error("--cycles cannot be negative")
    try:
        settings = Settings.load()
        interval = args.interval if args.interval is not None else settings.cycle_interval
        if not 5 <= interval <= 3600:
            parser.error("--interval must be between 5 and 3600 seconds")
        workspace = Workspace(settings.workspace_dir)
        agent = Agent(settings, Memory(settings.data_dir), workspace)
        print("AI man is running.")
        print(f"Model: {settings.model}")
        print(f"Workspace: {workspace.root}")
        print("Press Ctrl+C to stop. It will remember completed cycles.\\n")
        cycle = 0
        while True:
            cycle += 1
            print(f"--- Cycle {cycle} ---", flush=True)
            try:
                result = agent.think()
                print(f"Interest: {result['topic']}")
                print(f"State: {result['mood']} | Curiosity: {result['curiosity']:.2f}")
                print(f"Activity: {result['action']}")
                if result["action_result"]:
                    print(f"Result: {result['action_result'][:1200]}")
                print(f"Reflection: {result['reflection']}\\n")
            except Exception as exc:
                print(f"Cycle failed: {type(exc).__name__}: {exc}", file=sys.stderr)
            if args.once or (args.cycles and cycle >= args.cycles):
                break
            print(f"Next cycle in {interval} seconds.\\n", flush=True)
            time.sleep(interval)
        print("AI man stopped.")
    except KeyboardInterrupt:
        print("\\nAI man stopped. Persistent memory was retained.")
    except Exception as exc:
        print(f"AI man could not start: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
