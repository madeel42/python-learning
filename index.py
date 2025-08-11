a = 1  # here declare variable and setting it to one
b = 3

c = a + b

d=[2,3]

d.append('4') #push value at the end of array
d.insert(1,"5") #insert in array at any index which you want 
print(a,"---",b,"sum-->", c, "----",d)

###########

multiple_line_check  = """ multiple string line
multiple string line
"""
name = "adeel"
print(len(name))
print(multiple_line_check)


####

course = "Python Programming"
print(course[0]) ## will take first
print(course[-1]) ## will take last
print(course[0:3])  ## extract first 3 character of this string
print(course[0:])  ## extract from 0 to all end , new copy of string
print(course[:3])  ## will also extract first 3 character of this string
print(course[:])  ## new copy of string
print(course[-3:])  ## extract last 3 character of this string


course_name = "python \"learning" #back slash is an escape character / escape sequences
print(course_name)

####
first = "ali"
last = "ahmad"
full  = first + " " + last  ## concatenation
print(full)

formatted_string = f"{first} {4+3}" ## formatted string

print(formatted_string)

## other buildIn function

course = "python programming"
print(course.upper())
print(course.lower())
print(course.title())
course = " python programming "
## strip remove spaces from beginning  and end of string
print(course.strip()) 
print(course.rstrip()) 
print(course.lstrip()) 

print(course.find("pro")) ## find index of particular characters
print(course.find("Pro")) ##  don't find ,as python is case sensitive it giving -1

print(course.replace("p","j")) ## in this we will replace all lowercase p with j

print("pro" in course) ## its expression it'll check in string that particular character exist , return boolean
print("swift" not in course)

###

x = input('x:')
print(type(x))
y = int(x) + 1 ##type convert string to int
print(y)

