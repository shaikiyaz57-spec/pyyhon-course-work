Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
l = []
l = list()
type(1)
<class 'int'>
l=[1,12.3,"str",True,[1,2,3],(1,2,3),{1,2,3},{1:1},3+8j]
l
[1, 12.3, 'str', True, [1, 2, 3], (1, 2, 3), {1, 2, 3}, {1: 1}, (3+8j)]
a=[1,2,3]
b=[4,5,6]
a+b
[1, 2, 3, 4, 5, 6]
a-b
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a-b
TypeError: unsupported operand type(s) for -: 'list' and 'list'
a
[1, 2, 3]
b
[4, 5, 6]
a+b
[1, 2, 3, 4, 5, 6]
a*b
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a*b
TypeError: can't multiply sequence by non-int of type 'list'
a*3
[1, 2, 3, 1, 2, 3, 1, 2, 3]
a=[567,96,36,74,564,256]
a
[567, 96, 36, 74, 564, 256]
a[1]
96
a[5]
256
a[-1]
256
a[:1]
[567]
a[:4]
[567, 96, 36, 74]
a[2:a]
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a[2:a]
TypeError: slice indices must be integers or None or have an __index__ method
a[2:4]
[36, 74]
a[::]
[567, 96, 36, 74, 564, 256]
a[::2]
[567, 36, 564]
a[::-1]
[256, 564, 74, 36, 96, 567]
76 in a
False
963 is in a
SyntaxError: invalid syntax
963 in a
False
963 not in a
True
len(a)
6
>>> a
[567, 96, 36, 74, 564, 256]
>>> max(a)
567
>>> min(a)
36
>>> sorted(a)
[36, 74, 96, 256, 564, 567]
>>> a
[567, 96, 36, 74, 564, 256]
>>> id(a)
2912590052608
>>> a(0)
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    a(0)
TypeError: 'list' object is not callable
>>> a(o)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a(o)
NameError: name 'o' is not defined
>>> a[0]
567
>>> a[0]=56
>>> a
[56, 96, 36, 74, 564, 256]
>>> a.insert(1,66)
>>> a
[56, 66, 96, 36, 74, 564, 256]
>>> a.extand([1,2,3,4])
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    a.extand([1,2,3,4])
AttributeError: 'list' object has no attribute 'extand'. Did you mean: 'extend'?
>>> a
[56, 66, 96, 36, 74, 564, 256]
>>> id(a)
2912590052608
