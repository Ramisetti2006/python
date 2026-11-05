s1 = 'Python' 
s2 = "It's easy"
s3 = '''This is a 
multi-line string''' 
print(type(s1))      
print(s3) 

print("Hello\nWorld")         
print("Hello\tWorld")          
print("Hello \"World\"")      
print("C:\\Hello\\World")       
print(r"C:\Hello\World")

s4="Priya" 
print(s4[0],s4[-1]) 
print(len(s4))

a="Supriya"
b="Ramisetti"
print(a+" "+b)
print(a*3)
print("ya" in a)
print("d" not in a)
print("apple"<"banana")
print("S"<"z")
print(ord("A"), chr(89))
for ch in "xyz":
    print(ch, end="@")

s="Programming" 
print(s[0:4]) 
print(s[2:7]) 
print(s[:5])  
print(s[4:])  
print(s[-6:]) 
print(s[:-2])  
print(s[::3])  
print(s[1:5:2]) 
print(s[::-1])      
print(s[20:]) 


t = "SupriyaRamisetti" 
print(t.upper())
print(t.title())       
print(t.capitalize()) 
print("PyThOn".swapcase()) 
print("Python".lower())


print("Supriya".isalpha()) 
print("Supriya3".isalpha())
print("hello world".isalpha()) 
print("1234".isdigit())
print("xyz123".isalnum())
print("   ".isspace())
print("PYTHON".isupper())
print("python".islower()) 


s5= "  Hello, World  " 
print(s5.strip())
print(s5.lstrip())
print(s5.rstrip())

name = "Supriya" 
marks = 68
print(f"{name} scored {marks:.2f}")

str="Supriya"
if(str==str[-1]):
    print("Palindrom")
else:
    print("Not Palindrom")
