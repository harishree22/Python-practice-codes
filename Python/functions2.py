#types of function arguments in python
#1.default arguments : that uses default assumed valued if no argument or value is provided when the function is called
def student(fn, ln='Mark', std='Fifth'):
    print(fn, ln, 'studies in', std, 'Standard')

student('John')   # 1 positional argument
student('John', 'Gates', 'Seventh')  # 3 positional arguments
student('John', 'Gates')     # 2 positional arguments           
student('John', 'Seventh')