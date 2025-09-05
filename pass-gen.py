import random
can_include = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',"%","!","-",".","$","^","&","*","+","=","/","0","1","2","3","4","5","6","7","8","9"]

num_of_chars= input("How many characters do you need your password to be? \n")

generated = "".join(random.choice(can_include) for _ in range(int(num_of_chars)))



print(generated)