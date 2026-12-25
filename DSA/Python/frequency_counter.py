def frequency_counter(arr):

    frequency = {}

    for num in arr:

        if num in frequency:
            frequency[num] += 1

        else:
            frequency[num] = 1

    return frequency


def main():
    nums = [1, 2, 2, 3, 3, 3, 4, 4]

    result = frequency_counter(nums)

    print(result)


if __name__ == "__main__":
    main()