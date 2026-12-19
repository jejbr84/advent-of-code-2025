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

    manifold_int = numpy.zeros((row_count, col_count), dtype=int)
    for col_index in range(col_count):
        if manifold[-1][col_index] == '|':
            manifold_int[-1][col_index] = 1

    for row_index in range(row_count - 2, 0, -1):
        for col_index in range(col_count):
            if manifold[row_index][col_index] == '|':
                if manifold[row_index + 1][col_index] == '^':
                    manifold_int[row_index][col_index] = (
                            manifold_int[row_index + 1][col_index - 1] + manifold_int[row_index + 1][col_index + 1])
                else:
                    manifold_int[row_index][col_index] = manifold_int[row_index + 1][col_index]

    start = numpy.where(manifold == 'S')
    print(f'Number of different timelines is {manifold_int[start[0][0] + 1][start[1][0]]}')


if __name__ == "__main__":
    main()
