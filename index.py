# Pandas Read CSV
# Read CSV Files
# A simple way to store big data sets is to use CSV files (comma separated files).
# CSV files contains plain text and is a well know format that can be read by everyone including Pandas.
# In our examples we will be using a CSV file called 'data.csv'.
import pandas as pd;

df=pd.read_csv('data.csv');
# Use to_string() to print the entire DataFrame.
dftostring=df.to_string();
# print(dftostring);


# If you have a large DataFrame with many rows, Pandas will only return the first 5 rows, and the last 5 rows:
# print(df)


# max_rows
# The number of rows returned is defined in Pandas option settings.
# You can check your system's maximum rows with the pd.options.display.max_rows statement.
# Check the number of maximum returned rows:
maxrownum=pd.options.display.max_rows
# print(maxrownum)
# In my system the number is 60, which means that if the DataFrame contains more than 60 rows, 
# the print(df) statement will return only the headers and the first and last 5 rows.
# You can change the maximum rows number with the same statement.

# Increase the maximum number of rows to display the entire DataFrame
pd.options.display.max_rows=9999
maxrownumincreased=pd.options.display.max_rows
df0=pd.read_csv('data.csv')
print(df0)