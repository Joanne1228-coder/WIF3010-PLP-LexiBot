# Natural Language CRUD Examples for SimpleLang
# These demonstrate the natural language-like syntax supported by the grammar
# Run with: python main.py (interactive mode)
# Or create a runner that processes .sl files line by line

# ===== CREATE OPERATIONS =====
create student named Alice
add a new student named Bob with id = 101
insert student named Charlie with grade = 85, class = "Math101"
new record named David with score = 92

# ===== READ OPERATIONS =====
show all students
display students where grade is greater than 80
list all students sorted by name
get students where age is above 18 and class equals "CS101"
find student named Alice
retrieve all records sorted by score descending

# ===== UPDATE OPERATIONS =====
update student named Bob where id equals 101 set grade = 95
modify student where name is "Alice" set score = 88, class = "Physics"
change student named Charlie where class equals "Math101" set grade = 90
edit record where id is 5 set mark = 100

# ===== DELETE OPERATIONS =====
delete student where id equals 101
remove student named Bob where grade is less than 50
erase record where score is below 40

# ===== QUERY OPERATIONS =====
what is 5 plus 3
what is 10 times 2
what is the average of score
what is the sum of marks where class equals "Math101"
how many students
how many students where grade is greater than 70
which students where age is at least 18

# ===== MARK OPERATIONS =====
sum marks
average grades where class equals "CS101"
total scores for students where age is above 20
calculate total of marks
compute average marks where subject is "Math"

# ===== VALIDATION STATEMENTS =====
student must have grade greater than 0
student should have age at least 18
record cannot have score above 100
grade may not be less than 0

# ===== COMPLEX QUERIES =====
show all students where grade is greater than 80 and age is less than 25 sorted by grade descending
find students where score is between 70 and 90
display students where class in ("Math101", "CS101", "Physics")
get students where name like "A%"

# ===== ARITHMETIC EXPRESSIONS =====
what is 15 plus 7
what is 100 minus 45
what is 8 times 12
what is 100 divided by 4
what is the maximum of score where class equals "Math101"
what is the minimum of age
what is the count of students where grade is above 50
