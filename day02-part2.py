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
            for i in range(1, len(id_str) // 2 + 1):
                # if len(id_str) % i != 0:
                #     continue

                # if len(''.join(id_str.split(id_str[0:i]))) == 0:
                if len((id_str.replace(id_str[0:i], ''))) == 0:
                    invalid_id_sum += id
                    break

    print(f'Sum of invalid IDs is {invalid_id_sum}')


if __name__ == "__main__":
    main()
