#!/usr/bin/env python3
"""
SimpleLang 混合翻译演示
展示如何使用云雾AI的Claude模型将自然语言翻译成SimpleLang命令
"""
import sys
import os
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from SimpleLangLexer import SimpleLangLexer
from SimpleLangParser import SimpleLangParser
from executor import InMemoryDatabase, SimpleLangExecutor
from openai import OpenAI

# 自定义错误监听器
class SyntaxErrorListener(ErrorListener):
    def __init__(self):
        super(SyntaxErrorListener, self).__init__()
        self.has_error = False
        self.error_message = ""

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.has_error = True
        self.error_message = f"line {line}:{column} {msg}"

def get_grammar_content():
    """读取语法文件"""
    try:
        with open("SimpleLang.g4", "r") as f:
            return f.read()
    except FileNotFoundError:
        return "Grammar file not found."

def llm_translate(user_input, grammar_content):
    """Use Claude from Yunwu AI to translate natural language to SimpleLang"""
    # Use Yunwu AI's Claude API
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
        print("🤖 正在使用 Claude (云雾AI) 翻译...")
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
        print(f"❌ LLM 错误: {e}")
        return None

def parse_command(command_text):
    """解析命令"""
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
        
        return tree, None
    except Exception as e:
        return None, str(e)

def execute_command(command_text, db):
    """解析并执行命令"""
    tree, error = parse_command(command_text)
    
    if error:
        return None, error
    
    try:
        executor = SimpleLangExecutor(db)
        result = executor.visit(tree)
        return result, None
    except Exception as e:
        return None, str(e)

def demo():
    """运行演示"""
    print("=" * 70)
    print("SimpleLang 混合翻译演示 - 使用云雾AI的Claude模型")
    print("=" * 70)
    print()
    
    # 初始化数据库
    db = InMemoryDatabase()
    
    # 添加示例数据
    print("📊 初始化数据库...")
    db.create('student', {'name': 'Alice', 'grade': 85, 'age': 20, 'class': 'CS101'})
    db.create('student', {'name': 'Bob', 'grade': 92, 'age': 21, 'class': 'CS101'})
    db.create('student', {'name': 'Charlie', 'grade': 78, 'age': 19, 'class': 'Math101'})
    db.create('student', {'name': 'David', 'grade': 95, 'age': 22, 'class': 'CS101'})
    db.create('student', {'name': 'Eve', 'grade': 88, 'age': 20, 'class': 'Physics'})
    print("✓ 已添加 5 个学生记录\n")
    
    # 读取语法
    grammar_content = get_grammar_content()
    
    # 测试用例
    test_cases = [
        "show me all students",
        "find students with grade greater than 90",
        "给我看看所有CS101班的学生",
        "create a new student named Frank with grade 87 age 21 in CS101",
        "update Alice's grade to 90",
    ]
    
    print("=" * 70)
    print("开始演示")
    print("=" * 70)
    print()
    
    for i, natural_input in enumerate(test_cases, 1):
        print(f"\n{'=' * 70}")
        print(f"测试 {i}/{len(test_cases)}")
        print(f"{'=' * 70}")
        print(f"📝 自然语言输入: {natural_input}")
        print()
        
        # 尝试直接解析
        tree, error = parse_command(natural_input)
        
        if tree:
            print("✓ 直接解析成功!")
            result, exec_error = execute_command(natural_input, db)
            if result:
                print(f"📤 执行结果:\n{result}")
            else:
                print(f"❌ 执行错误: {exec_error}")
        else:
            print(f"❌ 直接解析失败: {error}")
            print()
            
            # 使用LLM翻译
            translated = llm_translate(natural_input, grammar_content)
            
            if translated and translated != "CANNOT_TRANSLATE":
                print(f"💡 Claude 翻译结果: {translated}")
                print()
                
                # 验证翻译结果
                tree2, error2 = parse_command(translated)
                
                if tree2:
                    print("✓ 翻译结果解析成功!")
                    result, exec_error = execute_command(translated, db)
                    if result:
                        print(f"📤 执行结果:\n{result}")
                    else:
                        print(f"❌ 执行错误: {exec_error}")
                else:
                    print(f"❌ 翻译结果解析失败: {error2}")
            else:
                print("❌ Claude 无法翻译此输入")
        
        print()
    
    print("=" * 70)
    print("演示完成!")
    print("=" * 70)
    print()
    print("💡 提示:")
    print("  - 直接解析: 输入符合SimpleLang语法时直接解析执行")
    print("  - LLM翻译: 输入为自然语言时，使用Claude翻译成SimpleLang")
    print("  - API配置: 使用云雾AI (https://yunwu.ai/) 的Claude模型")
    print("  - 模型: claude-haiku-4-5-20251001")
    print()

if __name__ == "__main__":
    demo()
