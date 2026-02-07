try:
    num1,num2=eval(input("Enter two numbers, seperated by a comma: "))
    result=num1/num2
    print("Result is:",result)
except ZeroDivisionError:
    print("division by zero is a error")
except SyntaxError:
    print("you did not enter a comma, and you should enter the two numbers like this: a,b")
except:
    print("wrong input")
finally:
    print("this will execute no matter what")