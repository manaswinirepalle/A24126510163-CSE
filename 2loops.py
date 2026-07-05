arr = [2, -3, 4, -1, 2, 1, -5, 4]
n = len(arr)

max_sum = arr[0]

for i in range(n):
    current_sum = 0
    for j in range(i, n):
        current_sum += arr[j]

        if current_sum > max_sum:
            max_sum = current_sum

print("Maximum Subarray Sum:", max_sum)