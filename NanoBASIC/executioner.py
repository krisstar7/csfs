from pathlib import Path
from NanoBASIC.tokenizer import tokenize
from NanoBASIC.parser import Parser
from NanoBASIC.interpreter import Interpreter

def execute(file_name: str | Path):
    with open(file_name, "r") as text_file: #get file
        tokens = tokenize(text_file)  #tokenize
        ast = Parser(tokens).parse() #parse
        Interpreter(ast).run() #interpret


