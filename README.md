# PROJECT 2: INTERACTIVE CALCULATOR
## Overview
This program is an interactive calculator that is used for various mathematical calculations.
## Features
- The programs begins with a print message(interactive calculator)
- User is then presented with options and the asked to select one worth using.
- The user is then prompted for the first and then the second number inorder to calculate
them.
- A result of the previous two numbers is the diplayed.
- The user is asked if he'd wish to perform another calculation or stop the program.
- shows a calculation history of the previous calculation when the user decides to repeat the program
## Tech stack
- Editor used:VS Code
- Python version used: 3.14.3
- Libraries or modules used: No libraries or modules were used

# Installation

### Prerequisites
- Python 3 installed

### Running the project
1.Download or clone the repository
2.Navigate to the project directory
3.Run the following command

''' bash
python"main.py"

## Usage

The program prints a list of mathematical options which you must choose only one of your choice.After choosing the type of mathematical operator you want to use,you will be then prompted to input the first and then the second number to be used in the calculation.
The result is calculated and diplayed, You will then be asked if you would like to perform another calculation,If your answer is yes, the program will repeat itself to be used again with a different operand and numbers of your choice,if the answer is no the program stops the an end messsage. 

## Development process
I began with my notebook and pen, since i find it easy to bring ideas properly,i first started the program with only one operator which is addition, defined its own math function and Then statements to validate the choice of the operand and then calculation using the function call followed by printing output.I then added a while loop to make the program repeat if the user wants to or not.
From there ounce the whole lot of the program was running good,i the began adding operators and then defining their appropriate functions and making their appropriate statements.And finally by adding a sort of calculation history that has the calculation of the previous programm
## Lessons learned
- When trying to add a try block to handle a ZeroDivisonError,i ran into errors because i was adding the try block on the literal block that has a division calculation(which was in a statement that was also within a loop),ive learned that the try block must have the main program inside and its exception message at the every end of the program because the message will be displayed the moment the error is triggered regardless of where the division calculation in the program is.
- Ive also learned that the intializer,condition and updator when using a loop dont only apply to numeric values only, they apply to strings too and so forth.Otherwise this was a very fun project to build despits have some short circuits in my brain and getting stuck trying to catch a bug its worth the while.
## Areas for improvement
= Add more mathematical operators
