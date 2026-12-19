def main():
    with open('day03-input.txt') as file:
        lines = file.readlines()

    banks = []
    for line in lines:
        bank = [int(battery) for battery in line.strip()]
        banks.append(bank)

    output_joltage = 0
    for bank in banks:
        first_digit = max(bank[:-1])
        first_index = bank.index(first_digit)
        second_digit = max(bank[(first_index + 1):])
        joltage = 10 * first_digit + second_digit
        output_joltage += joltage

    print(f'Output joltage is {output_joltage}')


if __name__ == "__main__":
    main()
