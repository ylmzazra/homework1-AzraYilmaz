
numbers = input("Enter numbers separated by space: ")


numbers_list = numbers.split()


numbers_list = [int(num) for num in numbers_list]


if len(numbers_list) == 0:
    print("No numbers entered.")
else:
    
    largest = numbers_list[0]

    
    for num in numbers_list:
        if num > largest:
            largest = num

    print("Largest element is:", largest)