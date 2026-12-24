LINE = "You sat on me to zip me shut, threw me on a baggage carousel, then left me by the door for a week, still full of dirty socks, like I owed you rent."


def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
