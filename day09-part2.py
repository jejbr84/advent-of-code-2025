import numpy


def main():
    with open('day09-input.txt') as file:
        lines = file.readlines()

    coordinates = [tuple([int(num) for num in line.strip().split(',')]) for line in lines]
    coordinates.append(coordinates[0])
    coordinate_count = len(coordinates)

    # max_row = max(coordinates, key=lambda x: x[0])[0]
    # max_col = max(coordinates, key=lambda x: x[1])[1]
    # grid = numpy.array([['.'] * (max_col + 2)] * (max_row + 2))

    max_area = 0
    border_coords = set()
    for i in range(coordinate_count-1):
        row_diff = abs(coordinates[i + 1][0] - coordinates[i][0])
        col_diff = abs(coordinates[i + 1][1] - coordinates[i][1])
        if row_diff > 0:
            min_row = min(coordinates[i][0], coordinates[i + 1][0])
            for row in range(min_row, min_row + row_diff+1):
                border_coords.add((row, coordinates[i][1]))
        elif col_diff > 0:
            min_col = min(coordinates[i][1], coordinates[i + 1][1])
            for col in range(min_col, min_col + col_diff):
                border_coords.add((coordinates[i][0], col))

    print(f'Maximum area is: {max_area}')


if __name__ == "__main__":
    main()
