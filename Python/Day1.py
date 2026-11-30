# Extraction of digit from a number

#digit = []
#def extraction_of_digit(num):
    #for i in range(len(str(num))):
        #n = num % 10
        #num = num // 10
       # digit.append(n)
    #return digit

#print(digit)




# count the digits 

#n = 123456
#count = 0
#while n > 0:
#    n = n // 10 # divide by 10
#    count += 1
#print("The number of digits in the number is:", count)

# pallandrome check

#def is_palindrome(num):
   # original = num
    #reversed_num = 0

    #while num > 0:
     #   digit = num % 10
      #  reversed_num = reversed_num * 10 + digit
       # num //= 10

    #return reversed_num == original


 

def armstrong_no (num):
    n=num
    p = len(str(n))
    total = 0 
    while n > 0 :
        m = n % 10 
        total = total + (m ** p)
        n= n//10
    return total 

print(armstrong_no(153))


