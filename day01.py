def main():
    with open('day01-input.txt') as file:
        lines = file.readlines()

    rotations = []
    for line in lines:
        line = line.replace('L', '-')
        line = line.replace('R', '')
        rotations.append(int(line))

    position = 50
    zero_count = 0
    for rotation in rotations:
        position = (position + rotation) % 100
        if position == 0:
            zero_count += 1

    print(f'Password is {zero_count}')

if __name__ == "__main__":
    main()
