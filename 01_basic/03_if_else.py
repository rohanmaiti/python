""" Conditional Statement """
""" focus on the syntax """
# age = 22
# if(age >= 18 and age<21):
#     print("can drive"); #* indentaion-->(proper spacing)
#     print("can vote");
# elif(age>=21 and age<=35):
#     print("Eigible for marraige");
# else:
#     print("default");

# print("end of code");

""" Does python check type ? -- yes """
# num = 10
# if (num == "10"):  #* Yes, Python checks both value AND type when using ==. This is called strict equality.
#     print("10 True")
# else:
#     print("10 False")

# same if like c,c++,java : if one statements runs then will not run other

""" Nesting if else """
# age = 21
# if(age >= 18):
#     print("Above 18");
#     if(age < 25):
#         print("Under 25");
#     else:
#         print("Above 25");
# else:
#     print("Under 18");

""" Q.Check weather a number is odd or even """
# num = int(input("Enter a number: "));
# if(num%2 == 0):
#     print("Even number");
# else:
#     print("Odd number");

""" Q.Find Gretest of Three number """
# num1 = int(input("Enter num1: "));
# num2 = int(input("Enter num2: "));
# num3 = int(input("Enter num3: "));

# if(num1 > num2):
#     if(num1>num3):
#         print(num1);
#     else:
#         print(num3);
# elif(num2>num3):
#     print(num2);
# else:
#     print(num3);
