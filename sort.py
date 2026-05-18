def bubble_sort(a):
    n = len(a)

    for i in range(n):
        for j in range(n - i - 1):

            if a[j] < a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]

    return a

if __name__ == "__main__":
    print('This is the sort function.')
    unsorted_list = [5, 18, 3, 1]
    sorted_list = bubble_sort(unsorted_list)
    print(sorted_list)