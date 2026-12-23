def print_list(list , idx = 0):
    if(idx == len(list)):
        return 
    print(list[idx])
    print_list(list , idx + 1)

sports =  [ " Football ", " Cricket ", " Volleyball " , " Soccer" , " Racing "]

print_list( sports)