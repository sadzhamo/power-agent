import httpx
import csv
from class_types import SedsDataFormat
from typing import cast

with open('./data.csv', 'w') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(
        ['period', 'seriesId', 'seriesDescription', 'stateId', 'stateDescription', 'value', 'unit'])

    for offset in range(0, 45001, 5000):
        resp = httpx.get(
            f"https://api.eia.gov/v2/seds/data/?frequency=annual&data[0]=value&facets[stateId][]=AZ&start=1960&end=2023&sort[0][column]=period&sort[0][direction]=desc&offset={offset}&length=5000&api_key=QBFc4nHb967Gtw4cJfamZTpTQDZR35DswxAEu3zy")

        seds_data_format = cast(SedsDataFormat, resp.json())

        for row in seds_data_format['response']['data']:
            writer.writerow(
                [int(row['period']), row['seriesId'], row['seriesDescription'], row['stateId'], row['stateDescription'],
                 float(row['value']), row['unit']])
