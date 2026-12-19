import math


def main():
    with open('day06-input.txt') as file:
        lines = file.readlines()

    operations = lines[-1].strip().split()
    grid = [list(line) for line in lines[:-1]]
    numbers = [''.join(list(i)).strip() for i in zip(*grid)]
    numbers.pop()  # New lines in input.

    problems = [[]]
    index = 0
    for number in numbers:
        if number == '':
            index += 1
            problems.append([])
        else:
            problems[index].append(int(number))

    answers = []
    for index, problem in enumerate(problems):
        if operations[index] == '+':
            answers.append(sum(problem))
        else:
            answers.append(math.prod(problem))

    print(f"The grand total is {sum(answers)}")


if __name__ == "__main__":
    main()
