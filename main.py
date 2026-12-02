import os

ENTRY = "v2.4.1 Known issue BUG-1042 (won't fix): '5 more minutes' in bed now renders as 47. Snooze button confirmed working as intended."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
