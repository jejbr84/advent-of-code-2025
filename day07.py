import numpy


def main():
    with open('day07-input.txt') as file:
        lines = file.readlines()

    manifold = numpy.array([list(line.strip()) for line in lines])
    row_count = len(manifold)
    col_count = len(manifold[0])
    split_count = 0
    for row_index in range(1, row_count):
        for col_index in range(col_count):
            if manifold[row_index - 1][col_index] == 'S' or manifold[row_index - 1][col_index] == '|':
                if manifold[row_index][col_index] == '^':
                    split_count += 1
                    manifold[row_index][col_index - 1] = '|'
                    manifold[row_index][col_index + 1] = '|'
                else:
                    manifold[row_index][col_index] = '|'

    print(f'Split count is {split_count}')


if __name__ == "__main__":
    main()
