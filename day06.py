import math


def main():
    with open('day06-input.txt') as file:
        lines = file.readlines()

    line_lists = []
    operations = []
    for index, line in enumerate(lines):
        if index == len(lines) - 1:
            operations = line.strip().split()
        else:
            line_lists.append([int(value) for value in line.strip().split()])

    problems = [item for item in zip(*line_lists)]
    answers = []
    for index, problem in enumerate(problems):
        if operations[index] == '+':
            answers.append(sum(problem))
        else:
            answers.append(math.prod(problem))

    print(f"The grand total is {sum(answers)}")


if __name__ == "__main__":
    main()
