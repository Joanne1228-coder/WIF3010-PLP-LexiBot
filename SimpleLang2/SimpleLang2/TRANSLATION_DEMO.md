# SimpleLang Claude Translation Demo

## Overview
This project demonstrates how to use **Yunwu AI's Claude model** to translate natural language (English or Chinese) into SimpleLang commands.

## API Configuration

The code has been configured to use:
- **Base URL**: `https://yunwu.ai/v1`
- **API Key**: `sk-KgnQHw9ulBYq84cpiJvoGNY5wcrZK5xY6UZLbb3yeaut0rB7`
- **Model**: `claude-haiku-4-5-20251001`

## How It Works

### 1. Direct Parsing
If your input already follows SimpleLang syntax, it will be parsed and executed directly.

Example:
```
Input: show all student
✓ Parsed and executed successfully
```

### 2. LLM Translation (Fallback)
If your input is natural language or has syntax errors, Claude will translate it to proper SimpleLang syntax.

Examples:
```
Input: show me all students
❌ Parse failed (plural "students")
🤖 Claude translates to: show all student
✓ Executed successfully

Input: 给我看看所有CS101班的学生
❌ Parse failed (Chinese input)
🤖 Claude translates to: show all student where class equals "CS101"
✓ Executed successfully
```

## Key Translation Rules

Claude follows these strict rules when translating:

1. **Use SINGULAR forms**: `student`, `record`, `grade` (NOT `students`, `records`)
2. **Lowercase keywords**: `create`, `show`, `find`, `update`, `delete`
3. **Multi-word operators**: `greater than`, `less than`, `equals` (NOT `greater`, `less`)
4. **English output only**: All translated commands are in English
5. **Proper syntax patterns**: Follows SimpleLang grammar exactly

## Running the Demo

### Option 1: Run the Demo Script
```bash
python3 demo_translation.py
```

This will run 5 test cases showing:
- Natural language to SimpleLang translation
- Chinese to English SimpleLang translation
- Syntax correction
- Command execution

### Option 2: Interactive Mode
```bash
python3 interactive.py
```

Then type natural language commands:
```
> show me all students
🤖 Attempting LLM Fallback...
💡 LLM Suggested: show all student
✓ Found 5 student(s):
  ...

> 给我看看所有学生
🤖 Attempting LLM Fallback...
💡 LLM Suggested: show all student
✓ Found 5 student(s):
  ...
```

### Option 3: Parser with Fallback
```bash
python3 main.py
```

Similar to interactive mode but without execution.

## Example Translations

| Natural Language Input | Claude Translation |
|------------------------|-------------------|
| `show me all students` | `show all student` |
| `find students with grade greater than 90` | `find student where grade greater than 90` |
| `给我看看所有CS101班的学生` | `show all student where class equals "CS101"` |
| `create a new student named Frank with grade 87` | `create student named Frank with grade = 87` |

## SimpleLang Syntax Reference

### CREATE
```
create student named Alice
add student named Bob with grade = 85
insert student named Charlie with grade = 90, age = 20, class = "CS101"
```

### READ
```
show all student
find student where grade greater than 80
display student where class equals "CS101"
get student named Alice
```

### UPDATE
```
update student named Alice where id equals 1 set grade = 90
modify student where name equals "Bob" set score = 95
```

### DELETE
```
delete student where id equals 1
remove student named Bob
```

### QUERY
```
what is 5 plus 3
how many student
which student where grade greater than 80
```

## Files Modified

1. **`main.py`** - Parser with Claude translation fallback
2. **`interactive.py`** - Interactive shell with Claude translation
3. **`demo_translation.py`** - Demonstration script (NEW)

All three files now use:
- Yunwu AI's Claude API
- Enhanced prompts with detailed syntax rules
- English-only output enforcement

## Environment Variables (Optional)

You can override the default API key:
```bash
export YUNWU_API_KEY="your-api-key-here"
python3 demo_translation.py
```

## Notes

- The translation is **deterministic** (temperature=0) for consistent results
- Claude is instructed to output **only English** commands
- All grammar rules are embedded in the prompt for accurate translation
- If translation fails, Claude returns `"CANNOT_TRANSLATE"`

## Success Metrics

From the demo run:
- ✅ Plural to singular conversion works
- ✅ Chinese to English translation works  
- ✅ Syntax correction works
- ✅ All outputs are in English
- ✅ Commands follow SimpleLang grammar strictly
