Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#intput formate
a=input()
ayaz
a
'ayaz'
a=input("enter the value")
enter the value
a=input("enter the value:")
enter the value:10
a=
SyntaxError: invalid syntax
a
'10'
marks=int(input("enter the price:"))
enter the price:123.452
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    marks=int(input("enter the price:"))
ValueError: invalid literal for int() with base 10: '123.452'
marks=int(input("enter the marks:"))
enter the marks:12340.2
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    marks=int(input("enter the marks:"))
ValueError: invalid literal for int() with base 10: '12340.2'
marks=int(input("enter the marks:"))
enter the marks:12
list=input("enter the name:")
enter the name:ayaz fayaz riyaz
name
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    name
NameError: name 'name' is not defined
name:.
SyntaxError: invalid syntax
name:
    
SyntaxError: invalid syntax
list=input("enter the name:")
enter the name:ayaz fayaz riyaz
SyntaxError: multiple statements found while compiling a single statement
list=input("enter the name:")
enter the name:ayaz fayaz riyaz
SyntaxError: multiple statements found while compiling a single statement

list=input("enter the name:")
enter the name:ayaz 
list
'ayaz '
name .spilt()
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    name .spilt()
NameError: name 'name' is not defined
name.spilt()
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    name.spilt()
NameError: name 'name' is not defined
name.split()
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    name.split()
NameError: name 'name' is not defined
names.split
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    names.split
NameError: name 'names' is not defined
names.split()
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    names.split()
NameError: name 'names' is not defined
list=input("enter the names:")
enter the names:ayaz
name.split()
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    name.split()
NameError: name 'name' is not defined
list=input("enter the names:")
enter the names:ayaz
names.split()
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    names.split()
NameError: name 'names' is not defined
list = input("Enter the names: ")
Enter the names: karthik ayaz
list
'karthik ayaz'
names.split()
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    names.split()
NameError: name 'names' is not defined
Enter the names: karthik,ayaz
SyntaxError: invalid syntax
names.split()
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    names.split()
NameError: name 'names' is not defined
names.split(',')
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    names.split(',')
NameError: name 'names' is not defined
names = input("Enter the names: ").split()
Enter the names: karthik ayaz
names
['karthik', 'ayaz']
marks = input().split()
12 13 35 20 
marks
['12', '13', '35', '20']
map(int,marks)
<map object at 0x000001C0E65EA6B0>
list(map(int,marks))
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    list(map(int,marks))
TypeError: 'str' object is not callable
marks=list(map(int,input("enter the marks").split()))
enter the marks12 220 26 36 336 45
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    marks=list(map(int,input("enter the marks").split()))
TypeError: 'str' object is not callable
marks=list(map(int,input("enter the marks").split()))
enter the marks12 13 35 20
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    marks=list(map(int,input("enter the marks").split()))
TypeError: 'str' object is not callable
marks=tuble(map(int,input("enter the marks").split()))
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    marks=tuble(map(int,input("enter the marks").split()))
NameError: name 'tuble' is not defined. Did you mean: 'tuple'?
a,b[1,2]
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    a,b[1,2]
NameError: name 'b' is not defined
a,b=[1,2]
a
1
b
2
a,b,c=(1,12.3,"str")
a
1
b
12.3
c
'str'
email,password=input("enter the name,password:").split()
enter the name,password:shaikayaz57@gmail.com,ayaz57
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    email,password=input("enter the name,password:").split()
ValueError: not enough values to unpack (expected 2, got 1)
email,password=input("enter the name,password:").split()
enter the name,password:ayaz@gmail.com 12345
email
'ayaz@gmail.com'
password
'12345'
name,marks=ayaz 99
SyntaxError: invalid syntax
name,marks=("ayaz",95)
name
'ayaz'
>>> marks
95
>>> int(marks)
95
>>> a,b,c=list(map(int,input().split()))
12 34 45
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    a,b,c=list(map(int,input().split()))
TypeError: 'str' object is not callable
>>> email,password=input("enter the name,password:").split()
enter the name,password:
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    email,password=input("enter the name,password:").split()
ValueError: not enough values to unpack (expected 2, got 0)
>>> a,b,c=list(map(int,input().split()))
a
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    a,b,c=list(map(int,input().split()))
TypeError: 'str' object is not callable
>>> 
>>> 
>>> 
>>> status=eval(input())
status
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    status=eval(input())
  File "<string>", line 1, in <module>
    __import__('idlelib.run').run.main(True)
NameError: name 'status' is not defined
>>> status=eval(input())
2+3j
>>> type(status)
<class 'complex'>
>>> status=
SyntaxError: invalid syntax
>>> status
(2+3j)
>>> status=eval(input())
[1,2,3,4]
>>> status
[1, 2, 3, 4]
