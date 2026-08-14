import os


def save_cleaned_data(datasets, output_folder="data/cleaned"):
    """
    Save all cleaned datasets as CSV files.
    """

    # Create the folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    for name, df in datasets.items():

        file_path = os.path.join(output_folder, f"{name}.csv")

        df.to_csv(file_path, index=False)
        
        
        
        
def export_to_csv(df, filename):
    """
    Export DataFrame to CSV.
    """

    os.makedirs("reports/tables", exist_ok=True)

    filepath = f"reports/tables/{filename}.csv"

    df.to_csv(filepath, index=False)

    print(f"{filename}.csv exported successfully.")