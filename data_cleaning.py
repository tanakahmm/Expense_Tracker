import pandas as pd
file="Income_and_expenditures.csv"
df=pd.read_csv(file)

def handle_missing_auto(df):
    for col in df.columns:
        if df[col].isnull().sum() > 0:
            if df[col].dtype == 'O':  # 'O' stands for object/string
                df[col].fillna('Unknown', inplace=True)
            else:
                df[col].fillna(0, inplace=True)
    print("Missing values handled automatically.")

# See missing count before handling
def report_missing(df):
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    print(missing)

print("Before handling:")
report_missing(df)

handle_missing_auto(df)

print("After handling:")
report_missing(df)
