# Custom Counter

A beginner-friendly Python project that demonstrates how to create a customizable counting function. The program performs ascending and descending counts with a configurable step and a short delay between each number.

## Features

- Performs ascending counts
- Performs descending counts
- Allows custom start, end, and step values
- Uses a reusable function
- Adds a delay between numbers for better visualization

## Technologies Used

- Python 3
- `time` module

## How to Run

1. Clone this repository:

```bash
git clone https://github.com/your-username/custom-counter.git
```

2. Navigate to the project folder:

```bash
cd custom-counter
```

3. Run the script:

```bash
python main.py
```

## Example

### Output

```text
COUNTING FROM 1 TO 10 BY 1:
1 2 3 4 5 6 7 8 9 10

COUNTING FROM 10 TO 1 BY 1:
10 9 8 7 6 5 4 3 2 1
```

### Custom Count

```text
Start: 2
End: 20
Step: 3
```

Output:

```text
2 5 8 11 14 17 20
```

## Learning Objectives

This project demonstrates:

- Functions
- Function parameters
- `while` loops
- Conditional statements
- The `sleep()` function
- Custom counting algorithms

## Key Concepts

### Creating a Function

```python
def counter(start, end, step):
```

Creates a reusable counting function.

### Ascending Count

```python
while current <= end:
```

Counts upward until reaching the end value.

### Descending Count

```python
while current >= end:
```

Counts downward until reaching the end value.

### Delay Between Numbers

```python
sleep(0.5)
```

Pauses execution for half a second after each number is displayed.
