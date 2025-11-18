import pandas as pd
import os

seriesIdToDesc = {}

df = pd.read_csv("./data.csv")

for row in df.iterrows():
    seriesIdToDesc[row[1]['seriesId']] = row[1]['seriesDescription']

seriesIds = df['seriesId'].unique()

for seriesId in seriesIds:
    temp_df = df[(df['seriesId'] == seriesId)].copy(deep=True)
    temp_df.sort_values(by=['period'], inplace=True)
    temp_df.to_csv(f"./series/{seriesIdToDesc.get(seriesId)}_{seriesId}.csv", index=False)

os.remove("./data.csv")