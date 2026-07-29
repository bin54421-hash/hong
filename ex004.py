counter = [0]*26



with open('c/temp/mobydick.txt','r') as infile:
    ch  = infile.read(1)

    while ch != '':
        if ch>='A' and ch <='Z':
            i = ord(ch) - ord('A')
            counter[i] += 1
        ch = infile.read(1)


    print(counter)