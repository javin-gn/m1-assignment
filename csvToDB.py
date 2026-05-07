import duckdb
import os
import pandas as pd

# Load your CSV file
df = pd.read_csv('data/SGJobData.csv')

if os.path.exists("SGJobData.db"):
    print('There is already a file created. Exiting program.')
    print('To repeat the process delete the file test_duck.db')
    exit(0)


# Connect to a DuckDB file (or :memory: for an in-memory session)
con = duckdb.connect('SGJobData.db')

# Create a table from the existing Pandas DataFrame 'df'
con.execute("CREATE TABLE my_table AS SELECT * FROM df")

# Close connection when done
con.close()




