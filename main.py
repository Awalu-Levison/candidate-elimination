# 	ENTRY POINT OF PROGRAM EXECUTION 


from pathlib import Path
from src.dataset_loader import load_dataset
from src.holder import Holder
from src.candidate_elimination import CandidateElimination


# CONFIGURATION

PROJECT_DIRECTORY = Path(__file__).resolve().parent

DATASET_FILE = PROJECT_DIRECTORY / "data" / "EnjoySport.csv"

TARGET_ATTRIBUTE = "EnjoySport"


# INITIALISE TRAINING DATA
print("=" * 55)
print("CANDIDATE-ELIMINATION LEARNING SYSTEM")
print("=" * 55)

dataset, attributes = load_dataset(
    DATASET_FILE,
    TARGET_ATTRIBUTE
)

print("\nDataset successfully loaded.")

print("Number of training examples:", len(dataset))

print("Input attributes:", attributes)


# 3. CREATE ATTRIBUTE HOLDERS
holders = {}

for attribute in attributes:

    holder = Holder(attribute)

    values = [
        row[attribute]
        for row in dataset
    ]

    holder.add_values(attribute, values)

    holders[attribute] = holder


# 4. CREATE ATTRIBUTE DOMAINS
domains = {
    attribute: holders[attribute].get_values()
    for attribute in attributes
}

print("\nATTRIBUTE DOMAINS")

for attribute, values in domains.items():

    print(f"{attribute}: {values}")


# 5. INITIALISE CANDIDATE-ELIMINATION
algorithm = CandidateElimination(
    data=dataset,
    attributes=attributes,
    target=TARGET_ATTRIBUTE,
    domains=domains
)


# 6. RUN THE ALGORITHM
specific, general, version_space = (
    algorithm.run_algorithm()
)


# 7. DISPLAY FINAL SUMMARY

print("\n" + "=" * 55)

print("APPLICATION EXECUTION COMPLETED")

print("=" * 55)

print("Specific hypotheses:", len(specific))

print("General hypotheses:", len(general))

print("Version space size:", len(version_space))
