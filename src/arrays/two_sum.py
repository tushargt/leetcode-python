# brute force - O(n^2)
def two_sum(nums, target):
    n = len(nums)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    return [] # No solution found

if __name__ == '__main__':
    print(two_sum([2, 7, 11, 15], 9))