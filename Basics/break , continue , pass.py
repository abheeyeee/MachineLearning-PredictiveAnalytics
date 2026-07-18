print("\ncontrol flow modifier:")
#break statemenet
print("break example:")
for i in range(5):
    if i==3:
        print("breaking the loop at i=3")
        break
    print(i)

#continue statement
print("\ncontinue example:")
for i in range(5):
    if i==2:
        print("skipping iteration for i=2")
        continue
    print(i)
    
# pass statemet
print("\npass example:")
for i in range (3):
    if i == 1:
        pass
    print(f"i = {i}")
