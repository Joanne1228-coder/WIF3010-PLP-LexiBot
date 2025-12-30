# SimpleLang Parser with Execution Engine

This project implements a natural language parser based on a custom ANTLR4 grammar (`SimpleLang.g4`). It features:
- **In-memory database** for actual command execution
- **LLM fallback** mechanism using OpenAI's API to translate natural language
- **Interactive shell** for real-time command execution
- **Batch processing** for `.sl` script files

## Prerequisites

- Python 3
- Java (for ANTLR4 generation)
- OpenAI API Key (optional, for LLM fallback)

## Installation

1.  **Install Python Dependencies:**
    ```bash
    pip install antlr4-python3-runtime openai antlr4-tools
    ```

2.  **Generate Parser Code (if modifying grammar):**
    ```bash
    antlr4 -Dlanguage=Python3 -visitor -o . SimpleLang.g4
    ```

## Usage

### Option 1: Interactive Shell (Recommended)

Run the interactive shell with in-memory database:

```bash
python interactive.py
```

**Features:**
- Auto-seeded with sample data
- Real-time command execution
- LLM fallback for natural language (if API key set)
- Special commands:
  - `seed` - Add sample data
  - `show db` - Display all data
  - `clear` - Clear database
  - `exit` - Quit

**Example session:**
```
> show all student
✓ Found 5 student(s):
  {'_id': 1, '_type': 'student', 'name': 'Alice', 'grade': 85, ...}
  ...

> how many student
✓ Count: 5 student(s)

> what is 10 plus 5
✓ Result: 15.0
```

### Option 2: Batch Execution

Execute commands from a `.sl` file:

```bash
python execute.py demo.sl
```

This will:
- Execute each command line by line
- Show results for each operation
- Display final database state
- Provide execution summary

### Option 3: Original Parser (No Execution)

For syntax validation only:

```bash
python main.py
```

## Examples

### Working Commands (Strict Syntax)

**Note:** Use singular forms (`student` not `students`)

```
# Create operations
create student named Alice
create student named Bob
create record with id 100

# Read operations
show all student
show all record

# Count queries
how many student

# Arithmetic
what is 5 plus 3
what is 100 divided by 4
what is 2 plus 3 times 4
```

### Natural Language (Requires OpenAI API Key)

Set your API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

Then use natural language in `interactive.py`:
- "Add a new student called Alice"
- "Show me all the students"
- "How many students are there?"
- "Calculate 15 plus 27"

The LLM will translate these to valid SimpleLang commands.

## Files

### Core System
*   `SimpleLang.g4` - ANTLR4 grammar definition
*   `executor.py` - In-memory database and execution engine
*   `interactive.py` - Interactive shell with execution
*   `execute.py` - Batch file executor

### Examples
*   `demo.sl` - Basic working examples
*   `complete_demo.sl` - Comprehensive feature demonstration
*   `natural_examples.sl` - Natural language style examples

### Original Files
*   `main.py` - Original parser with LLM fallback (no execution)
*   `run.py` - Original script runner
*   `SimpleLangLexer.py`, `SimpleLangParser.py`, etc. - Generated ANTLR4 files

## Quick Start

```bash
# Try the interactive shell
python interactive.py

# Or run a demo script
python execute.py complete_demo.sl
```

## Grammar Notes

- Use **singular** object types: `student`, `record`, `grade`, etc.
- Multi-word operators: `greater than`, `less than`, `equal to`
- Supported objects: student, mark, grade, score, class, subject, test, record
- Arithmetic operators: `plus`, `minus`, `times`, `divided by`
