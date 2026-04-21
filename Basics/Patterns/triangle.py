'''
        *  
      * * *
    * * * * *
  * * * * * * * 
* * * * * * * * *

'''

'''
logic: Print a right-aligned triangle of stars with n rows.
1. Loop through each row from 0 to n-1.
2. For each row, print (n - i - 1) spaces to create the right alignment. 
    eg. for row 0, print (n-1) spaces; 
        for row 1, print (n-2) spaces; 
        for row 2, print (n-3) spaces; and so on.
3. Then, print (2 * i + 1) stars to form the triangle shape
    eg. for row 0, print 1 star; 
        for row 1, print 3 stars; 
        for row 2, print 5 stars; and so on.
4. Move to the next line after printing each row.
''' 

def main(n):
    for i in range( n):
        # print leading spaces
        for j in range(n-i-1):
            print((" "), end="")
        # print stars
        for k in range(2*i+1):
            print("*", end="")
        print()
    
if __name__ == '__main__':
    n= int(input("Enter the number of rows: "))
    main(n)