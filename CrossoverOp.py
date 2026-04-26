import random
from binascii import crc32


def to_binary(num):
    return format(num, f'08b')

def crossover():
    print("Enter 6 Chromosomes: ")
    pop = []
    for i in range(6):
        val = int(input(f"Chromosome {i+1} : "))
        pop.append(val)

    bin_pop = [to_binary(x) for x in pop]

    crossover_rate = 0.25
    new_pop = []

    print(f"Performing Crossover: ")

    #Pairing 2 adjacent chromosomes
    for i in range(0,6,2):
        p1, p2 = bin_pop[i], bin_pop[i+1]

        if random.random() < crossover_rate:
            split = random.randint(1, len(p1) - 1) #compute split pt
            c1 = p1[:split] + p2[split:] #child 1
            c2 = p2[:split] + p1[split:] #child 2

            print(f"Pair {p1} & {p2} CROSSED at bit {split} -> {c1} | {c2}")
            new_pop.extend([c1,c2])

        else:
            print(f"No crossover!")
            new_pop.extend([p1,p2])

    print(f"Final Population after Crossover: ")
    print([int(x,2) for x in new_pop])

crossover()

