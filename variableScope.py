# variable scope type
# 1. Built-in scope
# 2. Enclosing scope
# 3. Local scope
# 4. Global Scope

#local scope
def function():
    local_varible = 10
    print(local_varible)

function()

#global scope

print("******Global Scope******")

acc = 10
global data
data =324
data =324

def globalFunction():
    acc =234
    print(f"acc value {acc}")
    global variable
    variable = 11
    print(f"variable value: {variable}")
    data =23
    print(f"data value: {data}")

print(acc)
print(f"acc value outside {acc}")
# print(variable) # this will give error because globalFunction is not called yet
globalFunction()
print(f"acc value after global function called: {acc}")
print(variable)
print(data)

# Enclosing scope
print("*********Enclosing scope******")

def outerFunction():
    x =10
    print(f"x value in outer function {x}")
    def innerFunction():
        nonlocal x
        x+=5
        print(f"x value inner outer function {x}")
    innerFunction()
    print(f"x value outer function {x}")


outerFunction()

def outer():
    y =23
    def inner():
        print(f"y value in outer function {y}")
    inner()

outer()
