n = int(input("Enter the number whose sum you want"))
sum = 0
for i in range(n+1):
    sum = sum + i
print(sum)
print("reverse order")
for i in range(n,0,-1):
    print(i)
print("different forms of for loop")
for i in range(5,17,2):
    print(i)
string = input("Enter any word")
string2 = ''
print("Strings in reverse order")
for i in string:
    string2 = i+string2
print("reverse string = ",string2)
print("unreversed string = ",string)