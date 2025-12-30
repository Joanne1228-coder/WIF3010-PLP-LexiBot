#!/usr/bin/env python3
"""
Quick demo script to show Claude translation in action
"""
import sys
import os
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from SimpleLangLexer import SimpleLangLexer
from SimpleLangParser import SimpleLangParser
from executor import InMemoryDatabase, SimpleLangExecutor
from openai import OpenAI

class SyntaxErrorListener(ErrorListener):
    def __init__(self):
        super(SyntaxErrorListener, self).__init__()
        self.has_error = False
        self.error_message = ""

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.has_error = True
        self.error_message = f"line {line}:{column} {msg}"

def llm_translate(user_input):
    """Use Claude from Yunwu AI to translate natural language to SimpleLang"""
    api_key = os.environ.get("YUNWU_API_KEY", "sk-KgnQHw9ulBYq84cpiJvoGNY5wcrZK5xY6UZLbb3yeaut0rB7")
    
    client = OpenAI(
        api_key=api_key,
        base_url="https://yunwu.ai/v1"
    )

    prompt = f"""You are an expert translator for SimpleLang, a formal grammar language.

CRITICAL RULES - You MUST follow these strictly:
1. Use SINGULAR forms ONLY for keywords: "student", "record", "grade", "score", "class" (e.g., use "show all student" even if user says "students").
2. Use lowercase keywords: "create", "show", "find", "update", "delete", "set", "where".
3. Use multi-word operators: "greater than", "less than", "equals", "at least", "at most", "is above", "is below".
4. Output ONLY in English - NO Chinese characters allowed.
5. Strings MUST be in double quotes (e.g., "Alice", "CS101").

EXAMPLES OF VALID SYNTAX:

# CREATE OPERATIONS
- create student named Alice
- add a new student named Bob with id = 101
- insert student named Charlie with grade = 85, class = "Math101"
- new record named David with score = 92

# READ OPERATIONS
- show all student
- display student where grade is greater than 80
- list all student sorted by name
- get student where age is above 18 and class equals "CS101"
- find student named Alice
- retrieve all record sorted by score descending

# UPDATE OPERATIONS
- update student named Bob where id equals 101 set grade = 95
- modify student where name is "Alice" set score = 88, class = "Physics"
- change student named Charlie where class equals "Math101" set grade = 90
- edit record where id is 5 set mark = 100

# DELETE OPERATIONS
- delete student where id equals 101
- remove student named Bob where grade is less than 50
- erase record where score is below 40

# QUERY & AGGREGATION
- what is 5 plus 3
- what is 10 times 2
- what is the average of score
- what is the sum of marks where class equals "Math101"
- how many student
- how many student where grade is greater than 70
- which student where age is at least 18

# MARK OPERATIONS
- sum marks
- average grade where class equals "CS101"
- total score for student where age is above 20
- calculate total of marks
- compute average marks where subject is "Math"

# VALIDATION
- student must have grade greater than 0
- student should have age at least 18
- record cannot have score above 100

# COMPLEX QUERIES
- show all student where grade is greater than 80 and age is less than 25 sorted by grade descending
- find student where score is between 70 and 90
- display student where class in ("Math101", "CS101", "Physics")
- get student where name like "A%"

# ARITHMETIC
- what is 15 plus 7
- what is 100 minus 45
- what is 8 times 12
- what is 100 divided by 4
- what is the maximum of score where class equals "Math101"
- what is the minimum of age
- what is the count of student where grade is above 50

User Input: "{user_input}"

Task: Translate the user's input into a VALID SimpleLang command based on the examples above.
- If input is Chinese, translate it to English SimpleLang.
- Ensure strict adherence to singular forms and lowercase keywords.
- Output ONLY the translated command, no explanations.

Output:"""

    try:
        response = client.chat.completions.create(
            model="claude-haiku-4-5-20251001",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that translates natural language to formal grammar commands."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ LLM Error: {e}")
        return None

def execute_command(command_text, db):
    """Parse and execute a command"""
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
            return None, error_listener.error_message
        
        executor = SimpleLangExecutor(db)
        result = executor.visit(tree)
        return result, None
    except Exception as e:
        return None, str(e)

def main():
    print("=" * 70)
    print("SimpleLang + Claude Translation - Quick Demo")
    print("=" * 70)
    print()
    
    # Initialize database
    db = InMemoryDatabase()
    db.create('student', {'name': 'Alice', 'grade': 85, 'age': 20, 'class': 'CS101'})
    db.create('student', {'name': 'Bob', 'grade': 92, 'age': 21, 'class': 'CS101'})
    db.create('student', {'name': 'Charlie', 'grade': 78, 'age': 19, 'class': 'Math101'})
    print("✓ Database initialized with 3 students\n")
    
    # Test cases
    test_inputs = [
        "show me all students",
        "display all the students",
        "how many students are there",
    ]
    
    for i, user_input in enumerate(test_inputs, 1):
        print(f"\n{'─' * 70}")
        print(f"Example {i}: {user_input}")
        print(f"{'─' * 70}")
        
        # Try direct parse
        result, error = execute_command(user_input, db)
        
        if result:
            print(f"✓ Direct parse successful")
            print(f"Result: {result}")
        else:
            print(f"❌ Parse failed: {error}")
            print(f"🤖 Using Claude to translate...")
            
            translated = llm_translate(user_input)
            
            if translated and translated != "CANNOT_TRANSLATE":
                print(f"💡 Claude translation: {translated}")
                
                result2, error2 = execute_command(translated, db)
                
                if result2:
                    print(f"✓ Execution successful!")
                    print(f"Result: {result2}")
                else:
                    print(f"❌ Execution failed: {error2}")
            else:
                print(f"❌ Claude could not translate")
    
    print(f"\n{'=' * 70}")
    print("Demo complete!")
    print("=" * 70)
    print("\n📝 Summary:")
    print("  • API: Yunwu AI (https://yunwu.ai/)")
    print("  • Model: claude-haiku-4-5-20251001")
    print("  • Features: Natural language → SimpleLang translation")
    print("  • Languages: English & Chinese supported")
    print()

if __name__ == "__main__":
    main()
