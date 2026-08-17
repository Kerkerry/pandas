import pandas as pd;
# Series and indexing
a=[3,2,8,200,10];
b=['Kerry','Jane','Annet','John', 'Cliford','Terry']
vara=pd.Series(a, index=["x","y","z","xx","zz"]);
# print(vara)
# print("Accessed item at postion xx: ", vara['xx'])
varb=pd.Series(b,index=["Position 1","Position 2","Position 3","Position 4", "Position 5","Position 6"]);
# print(varb);
# print("Accessed item: ", varb['Position 5'])

# Key/Value Objects as Series
calories={"day 1":320, "day 2":400,"day 3":210,"day 4":533}
varc=pd.Series(calories);
# print(varc)

# Create a Series using only data from "day1" and "day2"
vard=pd.Series(calories,index=["day 1","day 3"]);
# print(vard)


# DataFrames
# Data sets in Pandas are usually multi-dimensional tables, called DataFrames.
# Series is like a column, a DataFrame is the whole table.
data={
    "calories":[420,320,275,399],
    "duration":[50,45,40,35]
}

vare=pd.DataFrame(data)
print(vare)
