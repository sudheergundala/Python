# Python
Python for DevOps
   1. Variables
   2. Loops
   3. Conditionals
   4. Functions
   5. Lists
   6. Dictionaries

Variables: i. It is a name tag stuck on to an object that lives in memory.
           ii. In python we no need to declare before. we can use the varibales when ever we need them directly.
           iii. These variables store String, Whole numbers, Decimal numbers, None type and Boolean Values.



Functions: 
   A function is a named, reusable block of code that takes some input, does some work and return a result. 
     3 reasons they matter.
       1. Eliminate repetition  -- logic written once is debugged once.
       2. Name your concepts -- Function name itself is a self documenting/abstraction.
       3. Test isolation  -- you can verify just the function without running the whole script
    These are two types:
       a. built-in Functions
       b. User defined Functions
        example of functions are
                print(), type(), len(), index(), replace(), isupper(), upper(),lower(), islower(),string()

    Always you need to define the function first and later will be called in the program.
    The function is defined using "def"
      ex: def classify_servers(hostname):
           <conditions>
           return "<value>"

    def --- function is defined using this
    classify_servers --- name of the function
    hostname --- parameter list. input for function.
    : -- same colon as if/for. body indentation.
    return --- Sends value back to whoever called the function. once return runs the function exits immediately. No break/exit needed.

    calling the function:
       result = classify_servers(server)
       print(result)

       server -- these are called arguments

    Note: Parameters --- the name in the function definition 
          Arguments --- the actual value you pass when calling the function.

    Function with no return .i.e None
       def shout(text):
          print(text.upper())  As this function has no return it will not send any output to calling function.

       text = shout("hello")
       print(text)  --- here it prints none.

    Type hints:
       You can annotate parameters and their outputs/return values with their types

       def classify_servers(hostname: str) -> str:

       Here it takes the parameter hostname as a string and returns as string. Python doesnot enforce these at runtimee. these are for us.

    DocStrings:
       these are the documentation string which we will be writing in the python program to tell what exactly we are doing.
       these are quoted with """ <text> """.


   
Conditionals:
            1. If/elif/ese
comparisions:
         ==, !=, <, <=, >, =>
combining:
       AND, OR, NOT

Lists:
    An ordered collection of values / list holds multiple values in order.
    With-in Square brackets, comma seperated.
    Indexing starts from 0. So the first element is list[0] and the last element is list[-1]
    Lists are mutable.i.e we can change/modify the list without creating new list.
       ex: a = [2, 4, 6]
           a[1] = 3  -- now the list become [2, 3, 6]
           a.append(8)  --- now the list will be added with 8 at the end [2, 3, 6, 8]
           dont write a = a.append(8) --- this is a bug/wrong.
           3 in a --- True Membership check

Loops:
   Do the same action on each item of the list.
     for loop --- for loop is used to do all the iterations.
     while loop --- while loop is used to do the iterations till the condition is True.
     ex:
        for value in a:
          print(f"print the list {value}")

       for index, value in enumerate(a):   --- we use enumerate to get both the values from the list a.
          print(f"the value {value} is placed in the position{index}")

      range(start, stop, step) -- somtime we dont have a list to perform the iterations still need to do some action. Then we will use range. Here we can specify when to stop and also can provide the start and stop values
          start -- from where to start
          stop -- when to stop. it always excludes last(stop) value i.e n-1
          step --- increment step
        ex: for i in range(5)
              print(i) --- here it will start printing from 0 till 4
            for i in range(1, 5)
              print(i) -- here it will start printing from 1 till 4
            for i in range(0, 10, 2)
              print(i) -- here it will print 0,2,4,6,8
            for i in range(10, 0, -2)
              print(i) -- here it will print 10,8,6,4,2

Dictionaries:
   Dictionary is a collection of key-value pairs.
   It maps the keys to values.(lists maps the postions to values)
   Dictionary is decleared between curly brackets and the sperated the key and value pairs using commas. colons between the key and value.
   ex: counts =  {"even" : 0, "odd" : 0, "prime" : 0}

   counts["even"]  --- it prints the value of even. here it prints 0.
   counts["even"] = 2 --- it sets/update the value of even. (even : 2). If the even key is not there then it will add this key as a new key and value to the dict.
   counts["even"] += 1  --- it is incremental by 1
   "odd" in count  -- it checks the dictionary where the key odd exists or not. if yes it will be true else it will be false.
   len(count)  --- it counts the number of key:value pairs.
   count.get("prime") --- safe read.returns prime value 0.
   count.get("decimal") ---safe read. returns none. but no crash with KeyError.
     imp: .get() is a safe way to read from the dict when we are not 100% sure if the ket exists or not. it wont crash. In DevOps we use this to avoid constant crashes if the field is optional.

note: If we access a key that doesn't exist, it crashs with KeyError. so to avoid that we can use .get() which is a safe read.
   count.setdefault("prime", 0) --- this is a safe way to avoid over writing if the key "Prime" is already exists in the dict. it check wethere the key is available or not. if it is available then it wont do anything. if they key is not available then it will create the new one and update the value as 0.
     this is very useful when we are building the counts and dont want to pre-initialize all the keys. 

   iterating over dict:
     3 ways we can do:
       1. for key in count:   --- to print only key
            print(key)
       2. for value in count.value():  --- to print only values
            print(value)
       3. for value, key in count.items():  --- to print both key and values
             print(f"{key} = {value}")






The Mental model to write a program/script

  1. what we have?
  2. What are the inputs?
  3. what are the outputs?
  4. what are the steps in order?
  5. what may go wrong?

Print() --- this is the function which is used to print the output on to the screen.
Input() --- we will use this function to get the input from the user. It will pause the program to get the input from the user. It will always treat the input as String. So we need to convert to different data type if we need any other type than string.
type() -- This function is used to query the python to know which data type it is.
len() --- This function is used to find the lenght of the input object.
str() -- This fucntion converts the input into string type.

print(f"hello!,happy python learning {name}") --- here the f prefix turns string into an f-string. Anything inside {} is evaluated as python code and inserted. i.e the name value is inserted here. Also we can put expressions as well
  print(f"hello!,happy python learning {len(name)}")
  before when we want to combine the string and python code, we write like below
      print("hello!," + name) . Now we can write with the help of f-string.

string methods:
  A string in python isn't just a data. it is an object comes with built-in operation called methods. We call them with dot notation.
  text = sudheer
  text.strip() --- this method will strip the leading and tailing spaces from the text
  text.upper() --- this will turn the text into upper case i.e SUDHEER
  text.lower() --- this will turn the text into lower case
  text.replace(" ", "_") --- this will replace one substring with another. here the empty space will be replaced with _.
  "a,b,c".split(",") --- this will split on the delimiter and return the list i.e ["a","b","c"] 
  .endswith() -- this will filters the inputed end string and display.
     example: hostname.endswith(.prod.example.com) -- it filters only the hostnames ends with prod.example.com
  .startswith() --- sames the above it will filter only the start of this input.


File I/O and Error handling:
   In Production, the data is handled through files i.e a text file maintained by someone, CSV exported from a inventory system, a JSON config, a YAML manifest etc. Your script/ program need to read/write data from/to them.

   What can go Wrong: 
      The file may be empty
      you may not have the permissions to read the data
      the path may be pointed to the directory
      the file might not exists

  Opening and reading a file:
     with open("audit.txt") as f:
       contents = f.read()

       open("audit.txt") -- opens the file "audit.txt" for reading(default mode). it returns a file object - a handle you use to read from or write to the file.
      
       with .. as f: --- is a context manager. the file opens when the block starts and guranteed to close when the block ends, even if an error happens inside. without with you need to manually close the file f.close(). if an exception fires before the end line then the file leaks. the with statement makes it impossible to go wrong.
       
       f.read() --- reads the entire file as a single string.
         but reading whole file at once is rarely what you want.
       so to read the file line by line you need to iterate using for loop

        with open("servers.txt") as f:
          for line in f:
            print(line)

        Here each line is a string. each line includes the trailing newline \n. So we always need to strip this while using this as input for other usecases.
          ex: line = line.strip()

  Writing to a file:
     with open("servers.txt", "w") as f:
       f.write("Hello world\n")
       f.write("second line\n")

       f.write --- it doesn't add new line (\n) automatically. we need to add at the end of the line.
       
       we can use print along with file keyword to redirect the output to file.
         ex: with open("output.txt" , "w") as f:
                print("hello", file=f) ---- Here the output "hello" is redirected to f which is "output.txt".
             This print will add the new line \n. So we can use both methods(manually adding \n at end of f.write or print with file keyword). 

       modes:
       r -- read mode(default). File must exist
       w -- write mode. Creates the file if missing or truncates it to empty if it exists. dont use on files which you want to preserve.
       a -- append. writes to the end of the file without erasing.


  pathlib:
     This is a module used to handle the file paths. 
     Dont use path as strings.

     ex: from pathlib import path
         input_path = path("server.txt")
         with open(input_path) as f:
          for line in f:
            print(line)
         data_dir = path("data")
         file_path = data_dir / "server.txt"





