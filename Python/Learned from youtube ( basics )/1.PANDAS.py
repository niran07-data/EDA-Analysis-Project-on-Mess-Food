"""

PANDAS TUTORIAL

PANDAS= PANEL DATA

PANDAS= python version of excel

Mainly used for data cleaning, data analysis and machine learning.

series=like a column in excel
dataframe=like a table in excel

IN THIS TUTORIAL:
1. Series in pandas
2. Dataframes in pandas
3. Importing data
4. Selection
5. Filtering
6. Aggregation
7. Data cleaning

import pandas as pd

print(pd.__version__)


# SERIES IN PANDAS

# series with numbers
data = [100, 102, 104]
series = pd.Series(data)
print(series)

# series with anything , eg.strings
data = [100, 102, 104, 200, 202]
series = pd.Series(data, index=['a', 'b', 'c', 'd', 'e'])
print(series)

# loc
data = [100, 102, 104, 200, 202]
series = pd.Series(data, index=['a', 'b', 'c', 'd', 'e'])
print(series.loc['b'])  # 102

series.loc['b'] = 200
print(series)  # changing value at index 'b'

series.iloc[2] = 300
print(series)  # answer 300 at index 'c'

print(series[series >= 150])  # conditional filtering

# using dictionary
data = {'a': 100, 'b': 102, 'c': 104}
series = pd.Series(data)
print(series)
print(series.loc['b'])  # 102

series.loc['b'] += 200  # add 200 to value at index 'b'
print(series)  # changing value at index 'b'


# DATAFRAMES IN PANDAS

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [24, 27, 22, 32],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
}

df = pd.DataFrame(data, index=['a', 'b', 'c', 'd'])
print(df)  # print entire dataframe

print(df.loc['b'])  # print row at index 'b'

print(df.iloc[2])  # print row at position 2 (Charlie)

df["job"] = ['Engineer', 'Doctor', 'Artist', 'Lawyer']  # adding new column
print(df)

new_row = pd.DataFrame([{'Name': 'Eve', 'Age': 29, 'City': 'Miami',
                       'job': 'Scientist'}], index=['e'])  # adding new row
df = pd.concat([df, new_row])
print(df)


# Importing

# CSV =comma separated values
# JSON=JavaScript Object Notation

df = pd.read_csv('data.csv')  # reading csv file
print(df.to_string())  # print entire dataframe

df_json = pd.read_json('data.json')  # reading json file
print(df_json.to_string())  # print entire dataframe


# selection

# selection of columns
df = pd.read_csv('data.csv')
print(df["Name"])
print(df[["name", "Height", "Weight"]])

# selection of rows
df = pd.read_csv('data.csv', index_col='Name')
print(df.loc['Pikachu'])  # by index label
# by index label and specific columns
print(df.loc["Bulbasaur", [Height, Weight]])
# by index label range and specific columns
print(df.loc["Bulbasaur":"Charizard", [Height, Weight]])
print(df.iloc[0:11])  # by index position range
# by index position range with step and specific columns [start_row:end_row:step , start_col:end_col]
print(df.iloc[0:11:2, 0:3])


# to check pokemon details
df = pd.read_csv('data.csv', index_col='Name')
poke = input("Enter pokemon name: ")
poke = poke.capitalize()
try:
    print(df.loc[poke])
except KeyError:
    print(f"{poke} not found!")


# Filtering (keeping the rows that match the condition)

df = pd.read_csv('data.csv')

tall = df[df['Height'] >= 3]  # filter rows where Height >= 3
print(tall)

heavy = df[df['Weight'] >= 100]  # filter rows where Weight >= 100
print(heavy)

legendary = df[df['Legendary'] == 1]  # filter rows where Legendary is True
print(legendary)


water = df[df['Type 1'] == 'Water']  # filter rows where Type 1 is Water
print(water)

# filter rows where Type 1 is Water and Type 2 is Water
ww = df[(df['Type 1'] == 'Water') | (df['Type 2'] == 'Water')]
print(ww)


# Aggregation (reduce a set of values intp single summary value )(often used with groupby())


df = pd.read_csv('data.csv')

# For Whole DataFrame

print(df.mean(numeric_only=True))  # mean of numeric columns

print(df.sum(numeric_only=True))  # sum of numeric columns

print(df.min(numeric_only=True))  # min of numeric columns

print(df.max(numeric_only=True))  # max of numeric columns

print(df.count())  # count of non-null values in each column

# For Specific Column

df = pd.read_csv('data.csv')
print(df['Height'].mean())  # mean of Height column
print(df['Weight'].sum())  # sum of Weight column
print(df['Height'].min())  # min of Height column
print(df['Weight'].max())  # max of Weight column
print(df['Type 1'].count())  # count of non-null values in Type 1 column

# GroupBy Aggregation

df = pd.read_csv('data.csv')
grouped = df.groupby('Type1')  # group by Type 1
print(grouped['Height'].mean())  # mean Height per Type 1
print(grouped['Weight'].sum())  # sum Weight per Type 1
print(grouped['Height'].max())  # max Speed per Type 1
print(grouped['Weight'].min())  # min Attack per Type 1
print(grouped['Name'].count())  # count of Pokemon per Type 1


# Data cleaning (process of fixing/removing incorrect, incomplete or irrelevant data)
# ((((    75% of data analysis time is spent on cleaning data    ))))

df = pd.read_csv('data.csv')

# drop irrelevant columns
df = df.drop(columns=['Legendary'])
print(df)

# handle missing values
df = df.dropna(subset=["Type2"])  # drop rows with any missing values
df = df.fillna({'Type2': 'Unknown'})  # fill missing Type2 with 'Unknown'
print(df.to_string())

# fix inconsistent values
df['Type1'] = df['Type1'].replace(
    {"Grass": "GRASS"})  # standardize Type1 values

# standardize text case
df['Type2'] = df['Type2'].str.capitalize()  # capitalize Type2 values
df['Name'] = df['Name'].str.title()  # title case for Name values
df['Type1'] = df['Type1'].str.lower()  # lower case for Type1 values
df['Type1'] = df['Type1'].str.upper()  # upper case for Type1 values

# fix data types
df['Height'] = df['Height'].astype(float)  # convert Height to float
df['Weight'] = df['Weight'].astype(int)  # convert Weight to int

# remove duplicates
df = df.drop_duplicates()  # remove duplicate rows


# End of PANDAS tutorial

"""
