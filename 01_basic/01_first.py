"" "print some thing  """
# print("Hello Rohan");

""" print() by default enters into next line but if you don't want it then """
# print("Hello World!", end=" ")
# print("I will print on the same line.")

""" printing number """
# print(25)
# print(25+35)
# name="Rohan"
# print(f"Hi hello {name}")
# print("Hi hello", name);

""" variable """
# name = "Rohan"; # string
# age = 21; # number
# price = 15.23;
# print(name, age, price);
# print("my name is :",name);

""" can not have a uninitilised variable like this """
# fullname;  #* ERROR as not initialised
# #* make it initialise with None
# fullname = None;  #* in this case not error

# age2 = age; #* copying the value (deep copy for immutable types (int, float, str, bool))
# age = 23;
# print("printing age :", age);
# print("printing age2 :", age2);

""" checking type """
# print(type(age));
# print(type(price));
# print(type(name));

""" Datatype in python --> """
# #* 1. Immutable -- (can't modify once memory is allocated)
# #* Integer(int), Float(float), String(str) (can be writen inside "str",'str','''str'''), Boolean(True, Flase : note T and F are capital)(bool), None (None), Tuple
# #* 2. Mutable - list, dict, set
# x = True;
# a = None;
# print(type(x));
# print(type(a));
# c; #error as not defined
# print(c);
# print(type(c));


"""
multiline comment
"""

""" Operator """
""" Arithmetic Operator -- precidence same as java """
# () Parentheses — highest precedence; override the default order
# ** Exponentiation — right-to-left associativity (2 ** 3 **  2 = 512, not 64)
# *, /, //, % Multiplication, division, floor division, modulo — left to right
# +, - Addition and subtraction — left to right

# a = 5
# b = 2
# print(a+b);
# print(a-b);
# print(a*b);
# print(a/b); #* will give float value
# print(a%b);
# print(a**b); #* this is a^2

""" there is a operator called `is` """
# is checks whether two variables refer to the exact same object. == checks whether their values are equal.

""" logical operator (or, and, not) """
# print(not False);
# print(not (a>b));

# print(True and False)
# print((0 and 5)); #* if any number is 0 and the operator is and then it returns 0 | else returns the right side's number
# print(5 and 3); #* will return 3;
# print((5 or 0));
# print(4 or 3);  #* if both the numbers are not non-zero and the operator is or then retuns the left side's number
# print( 5 and 4 and 6 and 2);  #* will return the left most
# print((a == b) or (b > a));
# print ( a != b)

""" Bitwise operator """
# a, b = 5, 3      # Binary: 0101, 0011
# print(a & b)     # AND: 1 if both bits are 1       -> 1 (0001)
# print(a | b)     # OR: 1 if either bit is 1        -> 7 (0111)
# print(a ^ b)     # XOR: 1 if the bits differ       -> 6 (0110)
# print(~a)        # NOT: flips all bits (~a = -a-1) -> -6
# print(a << 1)    # Shift left by 1 bit             -> 10 (1010)
# print(a >> 1)    # Shift right by 1 bit            -> 2 (0010)

""" Type conversion """
# *1. Type conversion (automatic)
# *2. Type casting (manully)  --> SYNTAX: DataType(ele)
#* primitive DT => int(), float(), str(), bool()

# num1 = 10
# num2 = 20.2
# sum = num1 + num2 # this is type conversion (automatic)
# print(type(sum))

# a = "1.2";
# b = 5;
""" error -- can only concatinate string unlike js where string + anything = string """
# sum = a + b;
# print(sum);

# a = 1;
# b = "2.22";
# sum = a + float(b);
# print(sum);

# a = 1;
# b = "2.22";
# sum = a + int(float(b));
# print(sum);

# print(str(a));
# print(type(str(a)))

# print(bool(100))
# print(bool(-1))
# print(bool(0))

""" taking input """
# name = input("enter your name : "); #* take space also and all input are by default string
# print("your name is :",name);
# print(type(name)); #* all input value is bydefault string

""" taking int as a input """
# num1 = int(input("Enter 1st number : "));
# num2 = int(input("Enter 2nd numner : "));
# print("Sum of two number is ", num1+num2);

""" safe side to take input as number """
# num1 = float(input("Enter float num1 : "));
# num2 = float(input("Enter float num2 : "));
# print("Sum of two number is ", num1+num2);


""" question """
# take a input of a square and o/p the area
# side = float(input("enter side of a square: "));
# print("Area of square is ,",(side**2));

# #* question
# result = 10 / 3
# print(result) # 3.33333333

""" to decide precidence  """
# result = round(10/3 , 2)
# print(result)

""" to dicide max / min """
# print(max(100, 200));
# print(max([1,2,3,4,5]));

# print(min(100, 300));
# print(min([1,2,-3,4,5]));
