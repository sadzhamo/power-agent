import os
import pandas as pd
from prophet import Prophet
from langchain.tools import tool


@tool(name_or_callable="list_eia_categories",
      description=(
              "List all available EIA (Energy Information Administration) data categories "
              "found in the './eia_seds/sorted_series/' directory. "
              "Each category corresponds to a major energy sector, such as electricity, coal, or renewables."
      )
      )
def list_available_categories() -> str:
    categories = os.listdir('./eia_seds/sorted_series/')

    categories.sort()

    return '\n'.join(categories)


@tool(
    name_or_callable="list_category_files",
    description=(
            "Given a category name (e.g., 'electricity'), list all CSV files available "
            "within './eia_seds/sorted_series/{category_name}/'. "
            "Each file represents a specific EIA time series for that sector."
    )
)
def list_category_files(category_name: str) -> str:
    base_dir = "./eia_seds/sorted_series"
    category_path = os.path.join(base_dir, category_name)

    if not os.path.exists(category_path):
        return f"ERROR: category '{category_name}' not found."

    if not os.path.isdir(category_path):
        return f"ERROR: '{category_name}' is not a directory."

    files = [
        f for f in os.listdir(category_path)
        if os.path.isfile(os.path.join(category_path, f))
    ]
    files.sort()

    if not files:
        return f"No files found in category '{category_name}'."

    return "\n".join(files)


@tool(
    name_or_callable="forecast_from_category_file",
    description=(
            "Loads a historical EIA CSV dataset for a specified category and file name, "
            "trains a Prophet model using the 'period' (year) and 'value' columns, "
            "and returns forecasted values with units for a specified range of years "
            "(from 'from_year' to 'to_year')."
    )
)
def forecast_from_category_file(
        category_name: str,
        file_name: str,
        from_year: int,
        to_year: int
) -> str:
    base_dir = "./eia_seds/sorted_series"
    file_path = os.path.join(base_dir, category_name, file_name)

    if not os.path.exists(file_path):
        return f"ERROR: File not found: {file_path}"

        # Load CSV
    df = pd.read_csv(file_path)

    # Validate required columns
    if 'period' not in df.columns or 'value' not in df.columns:
        return "ERROR: CSV must contain 'period' and 'value' columns."

    unit = df.iloc[-1]['unit']
    min_year = df['period'].min()
    max_year = df['period'].max()

    if from_year < min_year:
        return f"ERROR: The data doesn't go back to {from_year}."

    if to_year < min_year:
        return f"ERROR: The data doesn't go back to {to_year}."

    # Prepare dataframe for Prophet
    df = df[['period', 'value']].copy()
    df = df.dropna(subset=['period', 'value'])

    # Convert period (year) into datetime — assume Dec 31 of that year
    df['period'] = pd.to_datetime(df['period'].astype(str) + '-12-31', errors='coerce')
    df = df.dropna(subset=['period'])
    df = df.rename(columns={'period': 'ds', 'value': 'y'})
    df = df.sort_values('ds')

    if df.empty:
        return "ERROR: No valid rows after cleaning data."

    # Fit Prophet model
    model = Prophet(yearly_seasonality=False)  # yearly data -> no seasonality by default
    model.fit(df)

    if to_year > max_year:
        future = model.make_future_dataframe(periods=to_year - max_year, freq='YE', include_history=False)
        forecast = model.predict(future)
        forecast = forecast[['ds', 'yhat']]
        forecast = forecast.rename(columns={'yhat': 'y'})

        result_df = pd.concat([df, forecast], axis=0, ignore_index=True)
        result_df['ds'] = result_df['ds'].dt.year
        result_df = result_df[result_df['ds'] >= from_year]

        result_str = ''

        for row_tuple in result_df.itertuples(index=False):  # index=False if you don't need the index
            result_str += f'{row_tuple.ds} - {round(row_tuple.y, 3)} {unit}\n'

        return result_str
    else:
        df['ds'] = df['ds'].dt.year
        df = df[df['ds'] >= from_year]
        df = df[df['ds'] <= to_year]
        result_str = ''

        for row_tuple in df.itertuples(index=False):  # index=False if you don't need the index
            result_str += f'{row_tuple.ds} - {row_tuple.y} {unit}\n'

        return result_str
