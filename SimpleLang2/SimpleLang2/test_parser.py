import sys
from antlr4 import *
from SimpleLangLexer import SimpleLangLexer
from SimpleLangParser import SimpleLangParser
from antlr4.error.ErrorListener import ErrorListener

class SyntaxErrorListener(ErrorListener):
    def __init__(self):
        super(SyntaxErrorListener, self).__init__()
        self.has_error = False

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.has_error = True
        print(f"Syntax Error: line {line}:{column} {msg}")

def test_parse(command):
    print(f"Testing: '{command}'")
    input_stream = InputStream(command)
    lexer = SimpleLangLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = SimpleLangParser(stream)
    
    error_listener = SyntaxErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(error_listener)
    
    tree = parser.prog()
    
    if not error_listener.has_error:
        print("SUCCESS")
    else:
        print("FAILED")
    print("-" * 20)

if __name__ == "__main__":
    test_commands = [
        "create student named John",
        "show all students sorted by name",
        "update student named John set grade = 90",
        "delete record with id 123",
        "what is 5 plus 3",
        "how many students where grade is greater than 50"
    ]
    
    for cmd in test_commands:
        test_parse(cmd)
