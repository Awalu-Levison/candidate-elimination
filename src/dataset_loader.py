# Reads CSV data into Python.
import csv

def load_dataset(file_path, target_attribute):
    """
    Read training examples from a csv file 

    Args:
        file_path: location of csv _description_
        target_attribute: List of input attribute names
    """

    # oPENING FILE IN READING MODE
    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("The CSV file is empty or has no headers.")

        if target_attribute not in reader.fieldnames:
            raise ValueError(
                f"Target attribute '{target_attribute}' was not found."
            )

        dataset = list(reader)

    if not dataset:
        raise ValueError("The CSV file contains no training examples.")

    attributes = [
        column for column in reader.fieldnames
        if column != target_attribute
    ]

    for index, row in enumerate(dataset, start=1):

        for attribute in reader.fieldnames:
            if row[attribute] is None or not row[attribute].strip():
                raise ValueError(
                    f"Missing value in row {index}, column '{attribute}'."
                )

    return dataset, attributes