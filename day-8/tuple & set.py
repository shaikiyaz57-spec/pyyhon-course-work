Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
>>> t=()
>>> t=tuple()
>>> t=(1,2,3)
>>> t
(1, 2, 3)
>>> t=(1)
>>> t
1
>>> t=(1,)
>>> t
(1,)
>>> t=(1,1,1,1)
>>> t
(1, 1, 1, 1)
>>> t=(1,23.4,"str",[1,23],(1,2,3),{1,2,3},{1:1,2:2},true)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    t=(1,23.4,"str",[1,23],(1,2,3),{1,2,3},{1:1,2:2},true)
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> t= (1,23.4,"str",[1,23],(1,2,3),{1,2,3},{1:1,2:2},true)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    t= (1,23.4,"str",[1,23],(1,2,3),{1,2,3},{1:1,2:2},true)
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> t=(1,23.4,"str",[1,23],(1,2,3),{1,2,3},{1:1,2:2},True)
>>> T
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    T
NameError: name 'T' is not defined. Did you mean: 't'?
>>> t
(1, 23.4, 'str', [1, 23], (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, True)
>>> type(t)
<class 'tuple'>
>>> t
(1, 23.4, 'str', [1, 23], (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, True)
>>> (1,2,3)+(4,5,6)
(1, 2, 3, 4, 5, 6)
>>> (1,2,3)*4
(1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3)
>>> t
(1, 23.4, 'str', [1, 23], (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, True)
>>> t[1]
23.4
t[-1]
True
t[]-
SyntaxError: invalid syntax
t(-3)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    t(-3)
TypeError: 'tuple' object is not callable
t[-3]
{1, 2, 3}
t[-1]
True
t[-3]
{1, 2, 3}

t[2]
'str'
t[3:7]
([1, 23], (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2})
t[::-1]
(True, {1: 1, 2: 2}, {1, 2, 3}, (1, 2, 3), [1, 23], 'str', 23.4, 1)
t[:3]
(1, 23.4, 'str')
t[-1:-3:-1]
(True, {1: 1, 2: 2})
t
(1, 23.4, 'str', [1, 23], (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, True)
23.4 in t
True
str in t
False
'str' in true
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    'str' in true
NameError: name 'true' is not defined. Did you mean: 'True'?
'str' in t
True
TRUE in t
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    TRUE in t
NameError: name 'TRUE' is not defined. Did you mean: 'True'?
True in t
True
False in t
False
False not in t
True
t=(12,789,32,13,76,32,453,123,7898,1321,32)
t
(12, 789, 32, 13, 76, 32, 453, 123, 7898, 1321, 32)
sorted(t)
[12, 13, 32, 32, 32, 76, 123, 453, 789, 1321, 7898]
max(t)
7898
min(t)
12
len(t)
11
t
(12, 789, 32, 13, 76, 32, 453, 123, 7898, 1321, 32)
t.index()
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    t.index()
TypeError: index expected at least 1 argument, got 0
2
t.index(32)
2
t.count(32)
3
t[2]
32
t
(12, 789, 32, 13, 76, 32, 453, 123, 7898, 1321, 32)
lent(t)
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    lent(t)
NameError: name 'lent' is not defined. Did you mean: 'len'?
len(t)
11
t
(12, 789, 32, 13, 76, 32, 453, 123, 7898, 1321, 32)
t.index(32)
2
all((1,2,3))
True
all((0,1,2))
False
any((1,2,3,00,0))
True
all((1,2,3,0,3))
False
t=1,2,3
t
(1, 2, 3)
a,b,c=t
a
1
b
2
c
3
t=(1,2,3,4,[1,2,3],5)
t
(1, 2, 3, 4, [1, 2, 3], 5)
t(1,2,34,4)
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    t(1,2,34,4)
TypeError: 'tuple' object is not callable
t
(1, 2, 3, 4, [1, 2, 3], 5)
t=(1,2,34,4)
sum(t)
41
# mu unor uni dyn he
s{}
SyntaxError: invalid syntax
s={}
type(s)
<class 'dict'>
s=set()
type(s)
<class 'set'>
s={1,2,3,4,5,6,134124,2345234,321,234}
s
{1, 2, 3, 4, 5, 6, 321, 234, 134124, 2345234}
s{1,1,1,1,}
SyntaxError: invalid syntax
s={1,1,1,1}
s
{1}
s=set()
s.add(1)
s.add(12.3)
s.add(12.3)
s.add("str")
s.add([1,2,3])
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    s.add([1,2,3])
TypeError: unhashable type: 'list'
s.add((1,3,4))
s.add((1,2,3))
s.add((false))
Traceback (most recent call last):
  File "<pyshell#93>", line 1, in <module>
    s.add((false))
NameError: name 'false' is not defined. Did you mean: 'False'?
s.add(false)
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    s.add(false)
NameError: name 'false' is not defined. Did you mean: 'False'?
s.add(False)
s
{False, 1, 'str', (1, 2, 3), 12.3, (1, 3, 4)}
s
{False, 1, 'str', (1, 2, 3), 12.3, (1, 3, 4)}
{1,23}+{12,4}
Traceback (most recent call last):
  File "<pyshell#98>", line 1, in <module>
    {1,23}+{12,4}
TypeError: unsupported operand type(s) for +: 'set' and 'set'
s
{False, 1, 'str', (1, 2, 3), 12.3, (1, 3, 4)}
s[0]
Traceback (most recent call last):
  File "<pyshell#100>", line 1, in <module>
    s[0]
TypeError: 'set' object is not subscriptable
s=[0]
s[;;1]
SyntaxError: invalid syntax
s[::1]
[0]
a={1,2,3,4,5}
b=[3,4,5,6,7}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
a
{1, 2, 3, 4, 5}
b={3,4,5,6,7,8}
b
{3, 4, 5, 6, 7, 8}
2 in a
True
10 not in a
True
a|b
{1, 2, 3, 4, 5, 6, 7, 8}
a&b
{3, 4, 5}
a{-b}
SyntaxError: invalid syntax
a-b
{1, 2}
b-a
{8, 6, 7}
a^b
{1, 2, 6, 7, 8}
a
{1, 2, 3, 4, 5}
#{1}{1,2}{1,2,3,5},{1,2,3,4,5},{4,5}{4,5,6}
a
{1, 2, 3, 4, 5}
{1,2,3,4,5}
{1, 2, 3, 4, 5}
a
{1, 2, 3, 4, 5}
{1}<=a
True
{1,2,3}<=a
True
{1,7,8,9}<=a
False
a>={1,2}
True
a>={15,6}
False
m={1,2,3}
n={4,5,6}
n.isdisjoint(m)
True
a.isdisjoint(b)
False
a
{1, 2, 3, 4, 5}
a={12,13,1,4,5}
a
{1, 4, 5, 12, 13}
sortrd(a)
Traceback (most recent call last):
  File "<pyshell#134>", line 1, in <module>
    sortrd(a)
NameError: name 'sortrd' is not defined. Did you mean: 'sorted'?
sorted(a)
[1, 4, 5, 12, 13]
max(a)
13
mim(a)
Traceback (most recent call last):
  File "<pyshell#137>", line 1, in <module>
    mim(a)
NameError: name 'mim' is not defined. Did you mean: 'min'?
min (a)
1
len (a.
     len(a)
     a
     
SyntaxError: '(' was never closed
a
     
{1, 4, 5, 12, 13}
len(a)
     
5
a. index(a)
     
Traceback (most recent call last):
  File "<pyshell#144>", line 1, in <module>
    a. index(a)
AttributeError: 'set' object has no attribute 'index'
a.count(a)
     
Traceback (most recent call last):
  File "<pyshell#145>", line 1, in <module>
    a.count(a)
AttributeError: 'set' object has no attribute 'count'
all({1,1,23,43,13,1}).
     
SyntaxError: invalid syntax
all({1,1,23,43,13,1})
     
True
any({0,'',(),true})
     
Traceback (most recent call last):
  File "<pyshell#148>", line 1, in <module>
    any({0,'',(),true})
NameError: name 'true' is not defined. Did you mean: 'True'?
any({0,'',(),True})
     
True
sum(a)
     
35
a
     
{1, 4, 5, 12, 13}
a={1,2,3}
     
b=a
     
b.add(4)
     
a
     
{1, 2, 3, 4}
b
     
{1, 2, 3, 4}
c=a.copu()
     
Traceback (most recent call last):
  File "<pyshell#157>", line 1, in <module>
    c=a.copu()
AttributeError: 'set' object has no attribute 'copu'. Did you mean: 'copy'?
c=a.copy()
     
c
     
{1, 2, 3, 4}
c.add(5)
     
c
     
{1, 2, 3, 4, 5}
a.add(5)
     
a
     
{1, 2, 3, 4, 5}
a.add(100)
     
a
     
{1, 2, 3, 4, 5, 100}
a.add(40)
     
a
     
{1, 2, 3, 4, 5, 100, 40}
a.add()101
     
SyntaxError: invalid syntax
a.add(101)
     
a
     
{1, 2, 3, 4, 5, 100, 101, 40}
a.add(10,20,30,40)
     
Traceback (most recent call last):
  File "<pyshell#171>", line 1, in <module>
    a.add(10,20,30,40)
TypeError: set.add() takes exactly one argument (4 given)
a.update({10,20,30,40})
     
a
     
{1, 2, 3, 4, 5, 100, 101, 40, 10, 20, 30}
a
     
{1, 2, 3, 4, 5, 100, 101, 40, 10, 20, 30}
a.pop()
     
1
a.pop()
     
2
a
     
{3, 4, 5, 100, 101, 40, 10, 20, 30}
a.pop()
     
3
a.pop()
     
4
a
     
{5, 100, 101, 40, 10, 20, 30}
a.remove(101)
     
a
     
{5, 100, 40, 10, 20, 30}
a.remove(101)
     
Traceback (most recent call last):
  File "<pyshell#183>", line 1, in <module>
    a.remove(101)
KeyError: 101
a
     
{5, 100, 40, 10, 20, 30}
a
     
{5, 100, 40, 10, 20, 30}
a.discard(100)
     
a.dicard(30)
     
Traceback (most recent call last):
  File "<pyshell#187>", line 1, in <module>
    a.dicard(30)
AttributeError: 'set' object has no attribute 'dicard'. Did you mean: 'discard'?
a.discard(30)
     
a
     
{5, 40, 10, 20}
a.discarad(30)
     
Traceback (most recent call last):
  File "<pyshell#190>", line 1, in <module>
    a.discarad(30)
AttributeError: 'set' object has no attribute 'discarad'. Did you mean: 'discard'?
a.discard(10)
     
a
     
{5, 40, 20}
a.clear()
     
a
     
set()
a=frozent({1,2,3,4})
     
Traceback (most recent call last):
  File "<pyshell#195>", line 1, in <module>
    a=frozent({1,2,3,4})
NameError: name 'frozent' is not defined. Did you mean: 'frozenset'?
a
     
set()
a.frozenset({1,2,3,4})
     
Traceback (most recent call last):
  File "<pyshell#197>", line 1, in <module>
    a.frozenset({1,2,3,4})
AttributeError: 'set' object has no attribute 'frozenset'
a
     
set()
a=frozenset({1,2,3,4})
     
a
     
frozenset({1, 2, 3, 4})
