# #Exercise 1-2
# infile = open('studentdata.txt','r')
# for line in infile:
#     grades = []
#     list = line.split()
#     name = list[0]
#     grades_all = 0
#     for i in list[1:]:
#         grades_all += int(i)
#         grades.append(int(i))
#     avg = grades_all / (len(list)-1)
#     print(name,"min:", min(grades), "max:", max(grades), avg)
# infile.close()

# #Exercise 3
# import turtle
# wn = turtle.Screen()
# wn.setup(width=668, height=460)
# wn.setworldcoordinates(-260, -260, 400, 200)
# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()
#
# infile = open('mystery.txt','r')
# for line in infile:
#     values = line.split()
#     if len(values) == 0:
#         continue
#     elif values[0] == 'UP':
#         t.up()
#     elif values[0] == 'DOWN':
#         t.down()
#     else:
#         x = int(values[0])
#         y = int(values[1])
#         t.goto(x, y)
# infile.close()
# wn.exitonclick()

# #Exercise 4
# outfile = open('numbers.txt', 'w')
# for i in range(5):
#     number = input('Enter number '+ str(i+1) + ": ")
#     outfile.write(str(number) + '\n')
# outfile.close()
#
# infile = open("numbers.txt", "r")
# total = 0
# for line in infile:
#     total += int(line)
# print(total)

# #Exercise 5
# infile = open('python_text.txt', 'r')
# counter = 0
# for line in infile:
#     for word in line.split():
#         word = word.strip(".,!?;:*()")
#         if word.lower() == "python":
#             counter += 1
# print("Pyhton counter total value is:", counter)

# #Exercise 6
# infile = open('students.txt', 'r')
# names = []
# for line in infile:
#     names.append(line.strip())
# sortednames = sorted(names)
# infile.close()
# outfile = open('sorted_students.txt', 'w')
# for name in sortednames:
#     outfile.write(name + "\n")
# outfile.close()

# #Exercise 7
# infile = open('messy.txt', 'r')
# def remove_blank_lines(source, destination):
#     for line in source:
#         if line.split() == []:
#             continue
#         else:
#             destination.write(line)
# outfile = open('tidy.txt', 'w')
# remove_blank_lines(infile, outfile)
# outfile.close()
# check = open("tidy.txt", "r")
# print(check.read())
# check.close()

# #Exercise 8
# infile = open("values.txt", "r")
# def filter_even(filename):
#     even_numbers = []
#     for line in filename:
#         values = line.split()
#         for value in values:
#             if int(value) % 2 == 0:
#                 even_numbers.append(value)
#     return even_numbers
# print(filter_even(infile))


















































