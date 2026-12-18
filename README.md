📊 Pass & Fail Marks Counter

A simple and beginner-friendly Python script that evaluates a list of student marks and counts the total number of passing and failing scores.

✨ Features

• Empty List Handling: Safely checks if the marks list is empty before processing.
• Custom Passing Threshold: Considers a score of 50 or above as a pass.
• Clear Output: Displays the exact count of passing and failing marks directly in the console.
• Zero Dependencies: Uses only built-in Python features—no external libraries required!

🛠️ How It Works

1. The count_pass_fail(marks) function accepts a Python list of numbers.
2. If the list is empty ([]), it prints a message letting you know no marks are available.
3. Otherwise, it loops through each score:
	• >= 50 ➡️ Increments pass_count ✅
	• < 50 ➡️ Increments fail_count ❌
4. Finally, it prints the total pass and fail counts.

🚀 Getting Started


Prerequisites

• Python 3.x installed on your machine.

Usage

1. Clone this repository to your local machine.
2. Open your terminal in the project folder and run the Python script (python pass_fail_counter.py).

💻 Example Output

text
total pass:- 1
total fail:- 2
noo marks availiable
total pass:- 2
total fail:- 1
