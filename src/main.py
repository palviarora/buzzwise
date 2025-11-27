import argparse
import os
from datetime import datetime
from textwrap import dedent

from .ai_client import BuzzwiseAI
from .topics import POPULAR_TOPICS


def choose_topic_interactive() -> str:
    print("\n=== Buzzwise: Learn the Buzzwords ===\n")
    print("Choose a topic or type your own:\n")

    for idx, topic in enumerate(POPULAR_TOPICS, start=1):
        print(f"  {idx}. {topic}")
    print("  0. Enter a custom topic")

    while True:
        choice = input("\nYour choice (number): ").strip()
        if choice.isdigit():
            num = int(choice)
            if num == 0:
                custom = input("Type your custom topic: ").strip()
                if custom:
                    return custom
            elif 1 <= num <= len(POPULAR_TOPICS):
                return POPULAR_TOPICS[num - 1]

        print("Invalid choice. Please try again.")


def save_output(topic: str, content: str, output_dir: str = "outputs") -> str:
    os.makedirs(output_dir, exist_ok=True)
    safe_topic = (
        "".join(c for c in topic if c.isalnum() or c in ("-", "_"))
        .replace(" ", "_")
        .lower()
    )
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    filename = f"{safe_topic}-{timestamp}.md"
    filepath = os.path.join(output_dir, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        header = dedent(
            f"""\
            # Buzzwise Learning Pack

            **Topic:** {topic}  
            **Generated at:** {datetime.now().isoformat(timespec="seconds")}

            ---
            """
        )
        f.write(header + "\n\n" + content)

    return filepath


def main():
    parser = argparse.ArgumentParser(
        description="Buzzwise: Learn trending AI/tech topics with an AI tutor."
    )
    parser.add_argument(
        "--topic",
        type=str,
        help="Topic to learn about (e.g. 'MCP', 'AI agents'). If omitted, you'll pick interactively.",
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Do not save the output to a markdown file.",
    )

    args = parser.parse_args()

    topic = args.topic or choose_topic_interactive()

    print(f"\nGenerating learning pack for: {topic!r} ...\n")

    ai = BuzzwiseAI()
    content = ai.generate_learning_pack(topic)

    print("\n" + "=" * 80 + "\n")
    print(content)
    print("\n" + "=" * 80 + "\n")

    if not args.no_save:
        filepath = save_output(topic, content)
        print(f"Saved markdown output to: {filepath}")


if __name__ == "__main__":
    main()
