## Repository Overview

This repository explores the concepts of Asynchronous and Sequential programming in Python, focusing on their differences and practical applications. The examples provided demonstrate how tasks can be managed and executed in both paradigms, highlighting the benefits and trade-offs of each approach.

### Sequential Programming

Sequential programming executes tasks one after another. Each operation must complete before the next begins. This approach is straightforward but can be inefficient when dealing with I/O-bound or long-running operations, as the program waits for each task to finish before moving on.

**Example:**

```python
def task_1():
    print("Starting task 1")
    # Simulate a long-running operation
    time.sleep(2)
    print("Task 1 completed")

def task_2():
    print("Starting task 2")
    time.sleep(2)
    print("Task 2 completed")

task_1()
task_2()
```

**Output:**
```
Starting task 1
Task 1 completed
Starting task 2
Task 2 completed
```

In this example, `task_2` starts only after `task_1` finishes.

### Asynchronous Programming

Asynchronous programming allows tasks to run independently of the main program flow, enabling other operations to proceed while waiting for long-running tasks to complete. This is especially useful for I/O-bound tasks, such as network requests or file operations.

**Example:**

```python
import asyncio

async def task_1():
    print("Starting task 1")
    await asyncio.sleep(2)
    print("Task 1 completed")

async def task_2():
    print("Starting task 2")
    await asyncio.sleep(2)
    print("Task 2 completed")

async def main():
    await asyncio.gather(task_1(), task_2())

asyncio.run(main())
```

**Output:**
```
Starting task 1
Starting task 2
Task 1 completed
Task 2 completed
```

Here, both tasks start nearly simultaneously and complete after two seconds, demonstrating the efficiency of asynchronous execution.

### Key Differences

- **Execution Order:** Sequential programming runs tasks one after another; asynchronous programming can run tasks concurrently.
- **Efficiency:** Asynchronous programming can improve performance for I/O-bound operations by not blocking the main thread.
- **Complexity:** Asynchronous code can be more complex to write and understand, but it offers significant performance benefits in the right scenarios.

This repository provides hands-on examples to help you understand and apply both programming paradigms in Python.

- **[Example with secuencial programming](without_async.py)**
- **[Example with asyncronouns programming](with_async.py)**

If you want to test this code, you can use Programiz (online compiler) to test both files:

- **[Example with secuencial programming in Programiz](https://www.programiz.com/online-compiler/9X18WWT3NQnOP)**
- **[Example with asyncronouns programming in Programiz](https://www.programiz.com/online-compiler/8V4iAkJ7HG1HJ)**