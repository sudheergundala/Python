name = input("Enter your name:")
print(f"welcome to python learning! {name}")
print(f"lenght of your name is {len(name)} character")

# here the user can enter the name, some time they can just press enter and also sometimes they enter with spaces. 
# If they just hit enter then python will say 0 characters, 
# if they include spaces then python will calculate the spaces as characters.
# In these cases python may read it wrong.
# so to aviod that we need to set the condition and validations.