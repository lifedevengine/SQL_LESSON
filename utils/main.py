

def name() : 
    print("Hello world")
name()


def name(a) : 
    print(a + 10)
name(5)


def name(a : int | str = 5) -> str | int : 
    return a
k = name("hello".lower())
print(k)




1

def is_even(a : int) -> bool :
    if a % 2 == 0 and a != 0 :
        return True
    else :
        return False
a = int(input("San kirgiz : "))
if is_even(a) :
    print("Jup san")
else :
    print("Taq san")







def is_even(a : int) -> bool :
    # yield True
    # yield False
    raise Exception("Qate jazdin . Durislap jaz :")
print(is_even(5))




# 1
def table(numb: int) -> str:
    if type(numb) != int:
        raise Exception("San kiritilsin")
    
    rows = ""
    for i in range(1, 11):
        rows += f"{numb} * {i} = {numb * i}\n"
    return rows

print(table(5))

# 2
def summa(numbers: list) -> int:
    if type(numbers) != list:
        raise Exception("List kiritilsin")
    
    l = 0
    for i in numbers:
        if type(i) == int:
            l += i
    
    return l

my_list = [5, 8, 3, 4, 9, 'qalay']
print(summa(my_list))

