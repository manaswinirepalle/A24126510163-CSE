n1, n2 = map(int, input().split())

arr1 = list(map(int, input().split()))
arr2 = list(map(int, input().split()))

merged = sorted(arr1 + arr2)

length = len(merged)

if length % 2 == 1:
    print(merged[length // 2])
else:
    median = (merged[length // 2 - 1] + merged[length // 2]) / 2
    if median == int(median):
        print(int(median))
    else:
        print(median)