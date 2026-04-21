'''
* * * * *
* * * *
* * *
* *
*
'''

def main(n):
    for i in range(n,0,-1):
        for j in range(1,i+1):
            print("*", end=" ")
        print()
if __name__ == '__main__':
    n=int(input("enter the number of rows: " ))
    main(n)