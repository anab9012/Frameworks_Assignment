# Importing the necessary libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
import os
import re
# Part One
# 1.Downloading and loading the data:
csvfile_path="metadata.csv"

# Loading the first 5000 rows into pandas Dataframe
try:
  print("Loading the first 5000 rows into pandas Dataframe")
# Using the 'nrows' parameter to read only the specified number of rows
  df=pd.read_csv(csvfile_path,nrows=5000)
# Saving the subset to a new file
  df.to_csv('dataset_first_5000.csv',index=False)
except Exception as e:
  print("Error when loafing the file")
# Examining and printing the first 5 rows of the dataframe
print("\nPrinting the first 5 rows")
print(df.head())

#2.Basic data exploration:
# Checking the dataframe dimensions i.e the dimensions of the columns and rows by using the .shape attribute of the dataframe.
print("\nPrinting the total number of rows and columns in our dataframe") 
print(df.shape)
# Checking the datatypes of each column in our dataframe
print("\nChecking the datatypes of each column in our dataframe")
print(df.info())

#Checking for missing values in important columns
print("\nChecking for missing values in important columns")
# Checking for missing values by combining the isnull() method to check for missing values and .sum() method to count all the number of columns with the missing values
print(df.isnull().sum())
# Generating basic statistics for numerical columns using the .describe() function
print("\nGenerating basic statistics for missing columns")
print(df.describe())

# Part2: Data cleaning and Presentation
#3.Handling missing data
#Identifying columns with any missing value
print("\nChecking for any missing values in our columns")
print(df.isnull().sum())
#Deciding how to handle missing values by dropping the rows with missing values by using the .dropna()
print("\nDropping the rows with missing values")
df.dropna()
# Creating a cleaned version of the dataset using.to_csv() function
print("\nCreating a new version of the datase")
df.to_csv('cleaned_metadata.csv',index=False)
# 4. Preparing data for analysis
#Converting date columns to datetime format 
print("\nConvering the date column into datetime format" )
df['publish_time']=pd.to_datetime(df['publish_time'],errors='coerce')

#Extracting year from publish_ date for time_based analysis where df['publish_time'] selects the column we just converted into datetime format,.dt is used to access properies of a datetime column and .year is the specific property we want to extract from the publish_time column
print("\nExtracting the year from the publish_time column")
year=df['year']=df['publish_time'].dt.year

#Part3:Data Analysis and Visualization:
#5.Performing basic analysis
#Counting papers(rows) per publication year by using df.groupby('year) which groups all the rows in our dataframe based on the unique values in the year column abd the .size() method to count how many items are in each of those groups and storing the results in a variable named papers_per_year
print("\nCounting the number of rows/papers per publication year")
papers_per_year=df.groupby('year').size()
#Identifying top journals publishing COVID-19 research
#We'll use the df['journal] to select the column we wantand the the.values_counts() method to group the occurences of each unique value in a column
print("\nIdentifying the top journal")
top_journals=df['journal'].value_counts()
#We'll use the .head() method to display the top 5 rows
print(top_journals.head())

#Finding most frequent words in titles (using simple word frequency)
#Defining the file path
cleaned_file_path = "cleaned_metadata.csv"

#  Loading the cleaned dataset ---
if not os.path.exists(cleaned_file_path):
    print("Error: The file 'cleaned_file_path' was not found.")
    print("Please make sure you have run the previous script to create this clean version of the df dataframe  file.")
    exit()

try:
    print("Loading the cleaned dataset...")
    #Te pd.read_csv reads the contents of the cleaned_file_path which is comma deliminated and converts it into a DataFrame structure which is like a table format
    df = pd.read_csv(cleaned_file_path)
    print("Dataset loaded successfully.")

    # Drop rows where the title is missing  to avoid errors that may arise
    df.dropna(subset=['title'], inplace=True)
    
    #  Prepare the data for word frequency analysis 
    print("Processing titles to find word frequency")
    
    # Use a variable to refer to the titles column
    #Telling the computer to give me all the data from the columns named title from the df dataset and storing it inside a variable named titles since the data will be the titles
    titles = df['title']
    
    # Converting  all titles to lowercase
    lowercase_titles = titles.str.casefold()
    
    # Remove all non-alphanumeric characters and replace with spaces
    cleaned_titles = lowercase_titles.str.replace(r'[^a-z0-9\s]', '', regex=True)
    
    #  Split and count words in one line using explode ---
    # The combination of str.split(), explode(), and value_counts() is a simple and efficient way to count words
    word_counts = cleaned_titles.str.split().explode().value_counts()
    
    #  Remove/filtering common "stopwords" that don't add meaning ---
    stopwords = ['the', 'and', 'in', 'of', 'to', 'for', 'with', 'on', 'by', 'a', 'an', 'as', 'is', 'are', 'was', 'were', 'from', 'with', 'or', 'at', 'which', 'that', 'this', 'have', 'from', 'we', 'they', 'it', 'its', 'et', 'al', 'can', 'has']
    word_counts = word_counts[~word_counts.index.isin(stopwords)]
    
    # Find the top 20 most common words and storing it in a variable named top_words
    print("the top most 20 rows.")
    top_words = word_counts.head(20)

    print("\n--- Top 20 Most Frequent Words in Titles (Final Method) ---")
    print(top_words)

except Exception as e:
    print(f"An error occurred: {e}")

#6.Creating Visualizations:
# Plotting the number of publications over time i.e plotting  year vs publications  per year 
#Getting the publication_per_year
print("\nGetting the number of publications per year")
# Here the df['year'] gets all the data from the year column and .value_counts() counts the number of unique occurences in that data gotten from the year column
publication_per_year=year.value_counts()
publication_per_year=publication_per_year.sort_index()
#My data for y axis will be the publication_per_year and the data for the x axis will be the year
plt.plot(publication_per_year.values,publication_per_year.index)
plt.show()
#Creating a bar chart of top publishing journals
# First getting the data from the journal column using df['journal'] andCounting the number of times each journal appears using .value_counts() and storing it in a variable named count_journal
count_journal=df['journal'].value_counts()
#Choosing the top 5 most count using count_jounal.head(5) and storing in a variable named top5_count
top5_count=count_journal.head(5)
#Plotting the bar chart
print("\nPlotting the bar chart in a few")
plt.figure(figsize=(12,7))
plt.bar(top5_count.index,top5_count.values,color='lightpink')
#Rotate x-axis labels to prevent overlap
plt.xticks(rotation=45, ha='right')
#Adjusting the plot to make sure everything fits
plt.tight_layout()
#Making a chart header
plt.title('Top 5 Journals')
plt.xlabel('Journals')
plt.ylabel('Publications_per_year')
plt.show()
