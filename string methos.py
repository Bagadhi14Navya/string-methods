Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="navya"
len(a)
5
b=""
len(b)
0
c=" "
len(c)
1
a="hello world"
len(a)
11
#count()
a="twinkle twinkle little star"
a.count(twinkle)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.count(twinkle)
NameError: name 'twinkle' is not defined
a.count("twinkle")
2
a.count("t")
5
a.count("e")
3
a.count(" ")
3
#find a string
a="navya"
a.find("n")
0
a.find("a")
1
a.find("y")
3
#escape sequences
#\n -new space
#t -tab space
a="name:navya\nmobileno:112343545\temailid:navya@gmail.com\ncity:eedupugallu"
print(a)
name:navya
mobileno:112343545	emailid:navya@gmail.com
city:eedupugallu
#replace
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
b="wait wait"
b.replace("wait","work",1)
'work wait'
#upper()
a="hello"
a.upper()
'HELLO'
a="HEY"
a.lower()
'hey'
c="capitalize"
c.capitalize()
'Capitalize'
d="i am a student"
d.title()
'I Am A Student'
#lower()
#capitalize()
#title()

#isupper()
a="python"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True
a.startswith("p")
True
a.endswith("n")
True
a=234
a.isdigit()
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    a.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
a="234"
a.isdigit()
True
x="python course"
x.isalpha()
False
#isalnum()
#nums+alphabets
a="navya13"
a.isalnum()
True
a="12"
a.isalnum()
True


#strip()
#lstrip()  , rstrip()
a="    navya   "
a.strip()
'navya'
a.lstrip()
'navya   '
a.rstip()
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    a.rstip()
AttributeError: 'str' object has no attribute 'rstip'. Did you mean: 'rstrip'?
a.rstrip()
'    navya'


#split() -
a="python java c "
a.split()
['python', 'java', 'c']

#join()
a="html","css","js"
"".join(a)
'htmlcssjs'
" ".join(a)
'html css js'
" k".join(a)
'html kcss kjs'

#concatenation()
fname="navya"
lname="b"
print(fname+lname)
navyab
print(fname+" "+lname)
navya b
print((fname+" "+lname).title())
Navya B

#formatting strings
name="navya"
print("my name is ",name)
my name is  navya
city="vja"
>>> print("my city is",city)
my city is vja
>>> 
>>> 
>>> a="motu"
>>> b="patlu"
>>> print("hello {} {}".format(a,b))
hello motu patlu
>>> print("hello {} hello{}".format(a,b))
hello motu hellopatlu
>>> print("hello {} hello {}".format(a,b))
hello motu hello patlu
>>> print("hello {}\n hello {}".format(a,b))
hello motu
 hello patlu
>>> print("hello {}\nhello {}".format(a,b))
hello motu
hello patlu
>>> 
>>> a="chota"
>>> b="bheem"
>>> print(f"hello {a} {b}")
hello chota bheem
>>> print("hello {a} {b}")
hello {a} {b}
>>> print(f"hello {a} hello {b}")
hello chota hello bheem
>>> #above fstring()
>>> 
>>> a=2
>>> b=3
>>> print(a*b)
6
>>> c=a*b
>>> c
6
>>> print("product is {}".format(c))
product is 6
>>> print("product is {c}")
product is {c}
>>> print(f"product is {c}")
product is 6
>>> print("product is {}".format(a*b))
product is 6
>>> print(f"product is {a*b}")
product is 6
