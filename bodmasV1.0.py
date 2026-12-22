import re
power=["^","÷","×","+","-"]
num=[]
op=[]
#calculation for expression
def calc(a,b,o):
    match o:
        case "^":
            return a**b
        case "÷":
            return a/b
        case "×":
            return a*b
        case "+":
            return a+b
        case "-":
            return a-b
        case _:
            return "Error"
#analyzing the expression
def scan(val):
    i=0
    while i<len(op) and len(op)>0:
        if val in op[i]:
            b=num.pop(i+1)
            a=num.pop(i)
            op.pop(i)
            res=calc(a,b,val)
            num.insert(i,res)
        else:
            i+=1
    i=0
#split the expression
def separate(value):
    exe=re.findall(r"(?:(?<=^)|(?<=[+\-×÷^]))-\d+(?:\.\d+)?|\d+(?:\.\d+)?|[+\-×÷^]",value)
    for i in range(len(exe)):
        if exe[i].isdigit() or "." in exe[i] or (len(exe[i])>1 and "-" in exe[i]):
            num.append(float(exe[i]))
        else:
            op.append(exe[i])
while True:
    try:
        value=input("Enter expression:").lower().strip()
        if value=="stop":
            break
        else:
            separate(value)
            for i in range(len(power)):
                if power[i] in op:
                    scan(power[i])
            print("Result:",num[0])  
            num.clear()
            op.clear()
    except IndexError:
        num.clear()
        op.clear()
        print("Error")
    except ZeroDivisionError:
        num.clear()
        op.clear()
        print("can't Divide zero")
