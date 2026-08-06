Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#data types
#int float complex
a = 12
type(a)
<class 'int'>
b = 13.4
type(b)
<class 'float'>
c = 12+4j
type(c)
<class 'complex'>
c = 12+6j
c
(12+6j)
#sequence
# str list tuple
s = 'codenan'
id(s)
1519553058912
s = codegnan
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    s = codegnan
NameError: name 'codegnan' is not defined
s = 'aaaaaaaa'
s
'aaaaaaaa'
>>> type (s)
<class 'str'>
>>> 1=[1,2,3,4,5,6]
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> 1 = [1,2,3,4,5,6]
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> 1 = [1,2,3,4,5,5,6]
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> l = [1,2,3,4,5,5,6]
>>> type(1)
<class 'int'>
>>> type(l)
<class 'list'>
>>> id(l)
1519553145408
>>> 1.append(12)
SyntaxError: invalid decimal literal
>>> l.append(12)
>>> 1
1
>>> 
>>> 1
1
>>> []
[]
>>> l.append(12)
>>> l
[1, 2, 3, 4, 5, 5, 6, 12, 12]
>>> id(l)
1519553145408
>>> 1=[1,12.3,]
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> l
[1, 2, 3, 4, 5, 5, 6, 12, 12]
>>> l=[1,12.3,'str',[1,23]]
>>> l
[1, 12.3, 'str', [1, 23]]
>>> type(1)
<class 'int'>
>>> type(l)
<class 'list'>
>>> t=(1,2,3,45)
>>> type(t)
<class 'tuple'>
>>> t
(1, 2, 3, 45)
