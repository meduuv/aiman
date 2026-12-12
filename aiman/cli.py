import argparse
import sys

from .agent import Agent
from .config import Settings
from .memory import Memory


def main() -> None:
    parser = argparse.ArgumentParser(description="Run AI man's bounded autonomous thought cycles.")
    parser.add_argument("--cycles", type=int, default=None, help="Number of cycles, from 1 to 50.")
    args = parser.parse_args()
    try:
        settings = Settings.load()
        cycles = args.cycles if args.cycles is not None else settings.max_cycles
        if not 1 <= cycles <= 50:
            parser.error("--cycles must be between 1 and 50.")
        agent = Agent(settings, Memory(settings.data_dir))
        print(f"AI man starting with {settings.model}; {cycles} bounded cycles.")
        for index in range(cycles):
            print(f"\n[{index + 1}/{cycles}] Thinking...")
            result = agent.think()
            print(f"Interest: {result['topic']}")
            print(f"Curiosity: {result['curiosity']:.2f} | State: {result['mood']}")
            print(f"\n{result['reflection']}")
            if result["next_interest"]:
                print(f"Emerging interest: {result['next_interest']}")
        print("\nCycle limit reached. Experiences are saved locally.")
    except KeyboardInterrupt:
        print("\nStopped by user.")
    except Exception as exc:
        print(f"AI man stopped: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
