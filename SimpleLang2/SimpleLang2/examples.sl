# SimpleLang Examples - Valid Grammar Commands
# Run this file with: python run.py examples.sl

# Variable assignments and arithmetic
x = 10;
y = 20;
result = x + y * 2;

# Conditional statements
if (result > 30) {
    status = true;
} else {
    status = false;
}

# Nested conditions
score = 85;
if (score >= 90) {
    grade = "A";
} else {
    if (score >= 80) {
        grade = "B";
    } else {
        grade = "C";
    }
}

# While loops
counter = 0;
sum = 0;
while (counter < 5) {
    sum = sum + counter;
    counter = counter + 1;
}

# For loops
total = 0;
for (i = 1; i <= 10; i = i + 1) {
    total = total + i;
}

# Function definitions
function factorial(n) {
    if (n <= 1) {
        return 1;
    } else {
        return n * factorial(n - 1);
    }
}

# Function calls
fact5 = factorial(5);

# Array operations
numbers = [1, 2, 3, 4, 5];
first = numbers[0];
last = numbers[4];

# Boolean operations
isValid = true;
isComplete = false;
bothTrue = isValid && isComplete;
eitherTrue = isValid || isComplete;
notValid = !isValid;
