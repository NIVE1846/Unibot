import sys
from unibot import UniBot


def main() -> int:
    bot = UniBot()
    print("UniBot ready. Type 'exit' to quit.")
    while True:
        try:
            user = input("Student: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()  # newline
            break
        if user.lower() in {"exit", "quit"}:
            break
        reply = bot.respond(user)
        print(f"UniBot: {reply}")
    return 0


if __name__ == "__main__":
    sys.exit(main())