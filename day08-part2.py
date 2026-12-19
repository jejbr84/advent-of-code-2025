import numpy
import math
from collections import Counter


def distance(box1, box2):
    dist = numpy.linalg.norm(
        numpy.array(box1) - numpy.array(box2)
    )

    return dist if dist > 0 else math.inf


def main():
    with open('day08-input.txt') as file:
        lines = file.readlines()

    junction_boxes = [tuple([int(num) for num in line.strip().split(',')]) for line in lines]
    box_count = len(junction_boxes)
    distances = numpy.zeros((box_count, box_count))
    distances.fill(math.inf)

    for i in range(box_count):
        for j in range(box_count):
            distances[i][j] = distance(junction_boxes[i], junction_boxes[j])

    box_to_circuit = {}
    circuit_to_box = {1: []}
    circuit_id = 1
    while True:
        closest_boxes = numpy.unravel_index(numpy.argmin(distances), distances.shape)
        if (box_to_circuit.get(closest_boxes[0]) is not None and
                box_to_circuit.get(closest_boxes[0]) == box_to_circuit.get(closest_boxes[1])):
            # Already connected.
            pass
        else:
            if box_to_circuit.get(closest_boxes[0]) and box_to_circuit.get(closest_boxes[1]):
                merge_circuit = box_to_circuit[closest_boxes[1]]
                for box in circuit_to_box[merge_circuit]:
                    box_to_circuit[box] = box_to_circuit[closest_boxes[0]]
                circuit_to_box[box_to_circuit[closest_boxes[0]]].extend(circuit_to_box[merge_circuit])
                circuit_to_box[merge_circuit] = []
            elif box_to_circuit.get(closest_boxes[0]):
                box_to_circuit[closest_boxes[1]] = box_to_circuit[closest_boxes[0]]
                circuit_to_box[box_to_circuit[closest_boxes[0]]].append(closest_boxes[1])
            elif box_to_circuit.get(closest_boxes[1]):
                box_to_circuit[closest_boxes[0]] = box_to_circuit[closest_boxes[1]]
                circuit_to_box[box_to_circuit[closest_boxes[1]]].append(closest_boxes[0])
            else:
                box_to_circuit[closest_boxes[0]] = circuit_id
                box_to_circuit[closest_boxes[1]] = circuit_id
                circuit_to_box[circuit_id].append(closest_boxes[0])
                circuit_to_box[circuit_id].append(closest_boxes[1])
                circuit_id += 1
                circuit_to_box[circuit_id] = []

        if len(circuit_to_box[box_to_circuit[closest_boxes[0]]]) == box_count:
            final_boxes = closest_boxes
            break

        distances[closest_boxes] = math.inf
        distances[closest_boxes[1]][closest_boxes[0]] = math.inf

    circuit_sizes = list(Counter(box_to_circuit.values()).values())
    circuit_sizes.sort(reverse=True)

    print(f'Final junction boxes X multiple is: '
          f'{junction_boxes[final_boxes[0]][0] * junction_boxes[final_boxes[1]][0]}')


if __name__ == "__main__":
    main()
