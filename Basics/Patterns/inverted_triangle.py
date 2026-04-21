'''
* * * * * * * * *
  * * * * * * * 
    * * * * *
      * * * 
        *
'''
'''
explanation:

1. The outer loop runs from 0 to n-1, where n is the number of rows in the triangle.
2. The first inner loop prints spaces to create the right alignment of the triangle.
   - For the first row (i=0), it prints 0 spaces.
   - For the second row (i=1), it prints 1 space.
   - For the third row (i=2), it prints 2 spaces, and so on.
3. The second inner loop prints the stars for each row.
   - For the first row (i=0), it prints 2*n-1 stars.
   - For the second row (i=1), it prints 2*n-3 stars.
   - For the third row (i=2), it prints 2*n-5 stars, and so on.
4. After printing the spaces and stars for each row, it moves to the next line to continue the pattern until all rows are printed.
'''
# time complexity: O(n^2) due to the nested loops

def main(n):
    for i in range(n):
        for j in range(i):
            print(' ', end=' ')
        for k in range(2*n-(2*i+1)):            
            print('*', end=' ')
        
        print()

if __name__ == '__main__':
    n = int(input('Enter the number of rows: '))
    main(n)
        