# Implements the learning algorithm.


from itertools import product
from .hypothesis import HypothesisOperations


class CandidateElimination:
    """
    Implements the Candidate-Elimination algorithm.

    Maintains the Specific Boundary (S) and
    General Boundary (G) while processing examples.
    """

    def __init__(self, data, attributes, target, domains):

        self.data = data
        self.attributes = attributes
        self.fact = target
        self.domains = domains

        self.positive = {}
        self.negative = {}

        self.operations = HypothesisOperations(
            attributes, domains
        )

        self.S = []
        self.G = []


    # LOADING THE PARTICULAR BOUNDARY
    def initializeS(self):

        self.S = [
            tuple("Ø" for _ in self.attributes)
        ]

        return self.S

    # LOADING GENERAL BOUNDARY
    def initializeG(self):

        self.G = [
            tuple("?" for _ in self.attributes)
        ]

        return self.G

    # CHECK POSITIVE EXAMPLE
    def is_positive(self, trial_set):

        return trial_set[1].strip().lower() == "yes"


    # CHECK NEGATIVE EXAMPLE
    def is_negative(self, trial_set):

        return trial_set[1].strip().lower() == "no"

    # PROCESS POSITIVE EXAMPLE
    def process_positive(self, instance):

        # Remove G hypotheses that reject the positive training example.

        self.G = [
            g for g in self.G
            if self.operations.consistent(g, instance)
        ]

        new_S = []

        for s in self.S:

            if self.operations.consistent(s, instance):

                new_S.append(s)

            else:

                generalizations = (
                    self.operations.generalize_inconsistent_S(
                        s, instance
                    )
                )

                valid = self.operations.get_general(
                    generalizations, self.G
                )

                new_S.extend(valid)

        # Remove duplicates and redundant hypotheses.
        self.S = self.operations.remove_more_general(
            list(set(new_S))
        )

    # PROCESS NEGATIVE EXAMPLE
    def process_negative(self, instance):

        # Remove S hypotheses that incorrectly  accept the negative training example.

        self.S = [
            s for s in self.S
            if self.operations.consistent(s, instance)
        ]

        new_G = []

        for g in self.G:

            if self.operations.consistent(g, instance):

                new_G.append(g)

            else:

                specializations = (
                    self.operations.specialize_inconsistent_G(
                        g, instance
                    )
                )

                valid = self.operations.get_specific(
                    specializations, self.S
                )

                new_G.extend(valid)

        # Remove duplicates and redundant hypotheses.
        self.G = self.operations.remove_more_specific(
            list(set(new_G))
        )

    # GENERATE VERSION SPACE
    def get_version_space(self, specific, general):

        version_space = []

        # Generate possible values for each attribute.
        choices = [
            self.domains[attr] + ["?"]
            for attr in self.attributes
        ]

        for candidate in product(*choices):

            above_S = any(
                self.operations.more_specific(s, candidate)
                for s in specific
            )

            below_G = any(
                self.operations.more_specific(candidate, g)
                for g in general
            )

            if above_S and below_G:

                version_space.append(candidate)

        return version_space

    # DISPLAY BOUNDARIES
    def display_boundaries(self, iteration):

        print(f"\nIteration {iteration}")

        print("Specific Boundary (S):")

        for hypothesis in self.S:
            print(" ", hypothesis)

        print("General Boundary (G):")

        for hypothesis in self.G:
            print(" ", hypothesis)


    # RUN THE COMPLETE ALGORITHM
    def run_algorithm(self):

        self.initializeS()
        self.initializeG()

        print("\nINITIAL BOUNDARIES")

        self.display_boundaries(0)

        for iteration, row in enumerate(self.data, start=1):

            instance = tuple(
                row[attr] for attr in self.attributes
            )

            trial_set = (instance, row[self.fact])

            print("\n" + "-" * 55)

            print(f"TRAINING EXAMPLE {iteration}")

            print("Attributes:", instance)

            print("Classification:", row[self.fact])

            if self.is_positive(trial_set):

                self.positive[iteration] = trial_set

                print("Processing positive example...")

                self.process_positive(instance)

            elif self.is_negative(trial_set):

                self.negative[iteration] = trial_set

                print("Processing negative example...")

                self.process_negative(instance)

            else:

                raise ValueError(
                    f"Unknown target classification: {row[self.fact]}"
                )

            self.display_boundaries(iteration)

            if not self.S or not self.G:

                print("\nVersion space is empty.")

                break

        # Calculate the final version space.

        version_space = self.get_version_space(
            self.S, self.G
        )

        print("\n" + "=" * 55)

        print("FINAL CANDIDATE-ELIMINATION RESULTS")

        print("=" * 55)

        print("\nFinal Specific Boundary (S):")

        for hypothesis in self.S:
            print(hypothesis)

        print("\nFinal General Boundary (G):")

        for hypothesis in self.G:
            print(hypothesis)

        print("\nFinal Version Space:")

        for hypothesis in version_space:
            print(hypothesis)

        print(
            "\nTotal hypotheses:",
            len(version_space)
        )

        return self.S, self.G, version_space
