COUNT = 12


def main():
    with open('day03-input.txt') as file:
        lines = file.readlines()

    banks = []
    for line in lines:
        bank = [int(battery) for battery in line.strip()]
        banks.append(bank)

    output_joltage = 0
    for bank in banks:
        done = False
        start_index = 0
        digits = []
        while not done:
            batteries_needed = COUNT - len(digits)
            end_index = len(bank) - batteries_needed + 1
            digit = max(bank[start_index:end_index])
            index = bank[start_index:end_index].index(digit) + start_index
            digits.append(digit)
            start_index = index + 1
            if len(digits) == COUNT:
                done = True
            if start_index == end_index:
                digits.extend(bank[start_index:])
                done = True

        joltage = int(''.join(f"{i}" for i in digits))
        output_joltage += joltage

    print(f'Output joltage is {output_joltage}')


if __name__ == "__main__":
    main()
