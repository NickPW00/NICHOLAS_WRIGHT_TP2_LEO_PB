def partition_select(arr, left, right):
    copies = 0
    x = arr[right]
    i = left
    for j in range(left, right):
        if arr[j] <= x:
            arr[i], arr[j] = arr[j], arr[i]
            copies += 2
            i += 1
    arr[i], arr[right] = arr[right], arr[i]
    copies += 2
    return i, copies


def kthSmallest(arr, left, right, k):
    copies = 0
    recursions = 1

    if k > 0 and k <= right - left + 1:
        index, cop = partition_select(arr, left, right)
        copies += cop

        if index - left == k - 1:
            return arr[index], copies, recursions

        if index - left > k - 1:
            valor, cop_r, rec_r = kthSmallest(arr, left, index - 1, k)
        else:
            valor, cop_r, rec_r = kthSmallest(arr, index + 1, right, k - index + left - 1)

        copies += cop_r
        recursions += rec_r
        return valor, copies, recursions

    return None, copies, recursions