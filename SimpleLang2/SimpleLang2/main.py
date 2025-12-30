import sys
import os
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from SimpleLangLexer import SimpleLangLexer
from SimpleLangParser import SimpleLangParser
from openai import OpenAI

# Custom Error Listener to catch syntax errors
class SyntaxErrorListener(ErrorListener):
    def __init__(self):
        super(SyntaxErrorListener, self).__init__()
        self.has_error = False
        self.error_message = ""

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.has_error = True
        self.error_message = f"line {line}:{column} {msg}"

def get_grammar_content():
    try:
        with open("SimpleLang.g4", "r") as f:
            return f.read()
    except FileNotFoundError:
        return "Grammar file not found."

def llm_fallback(user_input, grammar_content):
    # 使用云雾AI的Claude API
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
        print(f"LLM Error: {e}")
        return None

def main():
    print("SimpleLang Parser with LLM Fallback")
    print("Type 'exit' to quit.")
    
    grammar_content = get_grammar_content()

    while True:
        try:
            user_input = input("\n> ")
            if user_input.lower() in ["exit", "quit"]:
                break
            
            if not user_input.strip():
                continue

            # Attempt 1: Direct Parse
            input_stream = InputStream(user_input)
            lexer = SimpleLangLexer(input_stream)
            stream = CommonTokenStream(lexer)
            parser = SimpleLangParser(stream)
            
            error_listener = SyntaxErrorListener()
            parser.removeErrorListeners()
            parser.addErrorListener(error_listener)
            
            tree = parser.prog()
            
            if not error_listener.has_error:
                print(f"SUCCESS: Parsed as {tree.toStringTree(recog=parser)}")
            else:
                print(f"Syntax Error: {error_listener.error_message}")
                print("Attempting LLM Fallback...")
                
                translated_command = llm_fallback(user_input, grammar_content)
                
                if translated_command and translated_command != "CANNOT_TRANSLATE":
                    print(f"LLM Suggested: {translated_command}")
                    
                    # Verify the suggestion
                    input_stream_2 = InputStream(translated_command)
                    lexer_2 = SimpleLangLexer(input_stream_2)
                    stream_2 = CommonTokenStream(lexer_2)
                    parser_2 = SimpleLangParser(stream_2)
                    
                    error_listener_2 = SyntaxErrorListener()
                    parser_2.removeErrorListeners()
                    parser_2.addErrorListener(error_listener_2)
                    
                    tree_2 = parser_2.prog()
                    
                    if not error_listener_2.has_error:
                        print(f"SUCCESS (via LLM): Parsed as {tree_2.toStringTree(recog=parser_2)}")
                    else:
                        print(f"LLM Suggestion Failed Validation: {error_listener_2.error_message}")
                else:
                    print("LLM could not translate the input to a valid command.")

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
