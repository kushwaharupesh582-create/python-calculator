def calculator(x,y,cal):                # function with oproper arguments passed 
    if cal=='+':                           # addition logic        
        return x+y
    elif cal=='-':                         # substraction logic
       return x-y
    elif cal=='*':                         # multiplication logic
        return x*y
    elif cal=='/':                         # devision logic with proper 0 devision error handling
        if y!=o:
            return x/y 
        else:
            print("division by zero mistake:")      
    elif cal=='%':                         # modulus operator
        return x%y
    elif cal=='//':                        # floor devision logic return remainder
        return x//y
    elif cal=='**':                        # exponentiation returns power
        return x**y
    else:
        print("invalid operation")     

    print("thank you for using the calculator")

caller='yes'          # caller function with intially yes so that if user has came 1st time will always use calculator 
while caller == 'yes':
    x = int(input("enter the value of x:"))                               # variables which i used to calculate
    y = int(input("enter the value of y:"))                               # variables which i used to calculate
    cal = input("enter the operation which has to be performed :, +, -, *, ** ,%, /, // : ")   # operations i used
    result= calculator ( x, y, cal )                                      # function i used to calculate the problem
    print("your result is", result)                                       # result printed by this line

    caller = (input("do you still want to use the calculator;(yes or no)")).lower # if you ant to do someother calclaion say yes
else:
    print("thank you for visiting")   
