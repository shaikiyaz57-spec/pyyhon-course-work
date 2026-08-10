Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# how to declare str
s="codegnan"
s
'codegnan'
type(s)
<class 'str'>
s=''
s
''
a='python'
b='programming'
a+b
'pythonprogramming'
fname='ayaz'
lname='shaik'
fname+lname
'ayazshaik'
a
'python'
a*10
'pythonpythonpythonpythonpythonpythonpythonpythonpythonpython'
'*'*20
'********************'
'-codegnan-'*10
'-codegnan--codegnan--codegnan--codegnan--codegnan--codegnan--codegnan--codegnan--codegnan--codegnan-'
name='ayaz fayaz srinuvasbacha nihal nithin'
name
'ayaz fayaz srinuvasbacha nihal nithin'
s(2)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    s(2)
TypeError: 'str' object is not callable
name[::]
'ayaz fayaz srinuvasbacha nihal nithin'
name[:3]
'aya'
name[:4]
'ayaz'
name[4:10]
' fayaz'
name[10:23]
' srinuvasbach'
name[;23]
SyntaxError: invalid syntax

name[:23]
'ayaz fayaz srinuvasbach'
name[:28]
'ayaz fayaz srinuvasbacha nih'
name[:31]
'ayaz fayaz srinuvasbacha nihal '
name[:-4]
'ayaz fayaz srinuvasbacha nihal ni'
name[ : ]
'ayaz fayaz srinuvasbacha nihal nithin'
name[1:-28]
'yaz faya'
name
'ayaz fayaz srinuvasbacha nihal nithin'
ayaz in name
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    ayaz in name
NameError: name 'ayaz' is not defined
'ayaz in name'
'ayaz in name'
'ayaz'in name
True
'fayaz' is not name
True
'fayaz' in name
True
name
'ayaz fayaz srinuvasbacha nihal nithin'
'fayaz' not in name
False
'nithin'not in name
False
name
'ayaz fayaz srinuvasbacha nihal nithin'
len(name)
37
ord('a')
97
ord('g')
103
ord('n')
110
ord('v')
118
ord(118)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    ord(118)
TypeError: ord() expected string of length 1, but int found
chr(118)
'v'
chr(10)
'\n'
sorted(name)
[' ', ' ', ' ', ' ', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'b', 'c', 'f', 'h', 'h', 'h', 'i', 'i', 'i', 'i', 'l', 'n', 'n', 'n', 'n', 'r', 's', 's', 't', 'u', 'v', 'y', 'y', 'z', 'z']
max(name)
'z'
min()
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    min()
TypeError: min expected at least 1 argument, got 0
min(name)
' '
s='good moring india'
s.upper
<built-in method upper of str object at 0x00000295A2A9FF70>
s.upper()
'GOOD MORING INDIA'
s.lower()
'good moring india'
s.swapcase()
'GOOD MORING INDIA'
s.capitalize()
'Good moring india'
s.title()
'Good Moring India'
"GAGAGhygGYFgH".casefold
<built-in method casefold of str object at 0x00000295A2AAC630>
"GAGAGhygGYFgH".casefold()
'gagaghyggyfgh'
s
'good moring india'
s.center(100,'=')
'=========================================good moring india=========================================='
s.center(20'+')
SyntaxError: invalid syntax. Perhaps you forgot a comma?
s.center(20,'+')
'+good moring india++'
s.center(50,'*')
'****************good moring india*****************'
s.ljust(20,'&')
'good moring india&&&'
s.ljust(100,'*')
'good moring india***********************************************************************************'
s.rjust(100'*')
SyntaxError: invalid syntax. Perhaps you forgot a comma?
s.rjust(100,'*')
'***********************************************************************************good moring india'
s
'good moring india'
s.find('g')
0
s.find('o')
1
s.find('d')
3
s.lfind(d)
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    s.lfind(d)
AttributeError: 'str' object has no attribute 'lfind'. Did you mean: 'find'?
s.lfind('d')
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    s.lfind('d')
AttributeError: 'str' object has no attribute 'lfind'. Did you mean: 'find'?
s.find('n')
9
s.rfind('n')
13
s.rfind('i')
15
s.count('i')
3
s.index('i')
8
s.index('z')
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    s.index('z')
ValueError: substring not found
>>> s
'good moring india'
>>> s.replace('india''ayaz')
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    s.replace('india''ayaz')
TypeError: replace() takes at least 2 positional arguments (1 given)
>>> s.replace('india','ayaz')
'good moring ayaz'
>>> s
'good moring india'
>>> s.replace('i','7')
'good mor7ng 7nd7a'
>>> s.marketrans('aeiou','#$%^&&')
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    s.marketrans('aeiou','#$%^&&')
AttributeError: 'str' object has no attribute 'marketrans'. Did you mean: 'maketrans'?
>>> s.marketrans('aeiou','#$%*')
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    s.marketrans('aeiou','#$%*')
AttributeError: 'str' object has no attribute 'marketrans'. Did you mean: 'maketrans'?
>>> s.marketrans('gmon','#$%&')
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    s.marketrans('gmon','#$%&')
AttributeError: 'str' object has no attribute 'marketrans'. Did you mean: 'maketrans'?
>>> text='hello'.
SyntaxError: invalid syntax
>>> text=hello
Traceback (most recent call last):
  File "<pyshell#93>", line 1, in <module>
    text=hello
NameError: name 'hello' is not defined. Did you mean: 'help'?
>>> s
'good moring india'
>>> text='hello'
>>> text.encode
<built-in method encode of str object at 0x00000295A07D06F0>
>>> text.encode()
b'hello'
>>> b'hello'.decode()
'hello'
