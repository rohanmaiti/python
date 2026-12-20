""""
Decorator is a funciotn / pipeline form which the caller function must go thourgh
"""
# example --- there are many user only logged in users can run the logout, check_balance, withdrawl etc function.

def check_login(func):
    def wrapper(*args, **keywords):
        if (args[0].is_loggedin):
            return func(*args, **keywords);
        else:
            print("Not loggedin, please login to continue");
    return wrapper;




class User:
    is_loggedin: bool;
    name: str;

    def __init__(self, name):
        self.is_loggedin = False;
        self.name = name;

    def make_user_login(self):
        self.is_loggedin = True;

    @check_login
    def logout(self):
        self.is_loggedin = False;
        print(f"user {self.name} logged out");

    @check_login
    def check_balance(self):
        print("checking balance");

    @check_login
    def withdrawl(self, rupees=0):
        if rupees == 0:
            print("Enter valid amout before precceding")
            return;
        print(f"cash withdrawling rupees: {rupees}");

user1 = User("Rohan");
user2 = User("Rahul");

user1.make_user_login();
user2.logout();
user2.check_balance();
user2.withdrawl();
user1.withdrawl(100);











# write a decorator that measure the time a function takes to execute
import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} is rans in {end-start} time")
        return result
    return wrapper

def dummy_function(n):
    time.sleep(n)
    return "this is dummy function result"

wrapper = timer(dummy_function)
print(wrapper(2))


#* above is how you will call a function inside a function without a decorator #
# * now see how we can do the same with decorator -->

@timer
def dummy_function2(n):
    time.sleep(n)
    return "this is dummy funciton-2 result"

dummy_function2(2)
# so understood one thing that what above syntax is doing
"""
You are NOT calling cache() every time you call dummy_function2.
You're calling it once at definition time, and it returns the wrapper
"""
