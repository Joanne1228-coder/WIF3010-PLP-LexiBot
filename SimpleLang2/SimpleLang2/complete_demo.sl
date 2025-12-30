# Complete SimpleLang Demo - All Features
# This file demonstrates all working CRUD operations including advanced features
# Run with: python execute.py complete_demo.sl

# ===== CREATE OPERATIONS WITH PROPERTIES (C in CRUD) =====

# Create with multiple properties
create student named Alice with grade = 85, age = 20, class = "CS101"
create student named Bob with grade = 92, age = 21, class = "CS101"
create student named Charlie with grade = 78, age = 19, class = "Math101"
create student named David with grade = 95, age = 22, class = "CS101"
create student named Eve with grade = 88, age = 20, class = "Physics"

# Create with single property
create student named Frank with grade = 91

# Basic creates (no properties)
create student named Grace
create student named Henry

# ===== READ OPERATIONS (R in CRUD) =====

# Show all students
show all student

# Show with WHERE clause - by grade
show student where grade equals 95
show student where grade greater than 90
show student where grade less than 80

# Show with WHERE clause - by class
show student where class equals "CS101"
show student where class equals "Math101"
show student where class equals "Physics"

# Show with WHERE clause - by age
show student where age equals 20
show student where age greater than 20
show student where age less than 21

# ===== COUNT OPERATIONS =====

# Count all
how many student

# Count with WHERE clause
how many student where grade greater than 85
how many student where class equals "CS101"
how many student where age less than 21

# ===== AGGREGATION OPERATIONS =====

# Aggregate functions
what is the average of grade
what is the sum of grade
what is the maximum of grade
what is the minimum of age

# Aggregate with WHERE clause
what is the sum of grade where class equals "CS101"
what is the average of grade where class equals "CS101"

# ===== ARITHMETIC OPERATIONS =====

# Basic arithmetic
what is 5 plus 3
what is 20 minus 7
what is 6 times 8
what is 100 divided by 5

# Order of operations
what is 2 plus 3 times 4
what is 10 minus 2 times 3

# More complex calculations
what is 50 plus 25 minus 10
what is 100 divided by 4 times 2

# ===== CREATE DIFFERENT ENTITY TYPES =====

# Create records with IDs
create record with id 1001
create record with id 1002
create record with id 1003

# Create grades
create grade named MidtermGrade
create grade named FinalGrade
create grade named QuizGrade

# Create scores
create score named TestScore1
create score named TestScore2
create score named ProjectScore

# Create classes
create class named CS101
create class named Math101
create class named Physics101

# ===== READ ALL ENTITY TYPES =====

# Show all records
show all record
how many record

# Show all grades
show all grade
how many grade

# Show all scores
show all score
how many score

# Show all classes
show all class
how many class

# ===== FINAL SUMMARY =====

# Count everything
how many student
how many record
how many grade
how many score
how many class

# Show all students one more time
show all student
