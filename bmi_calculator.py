"""
BMI Calculator — Beginner Tier
OIB-SIP Task 2

Features:
- Takes weight (kg) and height (m) from the command line
- Calculates BMI = weight / (height^2)
- Classifies into standard categories
- Displays result rounded to 2 decimal places
- Validates input: rejects non-numeric and negative values
"""


def get_positive_float(prompt: str) -> float:
    """Keep asking until the user enters a valid positive number."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
        except ValueError:
            print("Please enter a valid number (e.g. 65 or 65.5).")
            continue

        if value <= 0:
            print("Value must be greater than zero. Please try again.")
            continue

        return value


def classify_bmi(bmi: float) -> str:
    """Return the standard BMI category for a given BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def main() -> None:
    print("=== BMI Calculator ===\n")

    weight_kg = get_positive_float("Enter your weight in kg: ")
    height_m = get_positive_float("Enter your height in m (e.g. 1.65): ")

    bmi = weight_kg / (height_m ** 2)
    category = classify_bmi(bmi)

    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Category: {category}")


if __name__ == "__main__":
    main()