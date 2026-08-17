import  pandas as pd;
# What is a DataFrame?
# A Pandas DataFrame is a 2 dimensional data structure, like a 2 dimensional array, or a table with rows and columns.
data={
    "calories":[470,450,560,390],
    "duration":[50,45,40,35]
}
#load data into a DataFrame object:
df=pd.DataFrame(data);
# print(df)

# Locate Row
# As you can see from the result above, the DataFrame is like a table with rows and columns.
# Pandas use the loc attribute to return one or more specified row(s)
row=df.loc[2]
# print(row)
# This example returns a Pandas Series.

# Return row 0 and 1
row1and2=df.loc[[0,1]];
# print(row1and2)
# When using [], the result is a Pandas DataFrame.

# Named Indexes
# With the index argument, you can name your own indexes.
data2={
    "litres":[150,355,700,455,422],
    "homes":[2,8,9,5,6]
}

df1=pd.DataFrame(data2,index=["day 1","day 2","day 3","day 4","day 5"]);
# print(df1)

# Locate Named Indexes
# Use the named index in the loc attribute to return the specified row(s).
# Return "day2"
day3=df1.loc["day 3"]
# print(day3)


# Load Files Into a DataFrame
# If your data sets are stored in a file, Pandas can load them into a DataFrame.
# Load a comma separated file (CSV file) into a DataFrame
df4=pd.read_csv('data.csv')
print(df4)

