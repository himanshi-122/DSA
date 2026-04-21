'''
*
*   *
*   *   *
*   *   *   *
*   *   *   *   *
'''
# time complexity: O(n^2)
def main(n):
    for i in range(n):
        for j in range(i+1):
            print("*", end=" ")
        print()


if __name__ == '__main__':
    n= int(input("Enter the number of rows: "))
    main(n)