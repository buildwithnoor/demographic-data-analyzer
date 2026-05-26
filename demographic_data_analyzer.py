import pandas as pd


def calculate_demographic_data(print_data=True):

    # Column names (IMPORTANT FIX)
    columns = [
        "age", "workclass", "fnlwgt", "education", "education-num",
        "marital-status", "occupation", "relationship", "race", "sex",
        "capital-gain", "capital-loss", "hours-per-week",
        "native-country", "salary"
    ]

    # Load dataset
    df = pd.read_csv("adult.data.csv", names=columns, skipinitialspace=True)

    # 1. Race count
    race_count = df["race"].value_counts()

    # 2. Average age of men
    average_age_men = round(df[df["sex"] == "Male"]["age"].mean(), 1)

    # 3. Percentage with Bachelors
    percentage_bachelors = round(
        (df["education"] == "Bachelors").mean() * 100, 1
    )

    # 4. Higher education filter
    higher_education = df["education"].isin(
        ["Bachelors", "Masters", "Doctorate"]
    )

    # 4a. % rich with higher education
    higher_education_rich = round(
        (df[higher_education]["salary"] == ">50K").mean() * 100, 1
    )

    # 5. Lower education filter
    lower_education = ~higher_education

    # 5a. % rich without higher education
    lower_education_rich = round(
        (df[lower_education]["salary"] == ">50K").mean() * 100, 1
    )

    # 6. Minimum hours per week
    min_work_hours = df["hours-per-week"].min()

    # 7. Rich among minimum workers
    min_workers = df[df["hours-per-week"] == min_work_hours]

    rich_percentage = round(
        (min_workers["salary"] == ">50K").mean() * 100, 1
    )

    # 8. Country with highest % rich
    country_counts = df["native-country"].value_counts()
    country_rich = df[df["salary"] == ">50K"]["native-country"].value_counts()

    country_rich_percentage = (country_rich / country_counts) * 100

    highest_earning_country = country_rich_percentage.idxmax()
    highest_earning_country_percentage = round(
        country_rich_percentage.max(), 1
    )

    # 9. Top occupation in India (>50K)
    top_IN_occupation = df[
        (df["native-country"] == "India") & (df["salary"] == ">50K")
    ]["occupation"].value_counts().idxmax()

    # Print results (for testing)
    if print_data:
        print("Race count:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage bachelors:", percentage_bachelors)
        print("Higher education rich:", higher_education_rich)
        print("Lower education rich:", lower_education_rich)
        print("Min work hours:", min_work_hours)
        print("Rich % min workers:", rich_percentage)
        print("Highest earning country:", highest_earning_country)
        print("Highest %:", highest_earning_country_percentage)
        print("Top occupation in India:", top_IN_occupation)

    # Return dictionary (IMPORTANT for tests)
    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }