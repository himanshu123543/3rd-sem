# Q4: User-defined functions on a list
def calculate_mean(nums):
    return sum(nums) / len(nums)

def find_max_min(nums):
    return max(nums), min(nums)

def calculate_sum(nums):
    return sum(nums)

def count_above_average(nums):
    avg = calculate_mean(nums)
    count = 0
    for x in nums:
        if x > avg:
            count += 1
    return count

numbers = [63, 47, 62, 29, 69, 53, 53, 32, 54, 56]

print("Numbers:", numbers)
print("Mean:", calculate_mean(numbers))
maximum, minimum = find_max_min(numbers)
print("Maximum:", maximum)
print("Minimum:", minimum)
print("Sum:", calculate_sum(numbers))
print("Count greater than average:", count_above_average(numbers))
