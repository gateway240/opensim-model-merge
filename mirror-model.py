import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="ProgramName",
        description="What the program does",
        epilog="Text at the bottom of help",
    )
    parser.add_argument("-t", default="")


if __name__ == "__main__":
    main()
