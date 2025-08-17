import asyncio
import random
import time

def create_main_list():
    # Creates a list of 30 random integers between 1 and 100
    main_list = [random.randint(1, 100) for _ in range(30)]
    print(f"Main list created: {main_list}")
    return main_list

def create_sub_lists_into_chunks(main_list, chunk_size=10):
    # Divides the main list into smaller sub-lists (chunks)
    sub_lists = []
    # Iterates through the main list in steps of `chunk_size`
    for i in range(0, len(main_list), chunk_size):
        # Slices the list to create a sub-list and appends it
        sub_lists.append(main_list[i:i + chunk_size])
    print(f"Sub-lists created: {sub_lists}")
    return sub_lists

async def sum_list(sub_list):
    # Asynchronous function to calculate the sum of a sub-list
    total = sum(sub_list)
    print(f"Sum of sub-list {sub_list} is {total}")
    # Simulates a time-consuming I/O-bound operation, allowing other tasks to run
    await asyncio.sleep(2)
    return total

async def main():
    # Step 1: Create the main list of numbers
    main_list = create_main_list()
    # Step 2: Divide the main list into chunks
    sub_lists = create_sub_lists_into_chunks(main_list)

    # Step 3: Create a list of tasks for each sub-list
    # The tasks are created but not yet executed
    tasks = []
    for sub_list in sub_lists:
        tasks.append(asyncio.create_task(sum_list(sub_list)))
    
    # Step 4: Run all tasks concurrently and gather their results
    # `asyncio.gather` waits for all tasks to complete before continuing
    results = await asyncio.gather(*tasks)
    # Step 5: Calculate the final total sum
    print(f"Total sum of all sub-lists: {sum(results)}")

if __name__ == "__main__":
    # Start the timer to measure total execution time
    time_start = time.time()
    # Run the main asynchronous function
    asyncio.run(main())
    # Stop the timer
    time_end = time.time()
    # Print the total execution time, formatted to two decimal places
    print(f"Execution time: {time_end - time_start:.2f} seconds")
    print("All tasks completed.")