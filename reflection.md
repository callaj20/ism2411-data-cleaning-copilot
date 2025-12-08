What Copilot generated
Which functions or code blocks came primarily from Copilot’s suggestions? How did you prompt it (comments, partial code, etc.)? I wrote partial comments like # load csv file into dataframe or # clean missing values. I sometimes began typing df. and Copilot suggested completions like .dropna() or .fillna(). For column renaming, I typed # make column names consistent and Copilot generated the list comprehension.

What you modified
Copilot suggested filling missing values with the mean for all columns. I modified it to only apply to numeric columns. To ensure the cleaning steps were context‑appropriat not overwriting text fields). To make the code more readable and aligned with best practices in data analysis.


What changes did you make to Copilot’s code (renaming variables, changing logic, simplifying steps)? Why were those changes needed?
What you learned
What did you learn about data cleaning in Python and about using Copilot as a tool (strengths and limitations)? Include at least one specific example.

Cleaning requires context‑sensitive decisions: you can’t blindly apply .fillna() or .dropna() without knowing the data type. Column renaming is crucial for consistency, especially when working with multiple datasets.Example: Copilot suggested filling missing values with the mean. I learned that this works only for numeric data, so I had to adjust the code to avoid errors with string columns. Sometimes too generic—suggestions may not fit the specific dataset.
Requires human judgment to adapt code responsibly
