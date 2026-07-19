def max_product_triplet(arr):
    n = len(arr)

    if n < 3:
        return "Array must contain at least 3 elements"

    arr.sort()

    product1 = arr[-1] * arr[-2] * arr[-3]

    # Product of two smallest and the largest number
    product2 = arr[0] * arr[1] * arr[-1]

    if product1 > product2:
        return (arr[-3], arr[-2], arr[-1]), product1
    else:
        return (arr[0], arr[1], arr[-1]), product2


arr = [-10, -3, 5, 6, -20]
triplet, product = max_product_triplet(arr)

print("Triplet with maximum product:", triplet)
print("Maximum Product:", product)