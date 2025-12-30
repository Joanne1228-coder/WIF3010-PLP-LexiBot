# Advanced SimpleLang Demo - Testing WHERE clauses and Properties
# Run with: python execute.py advanced_demo.sl

# ===== CREATE WITH PROPERTIES =====

create student named Alice with grade = 85, age = 20, class = "CS101"
create student named Bob with grade = 92, age = 21, class = "CS101"
create student named Charlie with grade = 78, age = 19, class = "Math101"
create student named David with grade = 95, age = 22, class = "CS101"
create student named Eve with grade = 88, age = 20, class = "Physics"

# ===== READ WITH WHERE CLAUSE =====

# Find students with specific grades
show student where grade equals 95
show student where grade greater than 90
show student where grade less than 80

# Find students by class
show student where class equals "CS101"
show student where class equals "Math101"

# Find students by age
show student where age equals 20
show student where age greater than 20

# ===== COUNT WITH WHERE CLAUSE =====

how many student where grade greater than 85
how many student where class equals "CS101"
how many student where age less than 21

# ===== AGGREGATIONS =====

what is the average of grade
what is the sum of grade where class equals "CS101"
what is the maximum of grade
what is the minimum of age

# ===== SHOW ALL =====

show all student
how many student
