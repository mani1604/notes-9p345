def gen_alphabets(start, end, step=1): # 'a', 'z', 1
    print(f"Step is: {step}")
    start_ascii = ord(start) # 97
    end_ascii = ord(end) # 122
    while start_ascii <= end_ascii: # 98 < 122
        yield chr(start_ascii) # yield chr(98) => 'b'
        start_ascii += step # start_ascii = 99



def even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
    

# if this is file is directly executed:
#     out = gen_alphabets("a", "z", 3)
#     print(list(out))

print(f"generators.py __name__ => {__name__}")

if __name__ == "__main__":
    out = gen_alphabets("a", "z", 3)
    print(list(out))


