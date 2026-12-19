def main():
    with open('day09-input.txt') as file:
        lines = file.readlines()

    coordinates = [tuple([int(num) for num in line.strip().split(',')]) for line in lines]
    coordinate_count = len(coordinates)

    max_area = 0
    for i in range(coordinate_count):
        for j in range(i, coordinate_count):
            area = (coordinates[i][0] - coordinates[j][0] + 1) * (coordinates[i][1] - coordinates[j][1] + 1)
            max_area = max(max_area, area)

    print(f'Maximum area is: {max_area}')


if __name__ == "__main__":
    main()
