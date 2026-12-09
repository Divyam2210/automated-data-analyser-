import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
import sys 
from statsmodels.stats.multicomp import pairwise_tukeyhsd
def error_handling(y):
    if y.lower() == "csv":
        print("You have selected CSV file.")
        x = input("Enter the path to the CSV file: ")
        
        if not x.lower().endswith('.csv'):
                x += '.csv'
        
        try:
                data = pd.read_csv(x, skipinitialspace=True, encoding='utf-8')
                print("Data loaded successfully.")
        except (FileNotFoundError, ValueError, pd.errors.ParserError, ImportError, UnicodeDecodeError) as e:

            print("File not found or Unable to read the file:", e)
            sys.exit() 
        
    elif y.lower() == "excel":
        print("You have selected Excel file.")
        x = input("Enter the path to the Excel file: ")
                
        if not x.lower().endswith('.xlsx'):
                        x += '.xlsx'
                
        try:
                        data = pd.read_excel(x)
                        print("Data loaded successfully.")
        except (FileNotFoundError, ValueError, pd.errors.ParserError, ImportError, UnicodeDecodeError) as e:
            print("File not found or Unable to read the file:", e)
            sys.exit()
    elif y.lower() == "json":
        print("You have selected JSON file.")
        x = input("Enter the path to the JSON file: ")
        if not x.lower().endswith('.json'):
                                x += '.json'
                        
        try:
            data = pd.read_json(x)
            print("Data loaded successfully.")
        except (FileNotFoundError, ValueError, pd.errors.ParserError, ImportError, UnicodeDecodeError) as e:
            print("File not found or Unable to read the file:", e)
            sys.exit()
    else:
        print("Invalid input. Please enter 'csv', 'excel', or 'json'.")
        sys.exit()

    
    return data
    

def data_organisation(data):

    print(data.head())

    print("number of rows and columns are :", data.shape[0],"x", data.shape[1])

    print("Data types of each column are: \n", data.dtypes)
    numeric_column = []
    categorical_column = []
    other_column = []
    
    for column in data.columns:
        if pd.api.types.is_numeric_dtype(data[column]):
            numeric_column.append(column)
        elif (
    pd.api.types.is_object_dtype(data[column])
    or pd.api.types.is_string_dtype(data[column])
    or isinstance(data[column].dtype, pd.CategoricalDtype)):
            categorical_column.append(column)
        else:
            other_column.append(column)

    print("Numeric columns are: ", numeric_column)
    print("Categorical columns are: ", categorical_column)
    print("Other columns are: ", other_column)   
    if numeric_column:
        numeric_stats = data[numeric_column].describe()
        numeric_mode = data[numeric_column].mode()
        missing_values = data[numeric_column].isnull().sum()

        print("\nMean:\n", data[numeric_column].mean())
        print("\nMedian:\n", data[numeric_column].median())
        print("\nMode:\n", numeric_mode)
        print("\nMissing values:\n", missing_values)
        print("\nNumber of Unique values:\n", data[numeric_column].nunique())
        print("\nStandard Deviation:\n", data[numeric_column].std())
    
    if categorical_column:
            for column in categorical_column:
                print('\n=== Categorical Analysis===\n')

                print(f'Column: {column}')
                print(f'Unique Values: {data[column].nunique()}') 
                print(f'Mode:\n{data[column].mode().to_list()}')
                print("Missing values:", data[column].isnull().sum())
                print("Frequency of each category:\n",
                    data[column].value_counts(dropna=False))

    else:
            print("No categorical columns found.")
    return numeric_column, categorical_column, other_column  



def analyse_distribution(data, numeric_columns):
    if not numeric_columns:
        print("No numerical columns available for distribution analysis.")
        return {}
    analysis_result = {}
    print("\n=== Distribution Analysis ===")

    for column in numeric_columns:

        values = data[column].dropna()
        
        if values.empty:
            print(f"\n{column}: No valid numerical values.")
            continue

        print(f"\n========== {column} ==========")

        print("Mean:", values.mean())
        print("Median:", values.median())
        print("Standard Deviation:", values.std())
        print("Skewness:", values.skew())
        print("Kurtosis:", values.kurtosis())
        print("Number of unique values:", values.nunique())
    
        # IQR calculation
        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        # Identify potential outliers
        outliers = values[(values < lower) | (values > upper)]

        print("IQR:", iqr)
        print("Lower boundary:", lower)
        print("Upper boundary:", upper)
        print("Number of potential outliers:", len(outliers))
        print("Potential outlier values:", outliers.tolist())

        analysis_result[column] = {"mean":values.mean(), "median":values.median(), "standard_deviation":values.std(), "Skewness":values.skew(),"Kurtosis":values.kurtosis(), "unique":values.nunique(), "IQR":iqr,"Potential_outliers":outliers}
    return analysis_result



def graph_selector(data, numeric_columns, categorical_columns, analysis_result):
    numeric_columns = [
    col for col in numeric_columns if data[col].notna().any()
]

    categorical_columns = [
    col for col in categorical_columns if data[col].notna().any()
]
    if not numeric_columns and not categorical_columns:
         print("No columns found")
         sys.exit()
 
    print("\n========== GRAPH SELECTOR ==========")

    graphs = {
        "1": "Histogram",
        "2": "Box Plot",
        "3": "Violin Plot",
        "4": "KDE Plot",
        "5": "Scatter Plot",
        "6": "Line Plot",
        "7": "Bar Chart",
        "8": "Count Plot",
        "9": "Pie Chart",
        "10": "Heatmap",
        "11": "Pair Plot"
    }

    for key, graph in graphs.items():
        print(f"{key}. {graph}")

    choice = input("\nSelect a graph (enter number): ")

    if choice not in graphs:
        print("Invalid selection.")
        return
    graph = graphs[choice]

    print("You selected:", graph)
    
    if choice in ["1", "2", "3", "4", "5", "6", "10", "11"] and not numeric_columns:
            print("This graph requires numerical columns.")
            return
    if choice in ["7", "8", "9"] and not categorical_columns:
            print("This graph requires categorical columns.")
            return
    
    if choice in ["10", "11"] and len(numeric_columns) < 2:
            print("This graph requires at least two numerical columns.")
            return
    if choice in ["1", "2", "3", "4"]:
        print("Available numerical columns:", numeric_columns)
        while True:
            column = input("Enter numerical column: ")

            if column in numeric_columns:
                break
            print("Invalid Column, try again:")
    elif choice in ["5", "6"]:
        print("Available numerical columns:", numeric_columns)
        while True:
            x = input("Enter X-axis column: ")
            y = input("Enter Y-axis column: ")

            if x in numeric_columns and y in numeric_columns and x!=y:
                break

            print("Invalid numerical column.try again")
            

    elif choice in ["7", "8", "9"]:
        print("Available categorical columns:", categorical_columns)
        while True:
            column = input("Enter categorical column: ")

            if column in categorical_columns:
                break
            print("Invalid categorical column.TRy again:")
        

    elif choice == "10":
        column = None



    
    if choice == '1':
          sns.histplot(data=data, x = column, kde=True)
          
    elif choice == "2":
        sns.boxplot(data=data, y=column)

    elif choice == "3":
        sns.violinplot(data=data, y=column)

    elif choice == "4":
        sns.kdeplot(data=data, x=column)

    elif choice == "5":
        sns.scatterplot(data=data, x=x, y=y)

    elif choice == "6":
        sns.lineplot(data=data, x=x, y=y)

    elif choice == "7":
        counts = data[column].value_counts()

        sns.barplot(
            x=counts.index,
            y=counts.values
        )
        plt.xlabel(column)
        plt.ylabel("Frequency")

    elif choice == "8":
        sns.countplot(data=data, x=column)

    elif choice == "9":
        data[column].value_counts().plot.pie(
            autopct="%1.1f%%"
        )
        plt.ylabel("")

    elif choice == "10":
        sns.heatmap(
            data[numeric_columns].corr(),
            annot=True,
            cmap="coolwarm"
        )

    elif choice == "11":
        pair =sns.pairplot(data[numeric_columns])

        pair.fig.suptitle("Pair Plot", y=1.02)
    plt.show()
    

    #planning multiple graphs

    d = input("do you want to see multiple charts? y/n: ")
    if d == "y":
             fig, axes = plt.subplots(2,2)
             while True:
                x = input("enter the X column name: ").strip()
                y = input("enter the Y column name: ").strip()
                if x in numeric_columns and y in numeric_columns and x != y:
                     break
                print("Invalid Columns")
             sns.scatterplot(data = data, x = x, y = y, ax = axes[0][0])
             sns.boxplot(data=data, y=x, ax=axes[0][1])
             sns.histplot(data=data,x=x,  ax=axes[1][0])
             sns.violinplot(data=data,x=x,y=y, ax=axes[1][1])
             axes[0][0].set_title("Scatterplot Graph")
             axes[0][1].set_title(f"Boxplot Graph of {x}")
             axes[1][0].set_title(f"Histogram Graph of {x}")
             axes[1][1].set_title("Violin Plot Graph")
             plt.tight_layout()
             plt.show()
         
    elif d =="n":
         print("Skipping multiple charts.")
    else:
         print("Please choose the correct thing")



    required_columns = ["condition", "TP53_expression"]
    required_groups = ["Control", "Drug_A", "Drug_B"]

    if all(col in data.columns for col in required_columns):

        available_groups = data["condition"].unique()

        if all(group in available_groups for group in required_groups):
            grouped_data = data.groupby("condition")[numeric_columns].mean()
        
            print(grouped_data)
        
            grouped_stats = data.groupby("condition")["TP53_expression"].agg(['mean', 'std', 'count'])
        
            grouped_stats["SEM"] = grouped_stats['std']/np.sqrt(grouped_stats['count'])
            
            print(grouped_stats)
        
            sns.barplot(
            data=data,
            x="condition",
            y="TP53_expression",
            errorbar=("se", 1)
        )
        
            plt.title("TP53 Expression Across Conditions")
            plt.ylabel("TP53 Expression")
            plt.show()
        

            control = data[data['condition'] == "Control"]["TP53_expression"] 
            drug_a = data[data['condition'] == "Drug_A"]["TP53_expression"] 
            drug_b = data[data['condition'] == "Drug_B"]["TP53_expression"] 
        
            f_value, p_value = stats.f_oneway(control, drug_a, drug_b)
        
            print('F-statistic: ', f_value)
            print('p-value: ', p_value)
        
        
            tukey = pairwise_tukeyhsd(
            endog=data["TP53_expression"],
            groups=data["condition"],
            alpha=0.05
        )
        
        
            print(tukey)
    else:
        print("This analysis requires condition and TP53_expression columns.")
    
    








if __name__ == "__main__":
    print("Welcome to the Automated Data Analyser!")
    y = input("What type of file do you want to analyse? (csv, excel, json): ")  #json for future use
    data = error_handling(y)
    numeric_columns, categorical_columns, other_columns = data_organisation(data)
    analysis_result = analyse_distribution(data, numeric_columns)
    
    recommendations = graph_selector(
    data,
    numeric_columns,
    categorical_columns,
    analysis_result
      )
