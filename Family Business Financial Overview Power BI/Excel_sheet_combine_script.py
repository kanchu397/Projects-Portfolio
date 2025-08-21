# This script reads all the sheets from a single Excel workbook and combines them
# into one single master CSV file for analysis.
# It adds a new column 'ClientName' to identify which sheet the data came from.

# You will need to install the pandas and openpyxl libraries first.
# Open your command prompt or terminal and type:
# pip install pandas openpyxl

import pandas as pd
import os

# --- STEP 1: SET UP YOUR FILE ---
# IMPORTANT: Create a folder on your computer, for example, on your Desktop.
# Name the folder "ExcelProject".
# Place your single Excel file (the one with 69 sheets) inside this "ExcelProject" folder.

# --- STEP 2: CONFIGURE THE SCRIPT ---
# Update this path to point to your single Excel file.
# Make sure to include the full filename.
# Use forward slashes / instead of backslashes \.
# Example: 'C:/Users/Kanchit/Desktop/ExcelProject/YourDataFile.xlsx'
source_excel_file_path = 'C:/Users/YourUsername/Desktop/ExcelProject/Combined_Financial_Data.xlsx'

# This is the name of the final combined file you want to create.
# It will be saved in the same "ExcelProject" folder.
output_file_name = 'Master_Financial_Data.csv'

# --- STEP 3: RUN THE SCRIPT ---
# No need to change anything below this line.

def combine_sheets_from_excel(source_file, output_name):
    """
    Reads all sheets from a single Excel file, adds a 'ClientName' column based on
    the sheet name, and combines them into a single master CSV file.
    """
    # Construct the full path for the output file
    output_path = os.path.join(os.path.dirname(source_file), output_name)

    try:
        # Load the Excel file and get all sheet names
        xls = pd.ExcelFile(source_file)
        sheet_names = xls.sheet_names
        print(f"Found {len(sheet_names)} sheets to combine in the workbook.")
    except FileNotFoundError:
        print(f"Error: The file was not found at the specified path.")
        print(f"Please check the path: {source_file}")
        return
    except Exception as e:
        print(f"An error occurred while trying to read the Excel file: {e}")
        return

    # Create an empty list to hold each individual DataFrame
    all_dataframes = []
    
    # Loop through all the sheet names
    for sheet_name in sheet_names:
        try:
            print(f"Processing sheet: '{sheet_name}'...")
            
            # Read the current sheet into a DataFrame
            # We use 'header=None' and 'skiprows' to handle potentially messy headers
            # and then try to find the real header row.
            df = pd.read_excel(xls, sheet_name=sheet_name)

            # A simple check to find the actual header row if there are blank rows at the top
            # This is a common issue in real-world Excel files.
            for i in range(len(df)):
                if 'DATE' in str(df.iloc[i].to_string()):
                    df = pd.read_excel(xls, sheet_name=sheet_name, header=i)
                    break
            
            # Add the sheet name as the 'ClientName'
            df['ClientName'] = sheet_name.strip()
            
            # Add the processed DataFrame to our list
            all_dataframes.append(df)

        except Exception as e:
            print(f"Could not process sheet: '{sheet_name}'")
            print(f"Error: {e}")

    if not all_dataframes:
        print("No data was processed. Aborting.")
        return

    # Concatenate all the DataFrames in the list into one master DataFrame
    print("\nCombining all data into a single master file...")
    master_df = pd.concat(all_dataframes, ignore_index=True)

    # Save the final master DataFrame to a new CSV file
    master_df.to_csv(output_path, index=False, encoding='utf-8')

    print("\n-----------------------------------------")
    print("Success! All sheets have been combined.")
    print(f"The master file is saved as: {output_path}")
    print("-----------------------------------------")


# Run the main function
if __name__ == "__main__":
    combine_sheets_from_excel(source_excel_file_path, output_file_name)