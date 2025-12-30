"""
SimpleLang Batch Executor
Executes commands from .sl files line by line
"""
import sys
from antlr4 import *
from SimpleLangLexer import SimpleLangLexer
from SimpleLangParser import SimpleLangParser
from executor import InMemoryDatabase, SimpleLangExecutor
from antlr4.error.ErrorListener import ErrorListener

class SyntaxErrorListener(ErrorListener):
    def __init__(self):
        super(SyntaxErrorListener, self).__init__()
        self.has_error = False
        self.error_message = ""

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.has_error = True
        self.error_message = f"line {line}:{column} {msg}"

def execute_command(command_text, db, line_num):
    """Parse and execute a single command"""
    try:
        input_stream = InputStream(command_text)
        lexer = SimpleLangLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = SimpleLangParser(stream)
        
        error_listener = SyntaxErrorListener()
        parser.removeErrorListeners()
        parser.addErrorListener(error_listener)
        
        tree = parser.prog()
        
        if error_listener.has_error:
            print(f"❌ Line {line_num}: Syntax Error - {error_listener.error_message}")
            return False
        
        # Execute the command
        executor = SimpleLangExecutor(db)
        result = executor.visit(tree)
        
        print(f"Line {line_num}: {result}")
        return True
        
    except Exception as e:
        print(f"❌ Line {line_num}: Error - {e}")
        return False

def run_file(filename):
    """Execute all commands in a .sl file"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"❌ File not found: {filename}")
        return
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return
    
    db = InMemoryDatabase()
    
    print("=" * 60)
    print(f"Executing: {filename}")
    print("=" * 60)
    
    success_count = 0
    error_count = 0
    
    for line_num, line in enumerate(lines, 1):
        line = line.strip()
        
        # Skip empty lines and comments
        if not line or line.startswith('#'):
            continue
        
        # Remove inline comments
        if '#' in line:
            line = line.split('#')[0].strip()
        
        if not line:
            continue
        
        print(f"\n> {line}")
        
        if execute_command(line, db, line_num):
            success_count += 1
        else:
            error_count += 1
    
    print("\n" + "=" * 60)
    print(f"Execution Summary:")
    print(f"  ✓ Successful: {success_count}")
    print(f"  ❌ Errors: {error_count}")
    print("=" * 60)
    
    # Show final database state
    print("\n📊 Final Database State:")
    has_data = False
    for table_name, objects in db.tables.items():
        if objects:
            has_data = True
            print(f"\n  {table_name.upper()}:")
            for obj in objects:
                print(f"    {obj}")
    
    if not has_data:
        print("  (empty)")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python execute.py <filename.sl>")
        print("\nExample:")
        print("  python execute.py natural_examples.sl")
        sys.exit(1)
    
    run_file(sys.argv[1])
