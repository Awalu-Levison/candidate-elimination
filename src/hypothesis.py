# 	Provides reusable hypothesis operations.


class HypothesisOperations:
    """
    Provides operations for comparing and modifying
    hypotheses in the Candidate-Elimination algorithm.
    """

    def __init__(self, attributes, domains):

        self.attributes = attributes
        self.domains = domains

        self.BOTTOM = "Ø"
        self.ANY = "?"


    # MATCH AN ATTRIBUTE VALUE
    def match_factor(self, hypothesis_value, instance_value):

        return (
            hypothesis_value == self.ANY
            or hypothesis_value == instance_value
        )

    # CHECK HYPOTHESIS CONSISTENCY

    def consistent(self, hypothesis, instance):

        return all(
            self.match_factor(h, value)
            for h, value in zip(hypothesis, instance)
        )

    # COMPARE HYPOTHESIS GENERALITY
    def more_specific(self, hyp1, hyp2):
        """
        Returns True if hyp1 is more specific than
        or equal to hyp2.
        """

        for value1, value2 in zip(hyp1, hyp2):

            if value1 == value2:
                continue

            if value1 == self.BOTTOM:
                continue

            if value2 == self.ANY:
                continue

            return False

        return True


    # GENERALISE AN INCONSISTENT S HYPOTHESIS
    def generalize_inconsistent_S(self, hypothesis, instance):

        generalizations = []

        # If S is the bottom hypothesis, the first
        # positive example becomes the initial S.
        if all(value == self.BOTTOM for value in hypothesis):

            return [tuple(instance)]

        for index, value in enumerate(hypothesis):

            if value != instance[index]:

                new_hypothesis = list(hypothesis)

                new_hypothesis[index] = self.ANY

                generalizations.append(
                    tuple(new_hypothesis)
                )

        return generalizations


    # SPECIALISE AN INCONSISTENT G HYPOTHESIS
    def specialize_inconsistent_G(self, hypothesis, instance):

        specializations = []

        for index, attribute in enumerate(self.attributes):

            if hypothesis[index] == self.ANY:

                for value in self.domains[attribute]:

                    if value != instance[index]:

                        new_hypothesis = list(hypothesis)

                        new_hypothesis[index] = value

                        specializations.append(
                            tuple(new_hypothesis)
                        )

        return specializations


    # REMOVE MORE GENERAL HYPOTHESES FROM S
    def remove_more_general(self, hypotheses):
        """
        S must contain maximally specific hypotheses.

        Remove a hypothesis if another hypothesis
        is more specific than it.
        """

        return [
            hypothesis
            for hypothesis in hypotheses
            if not any(
                hypothesis != other
                and self.more_specific(other, hypothesis)
                for other in hypotheses
            )
        ]


    # REMOVE MORE SPECIFIC HYPOTHESES FROM G
    def remove_more_specific(self, hypotheses):
        """
        G must contain maximally general hypotheses.

        Remove a hypothesis if another hypothesis
        is more general than it.
        """

        return [
            hypothesis
            for hypothesis in hypotheses
            if not any(
                hypothesis != other
                and self.more_specific(hypothesis, other)
                for other in hypotheses
            )
        ]


    # CHECK WHETHER A GENERALISATION IS VALID
    def get_general(self, generalizations, G):

        return [
            hypothesis
            for hypothesis in generalizations
            if any(
                self.more_specific(hypothesis, general)
                for general in G
            )
        ]


    # CHECK WHETHER A SPECIALISATION IS VALID
    def get_specific(self, specializations, S):

        return [
            hypothesis
            for hypothesis in specializations
            if any(
                self.more_specific(specific, hypothesis)
                for specific in S
            )
        ]


    # CHECK FOR A MORE SPECIFIC HYPOTHESIS
    def exists_specific(self, hypothesis, S):

        return any(
            self.more_specific(specific, hypothesis)
            for specific in S
        )


    # CALCULATE HYPOTHESIS ORDER
    def get_order(self, hypothesis):

        return sum(
            value != self.ANY and value != self.BOTTOM
            for value in hypothesis
        )
