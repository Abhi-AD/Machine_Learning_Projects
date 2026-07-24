import pandas as pd


def preprocess(df, regions_df):
    # filtering for summer olympics
    df = df[df["Season"] == "Summer"]
    df = df.merge(regions_df, on="NOC", how="left")
    # merge with regions_df
    df = df.drop_duplicates()
    # one hot encoding medals
    df = pd.concat([df, pd.get_dummies(df["Medal"])], axis=1)
    return df
