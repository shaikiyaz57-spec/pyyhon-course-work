Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#pyrthon operators
'''
1.arthimetic
'''''''''
'\n1.arthimetic\n'
a=10
b=5
a+b
15
a-b
5
a*b
50
a/b
2.0
a//b
2
a%2
0
9/2
4.5
9//2
4
10.2//2
5.0
a//2
5
a**3
1000
2**3
8
16**2
256
12%2
0
2.comparision operator
SyntaxError: invalid decimal literal
,,,,,
SyntaxError: invalid syntax
2.comparision operator
SyntaxError: invalid decimal literal
'''
2.comparision operator
,,,,,
a>B
'''
'\n2.comparision operator\n,,,,,\na>B\n'
a>b
True
a<=b
False
a>=b
True
a>=13
False
a==b
False
a!=b
True
,,,
SyntaxError: invalid syntax
'''
3.assignment  operator
,,,
a=20
a=a+20
a
'''
'\n3.assignment  operator\n,,,\na=20\na=a+20\na\n'
a=20
a=a+10
a
30
a=a+20
a
50
a-+10
40
a*=20
a
1000
a//=2
a
500
a/=2
a
250.0
a**=2
a
62500.0
,,,
SyntaxError: invalid syntax
'''
4.relation operator
,,,
email=true
password=false
email and password
'''
'\n4.relation operator\n,,,\nemail=true\npassword=false\nemail and password\n'
email=true
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    email=true
NameError: name 'true' is not defined. Did you mean: 'True'?
email = True
password = False
email and password
False
's' in 'aeiou'
False
's' not in aeiou
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    's' not in aeiou
NameError: name 'aeiou' is not defined
's' not in 'aeiou'
True
7%2==0 and 3%2==0
False
not 3%2==0
True
,,,
SyntaxError: invalid syntax
,,,,
SyntaxError: invalid syntax

'''
membership operator
'''
'\nmembership operator\n'
#str list tuble set dict
s= 'python programming'
'python'in s
True
'program' not in s
False
'program' in s
True
1=(1,2,3,4)
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
1=[1,2,3,4]
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
l=[1,2,3,4]
'2' is not i l
SyntaxError: invalid syntax
>>> '2' in l
False
>>> '2'not in l
True
>>> 2 in 1
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    2 in 1
TypeError: argument of type 'int' is not iterable
>>> 2 in l
True
>>> '''
... identical operator
... '''
'\nidentical operator\n'
>>> l=[1,2,3,4]
>>> m=[1,2,3,4]
>>> id(1)
140711653045160
>>> id(l)
2318113371072
>>> id(m)
2318113370688
>>> 1==m
False
>>> '''
... bitwise operator
... '''
'\nbitwise operator\n'
>>> 2&2
2
>>> 2|2
2
>>> 2^2
0
>>> 2~2
SyntaxError: invalid syntax
>>> 2<<2
8
>>> 2>>2
0
>>> ~22
-23
>>> ~36
-37
