import pandas as pd
import numpy as np

def clean_and_bin_data(df):
    """Cleans data and groups continuous data into discrete bins."""
    # Data Cleaning
    df.drop(['fnlwgt', 'education-num'], axis=1, inplace=True)
    df = df.replace(' ?', np.NaN)
    df.dropna(axis=0, inplace=True)
    df.reset_index(drop=True, inplace=True)
    
    # Binning continuous data
    df['age'] = pd.cut(df['age'], bins=[0, 25, 50, 100],
                       labels=['Young', 'Middle_age', 'Old'],
                       right=True, include_lowest=True)

    df['hours-per-week'] = pd.cut(df['hours-per-week'], [0, 30, 50, 100],
                                  labels=['Part_time', 'Full_time', 'Extra_time'],
                                  right=True, include_lowest=True)

    df['capital-gain'] = pd.cut(df['capital-gain'], [0, 1, 50000, 100000],
                                labels=['No_Gain', 'Medium_Gain', 'High_Gain'],
                                right=True, include_lowest=True)

    df['capital-loss'] = pd.cut(df['capital-loss'], [0, 1, 50000, 100000],
                                labels=['No_Loss', 'Medium_loss', 'High_Loss'],
                                right=True, include_lowest=True)
    return df
