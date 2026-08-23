# import data Manipulation libraries

import pandas as pd

filepath = (r"https://raw.githubusercontent.com/vaibhav8831/cementmodel_ML/refs/heads/main/data/Concrete_Data.csv")
def data_loader():
    """
    Function to load the data from the CSV file.
    Returns:
        df (DataFrame): Loaded data as a pandas DataFrame.
    """
    df = pd.read_csv(filepath)
    return df