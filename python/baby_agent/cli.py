import argparse


def build_parser(chapter: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog=f"{chapter}.main")
    parser.add_argument("-q", "--query", required=True)
    parser.add_argument("--skills-dir", default="skills")
    parser.add_argument("--workspace", default=".")
    return parser
