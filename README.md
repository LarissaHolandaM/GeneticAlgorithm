# Genetic Algorithm in Python

A simple implementation of a Genetic Algorithm in Python, created
for learning and understanding the main concepts behind evolutionary
optimization.

## About

This project implements a Genetic Algorithm capable of evolving a
population of genomes toward a predefined fitness objective.

Each genome contains 5 integer genes, with values ranging from 1 to 10.

The fitness function is based on the sum of the genes.

The maximum possible fitness is therefore:

5 × 10 = 50

## How It Works

The algorithm follows the main steps of a Genetic Algorithm:

1. Generate the initial population
2. Evaluate the fitness of each genome
3. Select parents based on fitness
4. Perform crossover
5. Apply mutation
6. Create the next generation
7. Repeat until the fitness limit or generation limit is reached

## Genetic Representation

Each individual is represented by a list of integers.

Example:

[7, 10, 4, 8, 6]