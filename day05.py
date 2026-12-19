def main():
    with open('day05-input.txt') as file:
        lines = file.readlines()

    id_ranges = []
    ingredient_ids = []
    ranges_part = True
    for line in lines:
        if line == '\n':
            ranges_part = False
        elif ranges_part:
            id_ranges.append(tuple([int(id) for id in line.strip().split('-')]))
        else:
            ingredient_ids.append(int(line.strip()))

    fresh_ids = []
    for id in ingredient_ids:
        for id_range in id_ranges:
            if id_range[0] <= id <= id_range[1]:
                fresh_ids.append(id)
                break

    print(f'Number of fresh ingredients: {len(fresh_ids)}')


if __name__ == "__main__":
    main()
