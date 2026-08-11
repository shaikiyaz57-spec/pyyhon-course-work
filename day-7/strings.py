Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

s='     Hello      World      '
s
'     Hello      World      '
s.lstrip()
'Hello      World      '
s.rstrip()
'     Hello      World'
s.strip()
'Hello      World'
s.replace('','')
'     Hello      World      '
s.replace(' ','')
'HelloWorld'
s.replace('',' ')
'           H e l l o             W o r l d             '
s='python-java-flask-mysql'
s.spilt('_')
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    s.spilt('_')
AttributeError: 'str' object has no attribute 'spilt'. Did you mean: 'split'?
s
'python-java-flask-mysql'
s.split('_')
['python-java-flask-mysql']
s.split('_',2)
['python-java-flask-mysql']
s.split('_,2')
['python-java-flask-mysql']
l='''python'''
l='''python
java
mysql
flask
'''
l
'python\njava\nmysql\nflask\n'
l.splitlines()
['python', 'java', 'mysql', 'flask']
c=('python',java',mysql','flask')
SyntaxError: invalid syntax
c=('python', 'java', 'mysql', 'flask')
c.
SyntaxError: invalid syntax
c
('python', 'java', 'mysql', 'flask')
''join
SyntaxError: invalid syntax
''.join
<built-in method join of str object at 0x00007FF9FE31C6C0>
,,.join(c)
SyntaxError: invalid syntax
>>> ' '.join(c)
'python java mysql flask'
>>> '@'.join(c)
'python@java@mysql@flask'
>>> '-'.join(('1','2','3'))
'1-2-3'
>>> a='string.py'
>>> a.partition('.')
('string', '.', 'py')
>>> a='string.py. java.png'
>>> a
'string.py. java.png'
>>> a.partition('-')
('string.py. java.png', '', '')
>>> a='string.pg'
>>> a.startswitch('str')
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    a.startswitch('str')
AttributeError: 'str' object has no attribute 'startswitch'. Did you mean: 'startswith'?
>>> a.startswith('str')
True
>>> 
>>> a.startswith('list')
False
>>> a.startswith('.py')
False
>>> a.startswith('.png')
False
>>> a.endswith('.py')
False
>>> 'pythnv.13'.islower()
True
>>> 'PYTHON23456789*/*&^%$#@'.isupper()
True
>>> 'serdtfygunjkl'.isalnum()
True
>>> '       '.isspace()
True
>>> 'HLO WORD'.istitle()
False
>>> '2134567'.isdecimal()
True
>>> 'ERTYGVBGH5467'.isdecimal()
False
