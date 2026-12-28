#pandas -> Library -> data analysis and manipulation

# Tabular -> Row & Columns
#   Name       Age          City            Pincode
#   Nandhini    27          Chennai         982374
#   CHarlie     25          Hyd             238933

# Series -> A column in tabular data
# DataFrame -> is the tabular data

#############################################
#Pandas Intro
import pandas as pd
mydict = {"Name":['Nandhini','Charlie','Alice','Bob'],'Age':[27,25,30,40]}
# ##########################
# #       Name        Age
# #      Nandhini     27
# #      Charlie₹     25
# #      Alice        30

df = pd.DataFrame(mydict, index=['emp1','emp2','emp3','emp4'])
print(df)

############ access ###################
print(df['Name'])
print(df.loc['emp1'])
print(df['Name'].loc['emp1'])
print(df.loc[['emp1'],['Name']])


################### Concat ##########################
new_df = pd.DataFrame({"Name":['Ram'],'Age':[27]}, index=['emp5'])

df = pd.concat([df,new_df])

print(df)

################### import from csv ########################

data_set = pd.read_csv('data_set/employees_messy.csv', index_col='employee_id')
print(data_set)

print(data_set.to_string())

print(data_set.loc[178:194:2])

filtered_data = data_set[(data_set['age']>30)]
print(len(filtered_data))
filtered_data = data_set[(data_set['age']>30) | (data_set['department']=='HR')]
print(len(filtered_data))
print(filtered_data)


