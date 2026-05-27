import asyncio
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(0)

    commit_msg_file = sys.argv[1]

    try:
        from .agent import create_agent

        agent = create_agent()

        result = asyncio.run(
            agent.run("Generate a conventional commit message for the staged changes.")
        )
        Path(commit_msg_file).write_text(result.data.format() + "\n")
    except Exception as e:
        # Never block the commit — fail silently
        sys.stderr.write(f"[commit-gen] failed: {e}\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
