import random

def objective(chromo):
    a,b,c,d = chromo

    return abs((a + 2*b + 3*c + 4*d) - 30)

def fitness(chromo):
    return 1/(1 + objective(chromo)) #Closer to 0 difference = higher fitness score.

def geneticalgo(generations = 50):

    #Generating 6 Random Chromosomes containing values between 1 to 10.
    population = [[random.randint(1,10) for _ in range(4)] for _ in range(6)]

    print(f"Initial 6 Chromosomes: ")
    for p in population:
        print(f"Chromo {p} | Difference from 30 : {objective(p)}")

    for gen in range(generations):
        population.sort(key=fitness, reverse=True) #Sort as per fitness value, best at top(lowest difference)

        next_gen = population[:2] #Keeping two best chromosomes as it is - SELECTION

        while len(next_gen) < 6: # CROSSOVER & MUTATION
            p1,p2 = random.sample(population[:3],2) # Two random parents from top 3 best chromosomes

            #Crossover - first half of p1, second half of p2
            split = random.randint(1,2)
            child = p1[:split] + p2[split: ]

            #Mutation - 10% chance to +- 1 in value of a variable in chromosome
            for i in range(4):
                if random.random() < 0.10:
                    child[i] += random.choice([-1,1])

            next_gen.append(child)

        population = next_gen

    #Final Evaluation
    population.sort(key=fitness, reverse=True)

    print("\n--- Final 6 Chromosomes")
    for p in population: #
        print(f"Chromo {p} | Difference from 30: {objective(p)}")

    best = population[0]
    final_output = (best[0] + 2*best[1] + 3*best[2] + 4*best[3])

    print(f"\nBest Solution")
    print(f"Values (a, b, c, d): {best}")
    print(f"Equation Output: {final_output} (Target was 30)")

#INPUT
gen = int(input("Enter no of generations: "))
geneticalgo(gen)