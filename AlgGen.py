from random import choices, randint, random
from typing import List, Callable, Tuple
from functools import partial


Genome = List[int]
Population = List[Genome]

FitnessFunc = Callable[[Genome], int]
PopulateFunc = Callable[[], Population]
SelectionFunc = Callable[[Population, FitnessFunc], Tuple[Genome, Genome]]
CrossoverFunc = Callable[[Genome, Genome], Tuple[Genome, Genome]]
MutationFunc = Callable[[Genome], Genome]


def generate_genome(length: int) -> Genome:
    return choices(range(1, 11), k=length)


def generate_population(size: int, genome_length: int) -> Population:
    return [
        generate_genome(genome_length)
        for _ in range(size)
    ]


def fitness(genome: Genome) -> int:
    return sum(genome)


def selection_pair(
    population: Population,
    fitness_func: FitnessFunc
) -> Tuple[Genome, Genome]:

    return choices(
        population=population,
        weights=[fitness_func(genome) for genome in population],
        k=2
    )


def single_point_crossover(
    parent1: Genome,
    parent2: Genome
) -> Tuple[Genome, Genome]:

    if len(parent1) != len(parent2):
        raise ValueError(
            "Parent genomes must have the same length."
        )

    length = len(parent1)

    if length < 2:
        return parent1[:], parent2[:]

    point = randint(1, length - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2


def mutation(
    genome: Genome,
    mutation_probability: float = 0.1,
    gene_probability: float = 0.1
) -> Genome:

    mutated_genome = genome[:]

    if random() >= mutation_probability:
        return mutated_genome

    mutated_genes = []

    for index in range(len(mutated_genome)):

        if random() < gene_probability:

            old_value = mutated_genome[index]

            new_value = randint(1, 10)

            while new_value == old_value:
                new_value = randint(1, 10)

            mutated_genome[index] = new_value

            mutated_genes.append(
                (index, old_value, new_value)
            )

    # Guarantees that an individual that was selected
    # for mutation changes at least one gene.
    if not mutated_genes:

        index = randint(0, len(mutated_genome) - 1)

        old_value = mutated_genome[index]

        new_value = randint(1, 10)

        while new_value == old_value:
            new_value = randint(1, 10)

        mutated_genome[index] = new_value

        mutated_genes.append(
            (index, old_value, new_value)
        )

    print("\n  Mutation:")
    print(f"  Before: {genome}")

    for index, old_value, new_value in mutated_genes:
        print(
            f"  Gene {index}: "
            f"{old_value} -> {new_value}"
        )

    print(f"  After:  {mutated_genome}")

    return mutated_genome


def run_evolution(
    populate_func: PopulateFunc,
    fitness_func: FitnessFunc,
    fitness_limit: int,
    selection_func: SelectionFunc = selection_pair,
    crossover_func: CrossoverFunc = single_point_crossover,
    mutation_func: MutationFunc = mutation,
    generation_limit: int = 20
) -> Tuple[Population, int]:

    population = populate_func()

    for generation in range(generation_limit):

        population = sorted(
            population,
            key=lambda genome: fitness_func(genome),
            reverse=True
        )

        best_genome = population[0]
        best_fitness = fitness_func(best_genome)

        print(
            f"\nGeneration {generation + 1:02d} | "
            f"Best: {best_genome} | "
            f"Fitness: {best_fitness}"
        )

        if best_fitness >= fitness_limit:
            print("\nFitness limit reached!")
            break

        next_generation = population[:2]

        for _ in range(len(population) // 2 - 1):

            parents = selection_func(
                population,
                fitness_func
            )

            offspring1, offspring2 = crossover_func(
                parents[0],
                parents[1]
            )

            offspring1 = mutation_func(offspring1)
            offspring2 = mutation_func(offspring2)

            next_generation += [
                offspring1,
                offspring2
            ]

        population = next_generation

    population = sorted(
        population,
        key=lambda genome: fitness_func(genome),
        reverse=True
    )

    return population, generation + 1


def main() -> None:

    print("=" * 60)
    print("GENETIC ALGORITHM")
    print("=" * 60)

    population_size = 10
    genome_length = 5
    fitness_limit = 50
    generation_limit = 20

    print("\nInitial Population:")
    print("-" * 60)

    initial_population = generate_population(
        population_size,
        genome_length
    )

    for genome in initial_population:
        print(
            f"Genome: {genome} | "
            f"Fitness: {fitness(genome)}"
        )

    population, generations = run_evolution(
        populate_func=partial(
            generate_population,
            size=population_size,
            genome_length=genome_length
        ),
        fitness_func=fitness,
        fitness_limit=fitness_limit,
        generation_limit=generation_limit
    )

    print("\n" + "=" * 60)
    print("FINAL POPULATION")
    print("=" * 60)

    for genome in population:
        print(
            f"Genome: {genome} | "
            f"Fitness: {fitness(genome)}"
        )

    print("\n" + "=" * 60)
    print(f"Generations: {generations}")
    print(f"Best Genome: {population[0]}")
    print(f"Best Fitness: {fitness(population[0])}")
    print("=" * 60)


if __name__ == "__main__":
    main()