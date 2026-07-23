import pandas as pd

df = pd.read_csv("./Dataset/athlete_events.csv")
regions_df = pd.read_csv("./Dataset/noc_regions.csv")


def preprocess():
    global df, regions_df
    # filtering for summer olympics
    df = df[df["Season"] == "Summer"]
    df = df.merge(regions_df, on="NOC", how="left")
    # merge with regions_df
    df = df.drop_duplicates(inplace=True)
    # one hot encoding medals
    df = pd.concat([df, pd.get_dummies(df["Medal"])], axis=1)
    return df
