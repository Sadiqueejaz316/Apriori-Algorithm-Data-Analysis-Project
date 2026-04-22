import pandas as pd

def load_data(filepath):
    """Loads the adult census dataset and sets proper column names."""
    columns_name = ["age", "workclass", "fnlwgt", "education", "education-num", 
                    "marital-status", "occupation", "relationship", "race", "sex",  
                    "capital-gain", "capital-loss", "hours-per-week", "country", "income"]
    adult_data = pd.read_csv(filepath, header=None)
    adult_data.columns = columns_name
    return adult_data
