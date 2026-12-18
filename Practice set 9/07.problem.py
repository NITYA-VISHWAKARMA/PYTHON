

with open("log.html") as f:
    lines = f.read()
lineno = 1
for line in lines:
    if("python" in lines):
        print(f"yes python is present.line no: {line}")
        break
else:
    print("python line is not present ")
    