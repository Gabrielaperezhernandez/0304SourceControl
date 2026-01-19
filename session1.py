#0102 INTRODUCTION TO PROGRAMMING FOR ECONOMISTS II

print("Hello World")
print('Hello World')
# can print with double quote or single quote - they do this so you can print a quote (e.g. if someone is saying something)
print('and Joe said: "Hello"')
# python takes things in quotes as a STRING, if it isn't between quotes it thinks that it has to interpret what you have written : · if you don't put quotes it will not be able to figure out what you mean
print("2+5")
# here it prints exactly "2+5" because that is what you told it to do
# but if you do it without quotes then it will do the mathematical sum of that
print(2+5)
# COMMENTING OUT A LINE - the use of the hashtag is called commenting out a line - when the code runs it will not run this line
print('"'"'")
print("Hello" "World")
print("\"'")

# you can print multiple things using comma separator
print("2+3+4+5 =", 2+3+4+5) #it prints an extra space between parameters (regardless of whether you put a space after the comma or not)
# every comma means a space will be inserted
print("my age is", 22 + 22, "and I am", 100+86, "cm tall")
# we can change how parameters are spaced out
print("my age is", 40)
# By using SEP, you can customise the automatic space that python creates between parameters
print("my age is", 40, sep = "bob")
print(1,2,3,4,5, sep = "bob")
print("my age is:", 22 + 22, ". I am: ", 100+86, "cm tall.", sep = "")
# By using END, you can control what happens once the print has finished (prevent the next print to be printed on a new line)
print(1,2,3,4,5, sep = "bob", end = "BOB")
print(1,2,3,4,5)
print(1,2,3,4,5, sep = "bob", end = "\n\n\n") #\n tells it to introduce new lines, in this example it prints three lines before it prints the next line of code
print(1,2,3,4,5)

#0304 SOURCE CONTROL
print("Hello World again")
