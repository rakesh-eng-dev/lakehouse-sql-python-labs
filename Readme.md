# lakehouse-sql-python-labs

Hands-on Data Engineering labs covering **T-SQL / SQL Server**, **Python foundations & OOP**, and **SalesDB** sample fixtures—structured as a clean stepping stone toward ETL pipelines, `pytest` validation, Apache Spark, and Databricks Lakehouse workflows.

## Repository Structure

```text
lakehouse-sql-python-labs/
├── data/
│   └── samples/
│       └── salesdb/                    # Sample CSV fixtures (Customers, Employees, Orders, OrdersArchive, Products)
├── python/
│   └── python-foundations/
│       ├── 01_Basics/                  # Variables, data types, casting, operators, scope, comments, input handling
│       ├── 02_Functions/               # Functions, args/kwargs, return values, lambdas & higher-order functions
│       ├── 03_Data_Structures/         # Lists, tuples, sets, dictionaries, nested record patterns
│       ├── 04_Control_Flow/            # Conditionals, loops, break/continue/pass, comprehensions
│       ├── 05_OOP/                     # Classes, constructors, encapsulation, data extractor class
│       ├── 06_Inheritance/             # Single-level, multiple, and multi-level inheritance
│       └── 07_Polymorphism&Decorators/ # Polymorphism & decorator patterns
├── sql/
│   ├── 01_Query_Data_SELECT.sql        # Projections, filtering, GROUP BY, HAVING, DISTINCT, TOP
│   ├── 02_Data_Definition_DDL.sql      # CREATE, ALTER, DROP, primary keys
│   ├── 03_Data_Manipulation_DML.sql    # INSERT, INSERT ... SELECT, UPDATE, DELETE, TRUNCATE
│   ├── 04_Filtering_Data.sql           # Comparison, logical, BETWEEN, IN, LIKE
│   ├── 05_JOINs.sql                    # INNER, LEFT, RIGHT, FULL, anti joins, CROSS, 4-table joins (SalesDB)
│   ├── 06_SETs.sql                     # UNION, UNION ALL, EXCEPT, INTERSECT + schema alignment rules
│   ├── 07_String_Functions.sql         # CONCAT, LOWER/UPPER, TRIM, REPLACE, LEN, LEFT/RIGHT, SUBSTRING
│   ├── 08_Number_Functions.sql         # ROUND, ABS
│   ├── 09_Date_Time_Functions.sql      # GETDATE, DATETRUNC, DATEPART, EOMONTH, FORMAT, CONVERT, CAST, DATEDIFF, ISDATE
│   └── 10_Date_Time_Formats.sql        # Numeric/date format specifiers, date parts, and culture codes
├── .gitignore
└── README.md
