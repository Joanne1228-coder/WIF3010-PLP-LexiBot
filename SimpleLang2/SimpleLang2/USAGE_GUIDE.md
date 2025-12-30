# SimpleLang Usage Guide

## Quick Start

### 1. Run a Demo Script
```bash
python execute.py complete_demo.sl
```

You'll see output like:
```
> create student named Alice
Line 6: ✓ Created student: {'_id': 1, '_type': 'student', 'name': 'Alice'}

> show all student
Line 13: ✓ Found 5 student(s):
  {'_id': 1, '_type': 'student', 'name': 'Alice'}
  ...
```

### 2. Try Interactive Mode
```bash
python interactive.py
```

Then type commands:
```
> create student named John
✓ Created student: {'_id': 6, '_type': 'student', 'name': 'John'}

> show all student
✓ Found 6 student(s):
  ...

> what is 25 times 4
✓ Result: 100.0
```

## Command Reference

### CREATE Commands
```
create student named Alice
create student named Bob
create record with id 100
create grade named MathGrade
create score named TestScore
create class named CS101
```

### READ Commands
```
show all student
show all record
show all grade
show all score
show all class
```

### COUNT Commands
```
how many student
how many record
how many grade
```

### ARITHMETIC Commands
```
what is 5 plus 3
what is 20 minus 7
what is 6 times 8
what is 100 divided by 5
what is 2 plus 3 times 4
```

## Important Syntax Rules

### ✅ DO:
- Use **singular** forms: `student`, `record`, `grade`
- Use multi-word operators: `greater than`, `less than`
- Use lowercase for keywords: `create`, `show`, `what is`

### ❌ DON'T:
- Use plural forms: ~~`students`~~, ~~`records`~~
- Use single-word comparisons: ~~`greater`~~ (use `greater than`)
- Mix case: ~~`Create`~~, ~~`SHOW`~~

## File Structure

```
SimpleLang/
├── SimpleLang.g4           # Grammar definition
├── executor.py             # Execution engine
├── interactive.py          # Interactive shell ⭐
├── execute.py              # Batch executor ⭐
├── main.py                 # Original parser
├── demo.sl                 # Basic examples ⭐
├── complete_demo.sl        # Full examples ⭐
└── README.md               # Documentation
```

## Troubleshooting

### Error: "mismatched input 'students'"
**Problem:** Using plural form
**Solution:** Use singular: `student` instead of `students`

### Error: "mismatched input 'greater'"
**Problem:** Incomplete comparison operator
**Solution:** Use full operator: `greater than` instead of `greater`

### No output when running interactive.py
**Problem:** Waiting for input
**Solution:** Type a command and press Enter

## Advanced Features (Coming Soon)

The grammar supports these features, but they need implementation:

- UPDATE operations with filters
- DELETE operations with conditions
- SORT operations
- Complex WHERE clauses
- Aggregate functions (sum, average, etc.)

## Examples by Category

### Student Management
```
create student named Alice
create student named Bob
show all student
how many student
```

### Record Tracking
```
create record with id 100
create record with id 200
show all record
how many record
```

### Mathematics
```
what is 10 plus 5          # Result: 15.0
what is 100 divided by 4   # Result: 25.0
what is 2 plus 3 times 4   # Result: 14.0 (follows order of operations)
```

## Tips

1. **Start with demo files**: Run `python execute.py complete_demo.sl` to see all features
2. **Use interactive mode for testing**: `python interactive.py` is great for experimentation
3. **Check the database**: Use `show db` in interactive mode to see all data
4. **Clear and restart**: Use `clear` command to reset the database
5. **Read error messages**: They usually tell you exactly what's wrong

## Getting Help

- Check `README.md` for installation and setup
- Look at `demo.sl` and `complete_demo.sl` for working examples
- Review `SimpleLang.g4` to understand the grammar
- Use `show db` to inspect current database state
