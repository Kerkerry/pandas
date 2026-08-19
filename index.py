# Pandas - Cleaning Data
# Data cleaning means fixing bad data in your data set.

# Bad data could be:
#     .Empty cells
#     .Data in wrong format
#     .Wrong data
#     .Duplicates

# Our Data Set
# In the next chapters we will use this data set
# The data set contains some empty cells ("Date" in row 22, and "Calories" in row 18 and 28).
# The data set contains wrong format ("Date" in row 26).
# The data set contains wrong data ("Duration" in row 7).
# The data set contains duplicates (row 11 and 12).


# Pandas - Cleaning Empty Cells
# Empty Cells
# Empty cells can potentially give you a wrong result when you analyze data.
# Remove Rows
# One way to deal with empty cells is to remove rows that contain empty cells.
# This is usually OK, since data sets can be very big, and removing a few rows will not have a big impact on the result.
import pandas as pd
df=pd.read_csv('data.csv')
# print(df.to_string())
# new_df=df.dropna()
# print(new_df.to_string())

# By default, the dropna() method returns a new DataFrame, and will not change the original.
# If you want to change the original DataFrame, use the inplace = True argument

df0=pd.read_csv('data.csv');
# df0.dropna(inplace=True)
# print(df0.to_string())
# Now, the dropna(inplace = True) will NOT return a new DataFrame, but it will remove all rows containing NULL values from the original DataFrame.2

# Replace Empty Values
# Another way of dealing with empty cells is to insert a new value instead.
# This way you do not have to delete entire rows just because of some empty cells.
# The fillna() method allows us to replace empty cells with a value
# Replace NULL values with the number 130
df1=pd.read_csv('data.csv')
# df1.fillna(130,inplace=True)
# print(df1.to_string())

# Replace Only For Specified Columns
# The example above replaces all empty cells in the whole Data Frame.
# To only replace empty values for one column, specify the column name for the DataFrame
# Replace NULL values in the "Calories" columns with the number 130
# df1.fillna({'Calories':130},inplace=True)
# print(df1.to_string())


# Replace Using Mean, Median, or Mode
# A common way to replace empty cells, is to calculate the mean, median or mode value of the column.
# Pandas uses the mean() median() and mode() methods to calculate the respective values for a specified column1
# Calculate the MEAN, and replace any empty values with it
x=df1['Calories'].mean()
# df1.fillna({'Calories':x},inplace=True)
# print(df1.to_string())
# Mean = the average value (the sum of all values divided by number of values).

# Calculate the MEDIAN, and replace any empty values with it
m=df1['Calories'].median()
# print('Median is: ',m)
# df1.fillna({'Calories':m}, inplace=True)
# print(df1.to_string())
# Median = the value in the middle, after you have sorted all values ascending.


# Calculate the MODE, and replace any empty values with it
n=df1['Calories'].mode()[0]
# df1.fillna({'Pulse':m,'Calories':n},inplace=True)
# print(df1.to_string())
# Mode = the value that appears most frequently.







