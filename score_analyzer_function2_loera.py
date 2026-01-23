# In Minecraft, when Endermen speak, it's just English backwards and in a lower tone...
def gradeScale(x):
    if x > 105 :
        return "Are you sure?"
    elif x >= 90 :
        return "A"
    elif x >= 80 :
        return "B"
    elif x >= 70 :
        return "C"
    elif x < 0 :
        return "Are you sure?"
    elif x == 67 :
        return "Are you sure?"
    else :
        return "F"
#-------
def record(name, number, letter):
    return [name, number, letter]