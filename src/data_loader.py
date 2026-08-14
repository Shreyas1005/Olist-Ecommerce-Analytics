import pandas as pd
from pathlib import Path


def load_data():
     """
    Load all CSV files from the data/raw folder.

    Returns:
        dict: Dictionary containing DataFrames.
    """
     
     data_path = Path("data/raw")

     datasets = {}
     
     for file in data_path.glob("*.csv"):
         dataframe_name = file.stem
         datasets[dataframe_name] = pd.read_csv(file)

     return datasets