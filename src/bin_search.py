def bin_search(xs: list[int], x: int):
    left, right = 0, len(xs) - 1
    for i in range(len(xs) - 1):
        if xs[i] > xs[i + 1]:
            return -1
    while left <= right:
        mid = (left + right) // 2
        if xs[mid] == x:
            return mid
        elif xs[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return -1
