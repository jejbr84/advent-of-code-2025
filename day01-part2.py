import math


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
    clicks = 0
    for rotation in rotations:
        clicks += abs(rotation) // 100
        mod_rotation = math.fmod(rotation, 100)

        if (position != 0 and
                (((mod_rotation < 0) and (mod_rotation + position < 0)) or
                 (mod_rotation > 0) and (mod_rotation + position > 100))):
            clicks += 1

        position = (position + rotation) % 100
        if position == 0:
            zero_count += 1

    print(f'Password is {zero_count} + {clicks} = {zero_count + clicks}')


if __name__ == "__main__":
    main()

# 6620 too high
