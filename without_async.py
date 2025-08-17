import random
import time

def create_main_list():
    # Create a list with 30 random integers between 1 and 100
    main_list = [random.randint(1, 100) for _ in range(30)]
    print(f"Main list created: {main_list}")
    return main_list

def create_sub_lists_into_chunks(main_list, chunk_size=10):
    # Divide the main list into smaller sub-lists (chunks)
    sub_lists = []
    # Iterate through the main list in steps of `chunk_size`
    for i in range(0, len(main_list), chunk_size):
        # Slice the list to create a sub-list and append it
        sub_lists.append(main_list[i:i + chunk_size])
    print(f"Sub-lists created: {sub_lists}")
    return sub_lists

def sum_list(sub_list):
    # Calculate the sum of a single sub-list
    total = sum(sub_list)
    print(f"Sum of sub-list {sub_list} is {total}")
    # Simulate a time-consuming operation
    time.sleep(2)  
    return total

def main():
    # Step 1: Create the main list of numbers
    main_list = create_main_list()
    # Step 2: Divide the main list into chunks
    sub_lists = create_sub_lists_into_chunks(main_list)
    
    # Step 3: Process each sub-list and store the results in a new list
    # This uses a list comprehension to apply the sum_list function to each chunk
    result = [sum_list(sub_list) for sub_list in sub_lists]
    # Step 4: Calculate the final total sum
    print(f"Total sum of all sub-lists: {sum(result)}")

if __name__ == "__main__":
    # Measure the total execution time of the program
    time_start = time.time()
    main()
    time_end = time.time()
    # Print the total execution time, formatted to two decimal places
    print(f"Execution time: {time_end - time_start:.2f} seconds")
    print("All tasks completed.")