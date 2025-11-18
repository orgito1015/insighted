import pandas as pd

def clean_frame(rows):
    df = pd.DataFrame(rows, columns=['school_id','avg_survey','n_obs'])
    df['avg_survey'] = pd.to_numeric(df['avg_survey']).fillna(0.0)
    df['n_obs'] = pd.to_numeric(df['n_obs']).fillna(0).astype(int)
    return df
