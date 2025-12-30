from antlr4 import *
from SimpleLangLexer import SimpleLangLexer
from SimpleLangParser import SimpleLangParser
from SimpleLangVisitor import SimpleLangVisitor
import sys

def run_file(filename):
    input_stream = FileStream(filename)
    lexer = SimpleLangLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = SimpleLangParser(stream)

    tree = parser.program()
    visitor = SimpleLangVisitor()
    visitor.visit(tree)

    print("\n--- Final Memory State ---")
    for var, val in visitor.memory.items():
        print(f"{var} = {val}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python run.py filename.sl")
    else:
        run_file(sys.argv[1])
