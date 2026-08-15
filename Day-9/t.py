Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict
#mutable order hetro dynamic unidu
d={}
d
{}
type(d)
<class 'dict'>
d={1:4,2:8,3:13}
d
{1: 4, 2: 8, 3: 13}
d={}
d[1]
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    d[1]
KeyError: 1
d[1]=1
d[12.3]+1
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    d[12.3]+1
KeyError: 12.3
d[12.3]=1
d['str']=1
d[(1,2,3)]=1
d[2+3j]=1
d[true]=1
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    d[true]=1
NameError: name 'true' is not defined. Did you mean: 'True'?
d[True]=1
d[[1,2,3]]=1
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    d[[1,2,3]]=1
TypeError: unhashable type: 'list'
d[{1,2,3}]=1
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    d[{1,2,3}]=1
TypeError: unhashable type: 'set'
d
{1: 1, 12.3: 1, 'str': 1, (1, 2, 3): 1, (2+3j): 1}
d[false]=1
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    d[false]=1
NameError: name 'false' is not defined. Did you mean: 'False'?
d[False]=1
d
{1: 1, 12.3: 1, 'str': 1, (1, 2, 3): 1, (2+3j): 1, False: 1}
d[1]=1
d[2]=12.3
d[3]='str'
d[2]=12.3
d[4]=2+3j
d[5]=True
d[6]=[1,2,3]
d[7]=(1,2,3)
d[8]={1,2,3}
d[9]=frozenset({1,2,3})
d[10]={1:1,2:2}
d[11]=none
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    d[11]=none
NameError: name 'none' is not defined. Did you mean: 'None'?
d[11]=None
d
{1: 1, 12.3: 1, 'str': 1, (1, 2, 3): 1, (2+3j): 1, False: 1, 2: 12.3, 3: 'str', 4: (2+3j), 5: True, 6: [1, 2, 3], 7: (1, 2, 3), 8: {1, 2, 3}, 9: frozenset({1, 2, 3}), 10: {1: 1, 2: 2}, 11: None}
d={}
d[1]=2
d
{1: 2}
d[1]=3
d
{1: 3}
#dict operations
data={'name':'ayaz','course','pfs','batch':65}
SyntaxError: ':' expected after dictionary key
data={'name':'ayaz','course':'pfs','batch':65}
data
{'name': 'ayaz', 'course': 'pfs', 'batch': 65}
data['name']
'ayaz'
data['pfs']
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    data['pfs']
KeyError: 'pfs'
dara
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    dara
NameError: name 'dara' is not defined. Did you mean: 'data'?
data
{'name': 'ayaz', 'course': 'pfs', 'batch': 65}
'ayaz' in data
False
'name' in data
True
'course' in data
True
data.get('name')
'ayaz'
data.get('batch')
65
data.get('age')
data.get('batch','key is not present')
65
data
{'name': 'ayaz', 'course': 'pfs', 'batch': 65}
data[age]=21
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    data[age]=21
NameError: name 'age' is not defined
data['age']=21
data
{'name': 'ayaz', 'course': 'pfs', 'batch': 65, 'age': 21}
>>> data['phnno']=9133257482
>>> data
{'name': 'ayaz', 'course': 'pfs', 'batch': 65, 'age': 21, 'phnno': 9133257482}
>>> data.update('{email':'ayaz57@gmail.com','py':2026})
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
>>> data.update({email':'ayaz57@gmail.com','py':2026})
...              
SyntaxError: unterminated string literal (detected at line 1)
>>> data.update({'email':'ayaz57@gmail.com','py':2026})
...              
>>> data
...              
{'name': 'ayaz', 'course': 'pfs', 'batch': 65, 'age': 21, 'phnno': 9133257482, 'email': 'ayaz57@gmail.com', 'py': 2026}
>>> data.pop('course')
...              
'pfs'
>>> data.pop('email')
...              
'ayaz57@gmail.com'
>>> id(data)
...              
2805261440320
>>> data.popitem()
...              
('py', 2026)
>>> data
...              
{'name': 'ayaz', 'batch': 65, 'age': 21, 'phnno': 9133257482}
>>> data.popitem()
...              
('phnno', 9133257482)
>>> data.clera()
...              
Traceback (most recent call last):
  File "<pyshell#73>", line 1, in <module>
    data.clera()
AttributeError: 'dict' object has no attribute 'clera'. Did you mean: 'clear'?
>>> data.clear()
...              
>>> data
...              
{}
>>> data{'name': 'ayaz', 'batch': 65, 'age': 21, 'phnno': 9133257482}
...              
SyntaxError: invalid syntax
