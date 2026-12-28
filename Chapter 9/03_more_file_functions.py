f = open("file.txt")
# 
# lines = f.readlines()
# print(lines , type(lines))
# 
# line1 = f.readline()
# print(f"{line1}\n{type(line1)}")
# 
# line2 = f.readline()
# print(f"{line2}\n{type(line2)}")
# 
# line3 = f.readline()
# print(f"{line3}\n{type(line3)}")
# 
# line4 = f.readline()
# print(f"{line4}\n{type(line4)}")

line = f.readline()
while (line != ""):
    print(line)
    line = f.readline()

f.close()