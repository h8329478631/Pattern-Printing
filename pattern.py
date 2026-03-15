"""
pattern - 1

num = 5

for r in range(num):
    print("* "*5)



* * * * *
* * * * *
* * * * *
* * * * *
* * * * *
"""

"""
pattern - 2

num = 5

for r in range(num+1):
    print("* "*r)


* 
* * 
* * * 
* * * * 
* * * * * 
"""


"""  
# pattern - 3

num = 5
for r in range(num+1):
    print("* "*(num-r))

     
* * * * * 
* * * * 
* * * 
* * 
* 

"""


"""
# Pattern - 4

num = 5
for r in range(1, num+1):
    print(" " * (2*(num-r)) + "* " * r)


        *
      * *
    * * *
  * * * *
* * * * *
"""


"""
# Pattern -5

num = 5

for r in range(1,num+1):
    print(" "*(num-r)+"* "*r)

    * 
   * * 
  * * * 
 * * * * 
* * * * * 
"""


"""
# Pattern - 6

num = 5

for r in range(1,num+1):
    print(" "*(num-r)+"* "*r)

for r in range(num-1,0,-1):
    print(" "*(num-r)+"* "*r)

    * 
   * * 
  * * * 
 * * * * 
* * * * * 
 * * * * 
  * * * 
   * * 
    * 
"""


"""
# Pattern - 7 (Hollow Pattern)

num = 5

for r in range(1, num + 1):
    if r == 1 or r == num:
        print("* " * (num))
    else:
        print("*" + " " * (num+num-3) + "*")



* * * * * 
*       *
*       *
*       *
* * * * * 
"""


"""

# Pattern - 8 (cross - x)
num = 5

for r in range(1,num+1):
    if r == 1 or r == num:
        print("*"+" "*(num+2)+"*")
    elif r == 2:
        print(" "*r+"*"+" "*(num-2)+"*")
    elif r== 3:
        print(" "*(num-1)+"*")
    else:
        print(" "*(r-2)+"*"+" "*(num-2)+"*")




*       *
  *   * 
    *   
  *   * 
*       *
"""


"""
# Pattern - 8 (cross - x)

num = 5

for r in range(num):
    for c in range(num):
        if r == c or r + c == num - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

*   *
 * * 
  *  
 * * 
*   *

"""


"""
# Pattern - 9 (Mirror Triangle Pattern |__ |__)

num = 5
space = 2
for i in range(1):
    
    for r in range(1, num + 1):
        print( "* " * r + " " * (num + space + (num - r * 2)) + "* " * r )
    print()

    for r in range(1, num + 1):
        print( "* " * r + " " * (num + space + (num - r * 2)) + "* " * r )
"""
## code explaination:-

# calc rule: - 1. mult 2.sub 3.add

# first loop calc: -

# "*-" * r = 1 --> *-
# +
# "-" * (num + space + (num - r * 2)) ---> "-" * (5 + 2 + (5 - 1 * 2))   ---> "*" * 10 --->   *-----------
# +
# "*-" * r = 1 --> *-----------*-   line 1

# second loop calc: -

# "*-" * r = 2 --> *-*-
# +
# "-" * (num + space + (num - r * 2)) ---> "-" * (5 + 2 + (5 - 2 * 2))   ---> "*" * 8 --->   *-*---------
# +
# "*-" * r = 2 --> *-*---------*-*   line 2

# third loop calc: -

# "*-" * r = 3 --> *-*-*-
# +
# "-" * (num + space + (num - r * 2)) ---> "-" * (5 + 2 + (5 - 3 * 2))   ---> "*" * 6 --->   *-*-*-------
# +
# "*-" * r = 3 --> *-*-*-------*-*-*-   line 3

# four loop calc: -

# "*-" * r = 4 --> *-*-*-*-
# +
# "-" * (num + space + (num - r * 2)) ---> "-" * (5 + 2 + (5 - 4 * 2))   ---> "*" * 4 --->   *-*-*-*-----
# +
# "*-" * r = 4 --> *-*-*-*-----*-*-*-*-   line 4


# five loop calc: -

# "*-" * r = 5 --> *-*-*-*-*-
# +
# "-" * (num + space + (num - r * 2)) ---> "-" * (5 + 2 + (5 - 5 * 2))   ---> "*" * 2 --->   *-*-*-*-*---
# +
# "*-" * r = 5 --> *-*-*-*-*---*-*-*-*-*-   line 5


# result:-

# *-----------*-   line 1
# *-*---------*-*   line 2
# *-*-*-------*-*-*-   line 3
# *-*-*-*-----*-*-*-*-   line 4
# *-*-*-*-*---*-*-*-*-*-   line 5


"""
*           * 
* *         * * 
* * *       * * *
* * * *     * * * *
* * * * *   * * * * *

*           *
* *         * *
* * *       * * *
* * * *     * * * *
* * * * *   * * * * *

"""

# patter - 10

"""
num = 5

for r in range(num,0,-1):
    print(" "*(num-r)+"* "*r, end=' ')
    print()


* * * * * 
 * * * *
  * * *
   * *
    *
"""


# Pattern - 11

"""
num = 5

for i in range(2):
    if i == 0:
        for r in range(num,1,-1):
            if r == 2:
                print(" "*(num-r)+"* "*r,end=' ') 
            else:
                print(" "*(num-r)+"* "*r) 
    else:
        for r in range(0,num+1):
            print(" "*(num-r)+"* "*r)

* * * * * 
 * * * * 
  * * *
   * *
    *
   * *
  * * *
 * * * *
* * * * *
"""


# Pattern - 12

'''
num = 5

for r in range(1,num+1):
    print(" "*((num-r)*2)+"* ")


                  * 
                * 
              *
            *
          *
        *
      *
    *
  *
*
'''




# reverse num pattern program

"""
num = 10

for r in range(num,0,-1):
    for c in range(0,num+1):
        if r-c <=0:
            print(end=' ')
        else:
            print(r-c,end=' ')
    print()




10 9 8 7 6 5 4 3 2 1  
9 8 7 6 5 4 3 2 1   
8 7 6 5 4 3 2 1    
7 6 5 4 3 2 1     
6 5 4 3 2 1      
5 4 3 2 1       
4 3 2 1        
3 2 1
2 1
1
"""


# Num Pattern

"""
num = 5

for r in range(num,0,-1):
    for c in range(num,num-r,-1):
        print(r,end=' ')
    print()

# reducing code of line 

# for r in range(num,0,-1):
#     print((str(r)+" ")*r)



5 5 5 5 5 
4 4 4 4 
3 3 3 
2 2 
1
"""
