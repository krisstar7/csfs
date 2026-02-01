from argparse import ArgumentParser
from Brainfuck.brainfuck import Brainfuck

if __name__ == "__main__":
    file_parser = ArgumentParser("Brainfuck")
    file_parser.add_argument("brainfuck_file",
                             help="Brainfuck code")
    arguments = file_parser.parse_args()
    Brainfuck(arguments.brainfuck_file).execute()