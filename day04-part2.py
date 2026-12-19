import numpy


def main():
    with open('day04-input.txt') as file:
        lines = file.readlines()

    grid = numpy.array([list(line.strip()) for line in lines])
    row_count = len(grid)
    col_count = len(grid[0])

    accessible = 0
    working = True
    while working:
        accessible_round = 0
        removal_candidates = []
        for (row_index, col_index), value in numpy.ndenumerate(grid):
            if value == '@':
                sub_grid = grid[
                    max(0, row_index - 1):min(row_count, row_index + 1) + 1,
                    max(0, col_index - 1):min(col_count, col_index + 1) + 1]
                rolls = len(sub_grid[sub_grid == '@'])
                if rolls <= 4:
                    accessible_round += 1
                    removal_candidates.append((row_index, col_index))

        if accessible_round == 0:
            working = False
        else:
            accessible += accessible_round
            for row_index, col_index in removal_candidates:
                grid[row_index, col_index] = '.'

    print(f'Accessible rolls is {accessible}')


if __name__ == "__main__":
    main()
