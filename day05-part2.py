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

    merging = True
    while merging:
        changed = False
        for index, id_range in enumerate(id_ranges):
            for index2, id_range2 in enumerate(id_ranges):
                if (id_range != id_range2 and
                        (id_range2[0] <= id_range[0] <= id_range2[1] or
                         id_range2[0] <= id_range[1] <= id_range2[1])):
                    # Merge ranges
                    id_ranges[index] = (min(id_range[0], id_range2[0]), max(id_range[1], id_range2[1]))
                    id_ranges.pop(index2)
                    changed = True
                    break

            if changed:
                break

        if not changed:
            merging = False

    fresh_id_count = 0
    # Use set to remove duplicates.
    for id_range in set(id_ranges):
        fresh_id_count += id_range[1] - id_range[0] + 1

    print(f'Number of fresh ingredients: {fresh_id_count}')


if __name__ == "__main__":
    main()
