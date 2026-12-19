def main():
    with open('day02-input.txt') as file:
        lines = file.readlines()[0].split(',')

    ranges = [tuple(line.split('-')) for line in lines]

    invalid_id_sum = 0
    for id_range in ranges:
        range_min = int(id_range[0])
        range_max = int(id_range[1])
        for id in range(range_min, range_max + 1):
            id_str = str(id)
            if len(id_str) % 2 != 0:
                continue

            if id_str[0:len(id_str) // 2] == id_str[len(id_str) // 2:]:
                invalid_id_sum += id

    print(f'Sum of invalid IDs is {invalid_id_sum}')


if __name__ == "__main__":
    main()

# 19219508902