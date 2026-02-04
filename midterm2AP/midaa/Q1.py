import threading                 # Used to create and manage multiple threads
import random as rnd            # Alias for random module to generate random numbers

# This function generates two lists of random integers
def generate_lists(size=10000, min_val=1, max_val=1000):
    # TODO:
    # Use a list comprehension to create 'list1' with 'size' random integers between min_val and max_val
    # Do the same to create 'list2'
    # Example: list1 = [rnd.randint(min_val, max_val) for _ in range(size)]
    return (list1, list2)  # Return the two generated lists as a tuple

# This function computes the sum of elements from list1 and list2 within a specific range
# The result is stored in the 'result' list from index 'start' to 'end'
def elementwise_sum(list1, list2, result, start, end
            # TODO: finish function signature by closing parentheses and colon
            ):
    # TODO:
    # Use a for loop to iterate from 'start' to 'end'
    # For each index i, compute list1[i] + list2[i] and store it in result[i]
    pass

# This function performs element-wise addition of two lists using multithreading
def parallel_sum(list1, list2, num_threads=4):
    # TODO:
    # Calculate the length of the input lists (assume both lists are of the same length)
    # Initialize an empty result list of the same size with zeros
    # Create an empty list to store thread objects
    # Determine the chunk size (i.e., how many elements each thread will process)
    
    # Loop over the number of threads
        # Calculate the start and end index for each thread
        # For the last thread, make sure it processes until the end of the list
        # Create a new thread targeting the elementwise_sum function
        # Pass the required arguments: list1, list2, result, start, end
        # Append the thread to the list and start it
    
    # After all threads are started, loop through the list of threads and join them
    # This ensures the main thread waits for all threads to finish

    return res  # Return the final result list after all threads are complete
