# Two Sum
class Solution:
    # Define a method that accepts a list of integers and a target integer.
    # The method returns a list containing the indices of two numbers.
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Initialize an empty dictionary to store previously visited numbers.
        # Key: number from the list.
        # Value: index of that number.

        num_to_index = {}
        # Iterate through the list while retrieving both the index
        # and the corresponding number using enumerate().

        for index, num in enumerate(nums):
            # Calculate the number required to reach the target
            # when added to the current number.

            complement = target - num
            # Check whether the required number has already been visited
            # and stored in the dictionary.

            if complement in num_to_index:
                # Return the index of the previously visited number
                # and the index of the current number.
                # Returning immediately terminates the function.

                return [num_to_index[complement], index]
                        # Store the current number and its corresponding index
            # for subsequent iterations.
            # This occurs after the complement check to prevent
            # using the same element twice.

            num_to_index[num] = index
               # Return an empty list if no matching pair is found.

        return []

# Create an instance of the Solution class.
# This allows us to access and call the methods defined within the class.
solution = Solution()

# Call the twoSum() method using the solution instance.
# Pass a list of integers and a target value of 9 as arguments.
# Print the returned indices of the two numbers that sum to the target.
print(solution.twoSum([2, 7, 11, 15], 9))  # Output: [0, 1]
    

