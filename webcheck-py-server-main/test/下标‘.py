
str = "123,456"
arr = ["123","456"]
index1 = str.index(arr[0])
print(index1)
print(str.index(arr[1]))
print(str.index(arr[1],index1))

print(str.index(arr[1] + "123",index1))

