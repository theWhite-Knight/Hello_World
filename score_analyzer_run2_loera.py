# ...And, if you flip it around, you might hear "Look for the Eye." or "What's up."
import score_analyzer_function2_loera
x = int(input("How many grades need to be graded?\n")) # sets variable.
for i in range(1,x+1):
    name = input("Enter a name...\n")
    number = int(input("Enter a grade...\n"))
    letter = score_analyzer_function2_loera.gradeScale(number)
    print(score_analyzer_function2_loera.record(name, number, letter))