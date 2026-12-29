# Organises attribute names and possible values.


class Holder:

    def __init__(self, attr):
        """
        Initialise an attribute holder.

        Args:
            attr: Name of the attribute.
        """

        self.attr = attr
        self.values = []

    def add_values(self, factor, values):
        """
        Add possible values belonging to an attribute.
        Duplicate values are avoided.
        """

        if factor != self.attr:
            return

        for value in values:

            if value not in self.values:
                self.values.append(value)

    def get_values(self):
        """Return the possible values of the attribute."""

        return self.values