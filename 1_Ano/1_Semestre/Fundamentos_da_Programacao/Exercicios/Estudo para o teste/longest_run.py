def longest_run(numbers):
    if len(numbers) == 0:
        return 0
    biggest_streak = 0
    current_streak = 0
    for n in range(len(numbers)-1):
        if numbers[n] == numbers[n+1]:
            current_streak += 1
        else:
            if current_streak >= biggest_streak:
                biggest_streak = current_streak + 1
            current_streak = 0
    if current_streak >= biggest_streak:
        biggest_streak = current_streak + 1
    return biggest_streak


print(longest_run([5]))
