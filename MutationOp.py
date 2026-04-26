import random

def mutation():
    print("--- Input Initial Population ---")

    pop = [format(int(input(f"Enter Chromosome {i+1} : ")),'08b') for i in range(6)]

    print("Mutation Results: ")

    newpop = []

    for i,p in enumerate(pop):
        mutated_p = ""

        for bit in p:
            if random.random() < 0.10:
                mutated_p += '0' if bit == '1' else '1'
            else:
                mutated_p += bit

        newpop.append(mutated_p)

        if p == mutated_p:
            print(f"C{i+1}: {p} -> Unchanged")
        else:
            print(f"C{i+1}: {p} -> Mutated -> {mutated_p}")

    print("\n--- Final Population ---")
    for i,val in enumerate(newpop):
        print(f"C{i+1} : {val} (Value: {int(val, 2)}")

mutation()