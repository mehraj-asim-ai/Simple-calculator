num1=int(input("number 1 print karo"))
num2=int(input("num2 print karo"))
operation=(input("koi bhi operation choose karo(*,+,-,/)"))
if operation=="+":
	print("then we will get:",num1+num2)
elif operation=="-":
	print("we will get:",num1-num2)
elif operation=="/":
	print("we will get:",num1/num2)
elif operation=="*":
	print("we will get:",num1*num2)
else:
	print("wrong operation")