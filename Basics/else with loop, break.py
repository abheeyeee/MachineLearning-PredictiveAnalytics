#else with loops
print("else with loops:")
for i in range(3):
    print(i)
else:
    print("completed the loop without breaking.")


#else with break
print("else with break")
for i in range(3):
    print(i)
    if i ==1:
        break
else:
    print("completed the loop with breaking")
print("end")    


