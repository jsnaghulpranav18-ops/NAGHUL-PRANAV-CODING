##n=5
##for i in range(n):
##     for j  in range(i+1):
##          print('*',end=' ')
##     print()
##
##for i in range(n,0,-1):
##     for j in range(i):
##          print('*',end=' ')
##     print()
##
##for i in range(n+1):
##     for j in range(i+1):
##          print('*',end=' ')
##     print()
##for i in range(n,0,-1):
##     for j in range(i):
##          print('*',end=' ')
##     print()

##for i in range(1,n):
##     print(' '*(n-i)+'* '*i)
##for i in range(n,0,-1):
##     print(' '*(n-i)+'* '*i)
##n=5
##for i in range(1,n+1):
##     print(' '*(n-i)+'*'*i)
##
##for i  in range(n,0,-1):
##     print(' '*(n-i)+'*'*i)

##for i in range(1,n+1):
##     for j in range (1,i+1):
##          if j==1 or i==n or i==j:
##               print('*',end=' ')
##          else:
##                    print(' ',end=' ')
##     print() 
##for i in range(n,0,-1):
##     for j in range (1,i+1):
##          if j==1 or i==n or i==j:
##               print('*',end=' ')
##          else:
##                    print(' ',end=' ')
##     print() 

##s1=input('enter a string')
##print(f'the{s1}in reverse order is:')
##length=len(s1)
##for  a in range(-1,(-length-1),-1):
##     print(s1[a])

##uname=input('enter your name')
##code=input('enter your code')
##if uname in code:
##     print('your code should not contame your name')
##print('thankyou')

##uname=input('enter your name')
##pcode=input('ente your code:')
##if uname not in pcode=='69694545':
##     print('welcome!!')
##else:
##     print('wrong passcode\nacces denied\nenter your passcode again ')
''' happy number'''
##for n in range(1,100):
##     n1=n
##     while n!=1 and n!=4:
##          s=0
##          while n>0:
##               r=n%10
##               s=s+r**2
##               n=n//10
##          n=s
##          
##     if n==1:
##          print(n1,'is a happy number')
##     else:
##          print(n1,'is not a happy number')
''' q10.3'''
##n=int(input('enter a number'))
##n=str(n)
##if '0' in n:
##     print('there is a 0')
##else:
##     print('no zero')
##x='hello world'
##print(x[:2],x[:-2],x[-2:])
##print(x[6],x[2:4])
##print(x[2:-3],x[-4:-2])
##
##y=str(123)
##x='hello'*3
##print(x,y)
##x='hello'+'world'
##y=len(x)
##print(x,y)

##text='TEST.\nNext line.'
##print(text)

##s=input('enter a sentence:')
##sp=0;dig=0;spl=0;schr=0;upr=0;low=0
##spl=s.split()
##for ch in s:
##     if ch.isspace():
##          sp+=1
##     elif ch.isdigit():
##          dig+=1
##     elif ch.isupper():
##          upr+=1
##     elif ch.islower():
##          low+=1
##     else:
##         schr+=1
##print('characters=',len(s)-sp)
##print('number of digits =',dig)
##print('number of spaces=',sp)   
##print('number of specialcharacters=',schr)
##print('number of words=',len(spl))

##s=input('enter a string:')
##s2=0
##for i in s:
##     if i.isdigit():
##          s2+=int(i)
##print('the sum of the digits present in the string is:',s2)

##s=input('enter a string:')
##s1=' '
##for i in s:
##     if i in 'aeiou':
##          s1+='*'
##     else:
##          s1=s1+i
##print('the entered string is:',s)
##print('the changed string is :',s1)

##s1=' '
##s=input('enter a string:')
##for  i in s:
##     if i.islower():
##          s1=s1+i.upper()
##     elif i.isupper():
##          s1=s1+i.lower()
##     else:
##          s1=s1+i
##print('the given string is:',s)
##print('the changed string is :',s1)

     
'''accept a string and a character and display the pos. of the character in the string'''
'''accept a email id and check whether it is the domain of @edupillar.com'''
'''accept a sentence and print each word in seperate lines and with the length of the word'''     
##s=input('enter a string')
##c=input('enter a character')
##x=0
##for i in s:
##     x=x+1
##     if c==i:
##          print(c,'is the', x-1,'th character')

##s=input('enter a string')
##x=s.split(' ')
##for i in x:
##     print(i,len(i))

##s=input('enter a string')
##x=s.split(' ')
##for i in x:
##     print(i,len(i),i[::-1])


##n=int(input('enter a number'))
##s=input('enter a string with or without numbers:')
##y=0
##for i in s:
##     if i.isdigit():
##          y=y*10+int(i)
##m=n+y
##print(m)

##value=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
##roman=['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
##n=int(input('enter a value:'))
##l=len(value)
##r=' '
##for i in range(l):
##     while n>=value[i]:
##          n=n-value[i]
##          r=r+roman[i]
##print(r)

''' string manipulation type b'''

'''no.4'''
##teststr='abcdefghi'
##inputstr=int(input('enter a integer:'))
##count=2
##newstr=' '
##while count<=inputstr:
##     newstr=newstr+teststr[0:count]
##     teststr=teststr[2:]
##     count=count+1
##print(newstr)
##print(teststr)
##print(count)
##print(inputstr)
##'''no 5'''
##inputstr=input('give me a string')
##bigint=0
##littleint=0
##otherint=0
##for ele in inputstr:
##     if ele>='a' and ele<='m':
##          littleint=littleint+1
##     elif ele>'m' and ele<='z':
##          bigint=bigint+1
##     else:
##          otherint=otherint+1
##print(bigint)
##print(littleint)
##print(otherint)
##print(inputstr.isdigit()



##s=input('enter a sentence:')
##p=s.replace('a','A')
##print('the replaced string is ',p)
##s=input('enter a sentence:')
##print('the entered sentence is :',s)
##for i in range(0,len(s.split())):
##               print(s.split()[i] [::-1],end=' ')


##s=input('enter a sentence:')
##count=0
##si=s.split()
##for i in si:
##     if i[0]=='a' or i[0]=='A':
##          count+=1
##          print(i,end=',')
##print(count,'no.of words start with a')



##s=input('enter a sentence:')
##count=0
##si=s.split()
##for i in si:
##     if i [-1] in ['a','e','i','o','u']:
##          count+=1
##          print(i)
##print(count,'number of words end with a vowel:')
##
##
##s=input('enter a sentence:')
##w=s.split()
##count=0
##for i in w:
##     if len(i)>4:
##          print(w)
##          c+=1
##print(count,'no. of words exeed the length of 4:')

##s=input('enter a sentence:')
##si=s.replace(' ','*')
##print(si)

##s=input('enter a sentence:')
##count=0
##w=s.split()
##for i in w:
##     if i[0]in['a','e','i','o','u'] and i[-1] in ['a','e','i','o','u']:
##          count+=1
##          print(i)
##print('the number of words=',count)

##s=input('enter a sentence:')
##result=' '
##words=s.split()
##for word in words:
##     result=result+word[::-1]
##print(result,end=' ')

##s=input('enter a sentence:')
##v='aeiou'
##cl= 0
##vl=0
##al=0
##dig=0
##spc=0
##spl=0
##for i in s:
##     if i.isalpha():
##          al+=1
##     elif i.isdigit():
##          dig+=1
##     elif i.isspace():
##          spc+=1
##     else:
##          spl+=1
##for i in s:
##     if i in v:
##          vl+=1
##cl=al-vl
##print('vowel',vl)
##print('consonant',cl)
##print('spaces=',spc)
##print('special characters:',spl)
##print('alphabets=,',al)
##

##s=input('enter a sentence:')
##result=' '
##words=s.split()
##for letters in s:
##     if letters not in result:
##          result=result+letters
##print(result)

##s=input('enter a sentence:')
##words=s.replace('a','A')
##print(words)

##s =input('enter a sentence:')
##words=s.split()
##result=' '
##for word in words:
##     result += word[0].upper() + word[1:-1] + word[-1].upper()+' '
##print(result)

##s='''have a good day
##have a greate day
##have a nice day'''
##words=s.split()
##c=0
##x=0
'''----------------------------------------------------LIST MANIPULATION-----------------------------------------------------------------------------------------------'''
     
##l=[1,2,3,4,5]
##n=len(l)
##for i in range(n):
##     l[i]+=5
##for i in range(n):
##     print(l[i])


##n=int(input('enter number of terms:'))
##l1=[]
##for i in range(n):
##     a=int(input('enter a value:'))
##     l1.append(a)
##
##
##n=int(input('enter number of terms:'))
##l2=[]
##for i in range(n):
##     a=int(input('enter a value:'))
##     l2.append(a)
##l3=l1+l2
##print(l3)
## 

##l=[1,2,3,4,5,6,7,8,9,10,11,12]
##n=len(l)
##for i in range(n):
##     if l[i]>7:
##          l[i]=10
##print(l)


##l=[1,2,3,4,5,6,7,8,9,10]
##n=len(l)
##for i in range(n):
##     if l[i]%2==0:
##          l[i]=100
##     else:
##          l[i]=5
##print(l)

##n=int(input('enter number of terms:'))
##l=[ ];positon=0
##for i in range(n):
##     a=int(input('enter value:'))
##     l.append(a)
##min=l[0]
##for i in range(n):
##     if l[i] <min:
##          min=l[i]
##          position=i
##print('the minimum value is :',min)
##print('its position is:',position)

##n=int(input('enter number of terms:'))
##count=0
##l=[ ]
##for  i in range(n):
##     a=int(input('enter values:'))
##     l.append(a)
##b=int(input('enter the value to be found:'))
##for i in range(len(l)):
##       if l[i]==b:
##            count+=1
##print('the value',b,'occurs',count,'times')
##           
##n=int(input('enter how many terms?'))
##l=[ ]
##for i in range(n):
##     a=int(input('enter value:'))
##     l.append(a)
##b=int(input('enter a element  to be found:'))
##lens=len(l)
##for  i in range(lens):
##     if l[i]==b:
##          print('the element is in the entered list:')
##     else:
##          print('the element is not in  the list:')


##n=int(input('enter number of words :'))
##l=[ ]
##for i in range(n):
##     a=input('enter words:')
##     l.append(a)
##newlistt=[ ]
##for c in l:
##     s=' '
##     s+=c[1:-1]+c[-1]
##     newlistt.append(s)
##print(newlistt)

##n=int(input('enter number of numbers:'))
##l=[ ]
##positive=[ ]
##negative=[ ]
##for i in range(n):
##     a=int(input('enter integer:'))
##     l.append(a)
##for c in l:
##     if c<0:
##          negative.append(c)
##     else:
##          positive.append(c)
##print('the negative number list is:',negative)
##print('the positive number list is:',positive)



####n=int(input('enter number of terms:'))
####l=[ ]
####codd=[ ]
####ceven=[ ]
####co=0
####ce=0
####for i in range(n):
####     a=int(input('enter elements:'))
####     l.append(a)
####for c in l:
####     if c%2==0:
####          ceven.append(c)
####          ce+=1
####     else:
####          codd.append(c)
####          co+=1
####print('the list of odd numbers is:',codd)
####print('the list of even number is:',ceven)
####print('the number of odd number is:',co)
####print('the number of even number is:',ce)
##          
####n=int(input('enter number of terms:'))
####l=[ ]
####for i in range(n):
####     a=int(input('enter elements:'))
####     l.append(a)
####length=len(l)
####midvalue=length//2
####maxval=max(l)
####a=l[0:midvalue]
####b=l[midvalue:-1]
####if maxval in a:
####     print('the maximum element',maxval,'lies in the first half:')
####else:
####     print('the maximum element',maxval,'lies in the second  half:')
##
####s=input('enter a sentence:')
####result=' '
####words=s.split()
####for letters in s:
####     if letters not in result:
####          result=result+letters
####print(result)
####
####
####n=int(input('enter number of elements:'))
####l=[ ]
####count=0
####for i in range(n):
####     a=int(input('enter value:'))
####     l.append(a)
####tofind=int(input('enter the value to be found:'))
####for i in range(len(l)):
####     if l[i]==tofind:
####          count+=1
####print('the element',tofind,'appears',count,'times')
####
####
####n=int(input('enter no of   words:'))
####l=[ ];odd=[ ]
####for i in range(n):
####     a=int(input('enter elements:'))
####     l.append(a)
####for i in range(n):
####     if l[i]%2==0:
####         odd.append(100)
####     else:
####         odd.append(1)
####print(odd)
####     
##
##
####check
####s=input('enter a string:')
####words=s.split('-')
####l=0
####for word in words:
####     l+=len(word)
####for c in s:
####     if c.isdigit():
####          continue
####     else:
####         print('not a valid phone number')
####         break
####
####     
####if l!=10:
####     print('not a valid phone number:')          
##
##
##
##'''string manipulation observation'''
#####1
####s=input('enter a sentence:')
####nlc=0
####al=0
####dig=0
####nuc=0
####spl=0
####for i in s:
####    if i.isdigit():
####          dig+=1
####    elif i.isupper():
######          nuc+=1
######    elif i.islower():
######         nlc+=1
######    else:
######          spl+=1
######print('special characters:',spl)
######print('alphabets=,',nuc+nlc)
######print('uppercase letters =',nuc)
######print('lower case letters=',nlc)
######print('number of digits=',dig)
###2
##line=input('enter line:')
##sub=input('enter a string:')
##leng=len(line)
##lensub=len(sub)
##st=0
##ct=0
##end=leng
##while True:
##     pos=line.find(sub,st,end)
##     if pos!=1:
##          ct+=1
##          st=pos+lensub
##     else:
##          break
##     if st>=leng:
##          break
##print('number of occourences of ',sub,':',ct)

##3
##s=input('enter a string:')
##length=len(s)
##maxl=0
##maxsub=' '
##sub=' '
##lensub=0
##for a in range(length):
##     if s[a] in'aeiou'or s[a] in'AEIOU':
##          if lensub>maxl:
##               maxsub=sub
##               maxl=lensub
##               sub=' '
##               lensub=0
##          else:
##               sub+=s[a]
##               lensub=len(sub)
##print('max length:',maxl)
##print('the word is :',maxsub)
########4
######em=input('enter a valid email id:')
######domain='@edupillar.com'
######ledo=len(domain)
######lema=len(em)
######sub=em[lema-ledo:]
######if sub==domain:
######     if ledo!=lema:
######          print('valid email:')
######     else:
######          print('not a valid email;')
######else:
######     print('contains other domain name:')
#########5
######s=input('enter a string:')
######c=input('enter a character:')
######print('in',s,'character',c,'found in :',end=' ')
######for i in range(len(s)):
######     if s[i]==c:  print(i,end=',')
#########6
######s=input('enter a text:')
######c=0
######for words in s.split():
######     print(words)
######     c+=1
######print('wordcount=',c)
####7
##s=input('enter a valid  phone number:')
##if len(s)==12 and s[3]=='-' and s[7]=='-':
##     if s[:3].isdigit() and s[4:7].isdigit() and s[8:].isdigit():
##          print('the phone number is a valid phone number:')
##     else:
##          print('the phone number is not valuid')
##else:
##     print('the number is not valid:')
##     
####8
##s=input('enter a stringwith numbers:')
##sum=0
##for a in s:
##     if a.isdigit():
##          sum+=int(a)
##if sum>0:
##     print('sum=',sum)
##else:
##     print('no numbers')
##
###9
##value=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
##roman=['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
##n=int(input('enter a value for roman :'))
##l=len(value)
##r=' '
##for i in range(l):
##     while n>=value[i]:
##          n=n-value[i]
##          r=r+roman[i]
##print(r)


#####10
##s=input('enter a word(for finding the longest owrd)')
##words=s.split()
##largest=' '
##for word in words:
##     if len(word)>len(largest):
##          largest=word
##print('the largest word is ',largest)

####'''list manipulation obs'''
####
####lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
####slc1 = lst[5 : 15 : 2]
####slc2 = lst[:: 4]
####sum = avg = 0
####print ("Slice 1")
####for a in slc1 :
####    sum += a
####    print (a, end = ' ')
####print ()
####
####print ("Sum of elements of slice 1:", sum)
####print ("Slice 2")
####sum = 0
####for a in slc2 :
####    sum += a
####    print (a, end = ' ')
####print ()
####avg = sum / len(slc2)
####print ("Average= :", avg)
####
####
####myl = [2, 4, 6]
####print("Existing list is :", myl)
####n = eval(input("Enter :"))
####if type(n) == type([]) :
####    myl.extend(n)
####elif type(n) == type(1):
####    myl.append(n)
####else:
####    print("Invalid.")
####print("New List: : ", myl)
####
####
####val = [17, 23, 18, 19]
####print("The list is :", val)
####while True :
####    print("Main Menu")
####    print("1. Insert")
####    print("2. Delete")
####    print("3. Exit")
####    ch = int(input("Enter your choice 1/2/3 :"))
####    if ch == 1 :
####        item = int(input("Enter item :"))
####        pos = int(input("Insert at which position?"))
####        index = pos - 1
####        val.insert(index, item)
####        print("Success! List now is :", val)
####    elif ch == 2 :
####        print(" Deletion Menu")
####        print("1. Using Value")
####        print("2. Using index")
####        print("3. Sublist")
####        dch = int(input("Enter choice: "))
####        if dch == 1 :
####            item = int(input("Enter item to be deleted :"))
####            val.remove(item)
####            print("List now is :", val)
####        elif dch == 2 :
####            index = int(input("Enter index of item to be deleted :"))
####            val.pop(index)
####            print("List now is :", val)
####        elif dch == 3 :
####            l = int(input("Enter lower limit of list slice to be deleted:"))
####            h = int(input("Enter upper limit of list slice to be deleted:"))
####            del val[l:h]
####            print("List now is :", val)
####        else :
####            print("Enter valid choice")
####    elif ch == 3 :
####        break;
####    else :
####        print("Enter valid choice")
####
####
####val = eval(input("Enter a list :"))
####print("Original list : ", val)
####val = val * 2
####print("Replicated list : ", val)
####val.sort()
####print("Ascending order : ", val)
####val.sort(reverse = True)
####print("Descending order : ", val)
####
####
####lst = eval(input("Enter list :"))
####length = len(lst)
####element = int(input("Enter element to be searched for :"))
####for i in range(0, length) :
####    if element == lst[i] :
####        print(element, "Found at index", i)
####        break
####else :
####    print(element, "not found in given list")
####
####
##lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
##slc1 = lst[5 : 15 : 2]
##slc2 = lst[:: 4]
##sum = avg = 0
##print ("Slice 1")
##for a in slc1 :
##    sum += a
##    print (a, end = ' ')
##print ()
##
##print ("Sum of elements of slice 1:", sum)
##print ("Slice 2")
##sum = 0
##for a in slc2 :
##    sum += a
##    print (a, end = ' ')
##print ()
##avg = sum / len(slc2)
##print ("Average of elements of slice 2:", avg)
##
##
##myl = [2, 4, 6]
##print("Existing list is :", myl)
##n = eval(input("Enter :"))
##if type(n) == type([]) :
##    myl.extend(n)
##elif type(n) == type(1):
##    myl.append(n)
##else:
##    print("Invalid.")
##print("New List: : ", myl)
##
##
##val = [17, 23, 18, 19]
##print("The list is :", val)
##while True :
##    print("Main Menu")
##    print("1. Insert")
##    print("2. Delete")
##    print("3. Exit")
##    ch = int(input("Enter your choice 1/2/3 :"))
##    if ch == 1 :
##        item = int(input("Enter item :"))
##        pos = int(input("Insert at which position?"))
##        index = pos - 1
##        val.insert(index, item)
##        print("Success! List now is :", val)
##    elif ch == 2 :
##        print(" Deletion Menu")
##        print("1. Using Value")
##        print("2. Using index")
##        print("3. Sublist")
##        dch = int(input("Enter choice: "))
##        if dch == 1 :
##            item = int(input("Enter item to be deleted :"))
##            val.remove(item)
##            print("List now is :", val)
##        elif dch == 2 :
##            index = int(input("Enter index of item to be deleted :"))
##            val.pop(index)
##            print("List now is :", val)
##        elif dch == 3 :
##            l = int(input("Enter lower limit of list slice to be deleted:"))
##            h = int(input("Enter upper limit of list slice to be deleted:"))
##            del val[l:h]
##            print("List now is :", val)
##        else :
##            print("Enter valid choice")
##    elif ch == 3 :
##        break;
##    else :
##        print("Enter valid choice")
##
##
##val = eval(input("Enter a list :"))
##print("Original list : ", val)
##val = val * 2
##print("Replicated list : ", val)
##val.sort()
##print("Sorted in ascending order : ", val)
##val.sort(reverse = True)
##print("Sorted in descending order : ", val)
##
##
##lst = eval(input("Enter list :"))
##length = len(lst)
##element = int(input("Enter element to be searched for :"))
##for i in range(0, length) :
##    if element == lst[i] :
##        print(element, "Found at index", i)
##        break
##else :
##    print(element, "not found in given list")
##
##
####val = eval(input("Enter a list :"))
####s = len(val)
####alist = []
####for i in range(s) :
####    num = val[i]
####    csum = 0
####    while num :
####        dig = num % 10
####        csum += (dig * dig * dig)
####        num = num // 10
####    if csum == val[i]:
####        alist.append(val[i])
####print("Largest:", max(alist))
####print("Smallest :", min(alist))
####
####
##lst = eval(input("Enter list :"))
##length = len(lst)
##end = length-1
##print("Original list : ", lst)
##i = 0
##while (i <= end) :
##    ele = lst[i]
##    if ele == 0 :
##        for j in range(i, end):
##            lst[j] = lst[j+1]
##        else :
##            lst[end] = 0
##            end -= 1
##    elif lst[i] != 0:
##        i += 1
##
##print("Zero shifted : ", lst)
####
####
####lst = eval(input("Enter a list :"))
####item = int(input("Enter element to be remove: "))
####c = lst.count(item)
####if c == 0:
####    print(item, "not in the list")
####else :
####    while c > 0 :
####        i = lst.index(item)
####        lst.pop(i)
####        c = c - 1
####    print("List after removing", item, ":", lst)
####
####
####val = eval(input("Enter a list :"))
####tmp = [ ]
####for a in val :
####    if a not in tmp:
####        tmp.append(a)
####val = list(tmp)
####print("NewList :", val)
####
####
####
####val = eval(input("Enter a list :"))
####s = len(val)
####alist = []
####for i in range(s) :
####    num = val[i]
####    csum = 0
####    while num :
####        dig = num % 10
####        csum += (dig * dig * dig)
####        num = num // 10
####    if csum == val[i]:
####        alist.append(val[i])
####print("Largest:", max(alist))
####print("Smallest :", min(alist))
##
##
####lst = eval(input("Enter list :"))
####length = len(lst)
####end = length-1
####print("Original list : ", lst)
####i = 0
####while (i <= end) :
####    ele = lst[i]
####    if ele == 0 :
####        for j in range(i, end):
####            lst[j] = lst[j+1]
####        else :
####            lst[end] = 0
####            end -= 1
####    elif lst[i] != 0:
####        i += 1
####
####print("Zero shifted : ", lst)
##
##
##lst = eval(input("Enter a list :"))
##item = int(input("Enter element to be remove: "))
##c = lst.count(item)
##if c == 0:
##    print(item, "not in the list")
##else :
##    while c > 0 :
##        i = lst.index(item)
##        lst.pop(i)
##        c = c - 1
##    print("List ",lst)


##val = eval(input("Enter a list :"))
##tmp = [ ]
##print('original list',val)
##for a in val:
##     if a not in tmp:
##          tmp.append(a)
##val=list(tmp)
##print('list after removing duplicate items:',val)

##
##print('\n\n')
##line=input('Enter line(occurence of substring): ')
##sub=input('Enter substring: ')
##length=len(line)
##lensub=len(sub)
##start=count=0
##end=length
##while True:
##     pos=line.find(sub,start,end)
##     if pos!=-1:
##          count+=1
##          start=pos+lensub
##     else:
##          break
##     if start>=length:
##          break
##print('Number of occurences of ',sub,' is ',count)

##lst=eval(input('enter list:'))
##length=len(lst)
##uniq=[]
##dupl=[]
##count=0
##i=0
##while i<length:
##     element=lst[i]
##     count=1
##     if element not in uniq and element not in dupl:
##          i+=1
##          for j in range(i,length):
##               if element ==lst[j]:
##                    count+=1
##          else:
##               print('element',element,'frequency',count)
##               if count==1:
##                    uniq.append(element)
##               else:
##                    dupl.append(element)
##     else:
##          i+=1
##print('original list',lst)
##print('unique element list',uniq)
##print('duplicate elements list:',dupl)
##
##val=eval(input('enter a list'))
##alist=[ ]
##s=len(val)
##for i in range(s):
##     num=val[i]
##     csum=0
##     while num:
##          dig=num%10
##          csum+=(dig**3)
##          num=num//10
##     if csum==val[i]:
##          alist.append(val[i])
##print('largest number is;:',max(alist))
##print('minimum number is :.',min(alist))

'''string manipulation 3p'''
##s=input('enter a string:')
##longest=' '
##current=' '
##v='aeiouAEIOU'
##for i in s:
##     if i==' ' or(i.isalpha()and i not in v):
##          current+=i
##          if len(current)>len(longest):
##               longest=current
##     else:
##          current=' '
##print('the longest consonant substring is :',longest)
##print('with',len(longest),'characters',end=' ')
'''string manipulation type-c'''
#####15
##n=int(input('enter number of terms:'))
##l1=[ ]
##l2=[ ]
##for i in range(n):
##     a=int(input('enter elements for the first list:'))
##     l1.append(a)
##     b=int(input('enter elements for the second list'))
##     l2.append(b)
##for  i in range(len(l1)):
##     if l1[i]!=l2[i]:
##          print(i+1,'th position')
##          break
###14
##n=int(input('enter number of elements:'))
##dupl=[]
##orglst=[]
##for i in range(n):
##     a=int(input('enter elements:'))
##     orglst.append(a)
##     for i in orglst:
##           if i not in dupl:
##                dupl.append(i)


'''------------------------------------------------------------------------------------------------------------------------------------------------------'''

#######even to last
####l1=[]
####even=[]
####odd=[]
####n=int(input('enter number of elements'))
####for i in range(n):
####     a=int(input('enter elements:'))
####     l1.append(a)
####for ch in l1:
####     if ch%2==0:
####          even.append(ch)
####     else:
####          odd.append(ch)
####print('moved list')
####print(even+odd)
#####sum of every element
####l1=[]
####summ=0
####n=int(input('enter number of elements:'))
####for i in range(n):
####     a=int(input('enter values:'))
####     l1.append(a)
####for i in l1:
####           summ=summ+i
####print('sum of the elements in the list is:',summ)
#####postive negative
##l1=[]
##pos=[]
##neg=[]
##p=[]
##n=int(input('enter number of terms'))
##for i in range(n):
##     a=int(input('enter values:'))
##     l1.append(a)
##for i in l1:
##     if i<0:
##          neg.append(i)
##     else:
##          pos.append(i)
##if len(pos)<len(neg):
##     c=len(pos)
##else:
##     c=len(neg)
##for i in range(c):
##     p.append(pos[i])
##     p.append(neg[i])
##print('moved list is :',p)

''' tuples'''
##var=()
##n=int(input('enter how many terms:'))
##for i in range(n):
##     utp=eval(input('enter elements:'))
##     var+=(utp,)
##print('maximum, element is :',max(var))
##print('minimum element is:',min(var))

##t=eval(input('enter element'))
##i=int(input('enter index'))
##print('element is :',t[i])

##n=9
##st=0
##sc=1
##tup=()
##for i in range(n):
##     tup+=(st,)
##     st,sc=sc,st+sc
##print(tup)

##n=int(input('till which term'))
##var=int(input('enter the term'))
##a=0
##b=1
##tup=()
##for i in range(n):
##     tup+=(a,)
##     a,b=b,a+b
##print('the positon of the term',var,'is',tup.index(var)+1)
 
####create a tuple of names and store it in another tuple whose name start with a
###create a tuple containingn sq.of elements
###count odd and even numbers in a tuple
###find the second largest and smallestr in a tuple

##n=10
##tup=()
##result=()
##for i in range(n):
##     n=int(input('enter elements:'))
##     tup+=(n,)
##for i in tup:
##     if i%5==0:
##          print(i,'in the element is divisible by 5')


##for i in range(n):
##     n=int(input('enter elements:'))
##     tup+=(n,)
##for letters in tup:
##     if letters not in result:
##          result+=(letters,)
##print(result,)
##sum=0
##for i in range(n):
##     n=int(input('enter elements:'))
##     tup+=(n,)
##for i in tup:
##     sum+=i
##print('sum is:',sum)
##avg=sum//len(tup)
##print('the average is',avg)
##for i in tup:
##     if i>avg:
##          print(i,'greater than avg')
####nt=()
##tup=eval(input('enter names or words:'))
##for i in tup:
##      if i[0] in 'aA':
##           nt+=(i,)
##print(nt)
####oddtup=()
##eventup=()
##for i in range(n):
##     n=int(input('enter elements:'))
##     tup+=(n,)
##for i in tup:
##     if i%2!=0:
##          oddtup+=(i,)
##     else:
##          eventup+=(i,)
##print(oddtup)
##print(eventup)
##print('length of odd=',len(oddtup))
##print('length of even=',len(eventup))

##sq=()
####tup=eval(input('enter:'))
####for i in tup:
####     sq+=(i**2,)
####print(sq,)
##sum=0

##t=eval(input('enter elements:'))
##for i in range(0,len(t),2):
##     sum+=t[i]
##print(sum)

##t=eval(input('enter tuple of 10 elements :'))
##print('element \t frequency')
##visited=()
##for item in t:
##     found=0
##     for v in visited:
##          if v==visited:
##               found=1
##               break
##     if found==0:
##          count=0
##          for x in t:
##               if x ==item:
##                    count+=1
##print(item,'\t\t',count)
##visited+=(item,)


##com=()
##t1=eval(input('enter '))
##t2=eval(input('enter 2'))
##print(t1,t2)
##for i in t1:
##     if i in t2 and i not in com :
##          com+=(i,)
##print('ccommo elenevflis',com)
##
##'''STUDENT INFORMATION:'''
##def studentinfo:
##     n=int(input('enter number of students:'))
##     for i in range(n):
##          name=input('enter name of the student:'))
##          totmarks=int(input('enter total marks:'))
##          subject=int(input('enter number of the subjects:'))
##          avg=totmarks//subject
##          result=input('enter result')
##
##          

''' LIST MATRIX'''

##l=[]
##for i in range(3):
##     r=[]
##     for j in range(3):
##          a=int(input('enter elements:'))
##          r.append(a)
##     l.append(r)
##
##for i in range(3):
##     for j in range(3):
##          print(l[i][j],end=' ')
##     print()

''' sum of the diagonals'''

##l=[[0 for j in range(3)]for i in range(3)]
##for i in range(3):
##     for j in range(3):
##          l[i][j]=int(input('enter elements:'))
##s=0;s1=0 
##for i in range(3):
##      for j in range(3):
##           print(l[i][j],end=' ')
##      print()     
##      s+=l[i][i]
##      s1+=l[-i][-i]
##print('sum of the diagonal 1=',s)
##print('sum of diagonla 2=',s1)
##

'''type c tuples'''

###5
##
##maintup=()
##for i in range(5):
##     mark=()
##     m1=int(input('enter marks for 1'))
##     m2=int(input('enter marks for 2'))
##     m3=int(input('enter marks for sub3'))
##     mark+=(m1,m2,m3)
##     maintup+=(mark,)
##print(maintup)
##for i in range(5):
##     s=0
##     for sub in maintup[i]:
##          s+=sub
##     avg=s/3
##     print('mark of the student ',i+1,s)
##     print('average is:',avg)
##
##

##summ=0
##tup=()
##n=int(input('enter numbner of elements:'))
##for i in range(n):
##     a=int(input('enter element'))
##     tup+=(a,)
##for  element in tup:
##           summ+=element
##mean=summ/n
##print('mean of the tuple is:',mean)

##c=0
##tup=((2,5),(4,2),(9,8),(12,10))
##for i in tup:
##     if i[0]%2==0 and i[1]%2==0:
##          c+=1
##          print(i)
##print(c,'number of pairs')


'''----------------------shell-----------------------'''
'''Traceback (most recent call last):
  File "D:\XI-b-27\b\cw programs.py", line 1336, in <module>
    if i%2==0:
TypeError: unsupported operand type(s) for %: 'tuple' and 'int'
d={}
type(d)
<class 'dict'>
d=dict{}
SyntaxError: invalid syntax
d=dict()
d
{}
type(d)
<class 'dict'>
d={1:10,2:20,3:30}
d
{1: 10, 2: 20, 3: 30}
d[1]
10
d[2]
20
d[[3]]
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    d[[3]
TypeError: unhashable type: 'list'
d[2]
      
20
d[4]
      
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    d[4]
KeyError: 4
len(d)
      
3
d[3]
      
30
d[4]=40
      
d
      
{1: 10, 2: 20, 3: 30, 4: 40}
d.items()
      
dict_items([(1, 10), (2, 20), (3, 30), (4, 40)])
d[6]=90
      
d
      
{1: 10, 2: 20, 3: 30, 4: 40, 6: 90}
d.keys()
      
dict_keys([1, 2, 3, 4, 6])
d

d.values()
      
dict_values([10, 20, 30, 40, 90])
d={10:1,20:2]
      
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
d={10:1,20:2}
      
d[20]
      
2
d1={'a':10,'b':20,5:'abc',6:10.5}
      
d1
      
{'a': 10, 'b': 20, 5: 'abc', 6: 10.5}
d1[5]='naghul pranav'
      
d
      
{10: 1, 20: 2}
d1
      
{'a': 10, 'b': 20, 5: 'naghul pranav', 6: 10.5}
d.update(d1)
      

d
      
{10: 1, 20: 2, 'a': 10, 'b': 20, 5: 'naghul pranav', 6: 10.5}
d**2
      
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    d**2
TypeError: unsupported operand type(s) for ** or pow(): 'dict' and 'int'
d*2
      
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    d*2
TypeError: unsupported operand type(s) for *: 'dict' and 'int'



d.remove(4)
      
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    d.remove(4)
AttributeError: 'dict' object has no attribute 'remove'

=============================== RESTART: D:\XI-b-27\b\cw programs.py ==============================
(4, 2)
(12, 10)

=============================== RESTART: D:\XI-b-27\b\cw programs.py ==============================
(12, 10) 2 number of pairs

=============================== RESTART: D:\XI-b-27\b\cw programs.py ==============================
(4, 2)
(12, 10)
2 number of pairs
d.get(10),'not availabe'
      
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    d.get(10),'not availabe'
NameError: name 'd' is not defined. Did you mean: 'id'?
d={10: 1, 20: 2, 'a': 10, 'b': 20, 5: 'naghul pranav', 6: 10.5}
      
d.get(2)
      
d
      
{10: 1, 20: 2, 'a': 10, 'b': 20, 5: 'naghul pranav', 6: 10.5}
d.get(20)
      
2
a=dict.fromkeys([1,2,3,4])
      
a
      
{1: None, 2: None, 3: None, 4: None}
a=dict.fromkeys([10,20,30,4])
      
a
      
{10: None, 20: None, 30: None, 4: None}
a=dict.fromkeys([1,2,3,4])a
      
SyntaxError: incomplete input
a=dict.fromkeys([1,2,3,4])
      
a
      
{1: None, 2: None, 3: None, 4: None}
a=dict.fromkeys([1,2,3],100)
      
a
      
{1: 100, 2: 100, 3: 100}
a=dict.fromkeys([1,2,3],100,200,300)
      
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    a=dict.fromkeys([1,2,3],100,200,300)
TypeError: fromkeys expected at most 2 arguments, got 4
a=dict.fromkeys([1,2,3],100,200)
      
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    a=dict.fromkeys([1,2,3],100,200)
TypeError: fromkeys expected at most 2 arguments, got 3
a=dict.fromkeys([1,2,3],10,20)
      
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    a=dict.fromkeys([1,2,3],10,20)
TypeError: fromkeys expected at most 2 arguments, got 3
a=dict.fromkeys([1,2,3],[10,20])
      
a
      
{1: [10, 20], 2: [10, 20], 3: [10, 20]}
a=dict.fromkeys([1,2,3],[10,20],10)
      
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    a=dict.fromkeys([1,2,3],[10,20],10)
TypeError: fromkeys expected at most 2 arguments, got 3
b={1:100,2:200,3:300}
      
b
      
{1: 100, 2: 200, 3: 300}
b.setdefault(4,400)
      
400
b
      
{1: 100, 2: 200, 3: 300, 4: 400}
b.setdefault(4,100)
      
400
b
      
{1: 100, 2: 200, 3: 300, 4: 400}
b.setdefault(5,100)
      
100
b
      
{1: 100, 2: 200, 3: 300, 4: 400, 5: 100}
d[4]==1000
      
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    d[4]==1000
KeyError: 4
d[4]=1000
      
d
      
{10: 1, 20: 2, 'a': 10, 'b': 20, 5: 'naghul pranav', 6: 10.5, 4: 1000}
b[4]=1000
      
b
      
{1: 100, 2: 200, 3: 300, 4: 1000, 5: 100}
b.setdefault(5)
      
100
b
      
{1: 100, 2: 200, 3: 300, 4: 1000, 5: 100}
b.setdefault(6)
      
b
      
{1: 100, 2: 200, 3: 300, 4: 1000, 5: 100, 6: None}
x=b
      
x
      
{1: 100, 2: 200, 3: 300, 4: 1000, 5: 100, 6: None}
b
      
{1: 100, 2: 200, 3: 300, 4: 1000, 5: 100, 6: None}
is x==b:
      
SyntaxError: invalid syntax
b[2]='z'
      
b
      
{1: 100, 2: 'z', 3: 300, 4: 1000, 5: 100, 6: None}
b[2]='zzzzzzz'
      
b
      
{1: 100, 2: 'zzzzzzz', 3: 300, 4: 1000, 5: 100, 6: None}
x
      
{1: 100, 2: 'zzzzzzz', 3: 300, 4: 1000, 5: 100, 6: None}
x[3]='jfbjksbf'
      
b
      
{1: 100, 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
x
      
{1: 100, 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
x is b
      
True
z=b.copy()
      
z
      
{1: 100, 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
b
      
{1: 100, 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
z
      
{1: 100, 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
x
      
{1: 100, 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
b[1]='azjsgvb'
      
b
      
{1: 'azjsgvb', 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
x
      
{1: 'azjsgvb', 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
z
      
{1: 100, 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
x=b
      
x
      
{1: 'azjsgvb', 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 1000, 5: 100, 6: None}
z[4]='kjfsdhjsdfg'
      
z
      
{1: 100, 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 'kjfsdhjsdfg', 5: 100, 6: None}
z=b
      
z[4]='kjfsdhjsdfg'
      
z
      
{1: 'azjsgvb', 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 'kjfsdhjsdfg', 5: 100, 6: None}
x
      
{1: 'azjsgvb', 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 'kjfsdhjsdfg', 5: 100, 6: None}
b
      
{1: 'azjsgvb', 2: 'zzzzzzz', 3: 'jfbjksbf', 4: 'kjfsdhjsdfg', 5: 100, 6: None}
d
      
{10: 1, 20: 2, 'a': 10, 'b': 20, 5: 'naghul pranav', 6: 10.5, 4: 1000}
d.popitem()
      
(4, 1000)
d
      
{10: 1, 20: 2, 'a': 10, 'b': 20, 5: 'naghul pranav', 6: 10.5}
d.pop('a')
      
10
d
      
{10: 1, 20: 2, 'b': 20, 5: 'naghul pranav', 6: 10.5}
del d[2]
      
Traceback (most recent call last):
  File "<pyshell#115>", line 1, in <module>
    del d[2]
KeyError: 2
d
      
{10: 1, 20: 2, 'b': 20, 5: 'naghul pranav', 6: 10.5}
del d[20]
      
d
      
{10: 1, 'b': 20, 5: 'naghul pranav', 6: 10.5}
z.clear()
      
z
      
{}
d1
      
Traceback (most recent call last):
  File "<pyshell#121>", line 1, in <module>
    d1
NameError: name 'd1' is not defined. Did you mean: 'd'?
d1
      
Traceback (most recent call last):
  File "<pyshell#122>", line 1, in <module>
    d1
NameError: name 'd1' is not defined. Did you mean: 'd'?
d1={'a':10,'b':20,5:'abc',6:10.5}
      
d1
      
{'a': 10, 'b': 20, 5: 'abc', 6: 10.5}
d={1:10,2:20,3:30,4:40,5:50}
      
d
      
{1: 10, 2: 20, 3: 30, 4: 40, 5: 50}
max(d)
      
5
min(d)
      
1
sum
      
<built-in function sum>
sum(d)
      
15
1 in d
      
True
20 in d
      
False
10 in d
      
False
1 not in d
      
False
10 not in d
      
True'''

##### dictionary programs

##d={1:10,2:20,3:30,4:40,5:50}
##for i in d:
####     print(i,':',d[i])
##l=sorted(d)
##l=sorted(d,reverse=True)
##print(l)

#### wap a program to input totl numbner of sectins and  stream name in 11th std and display all

##d={}
##n=int(input('enter no.of elements:'))
##i=1
##while i<=n:
##     a=input('enterv sercton')
##     b=input('enter stream')
##     d[a]=b
##     i+=1
##print(d)
##
##

#write a program to store students info admission number roll numbner,name ,marks in a dictionary
#and display info on the basis on adission number


##d={}
##n=int(input('enter numberv of elements:'))
##i=1
##while i<=n:
##     ano=int(input('enter admission number:'))
##     rno=int(input('enter roll number:'))
##     sname=input('enter name:')
##     marks=int(input('enter marks:'))
##     x=[rno,sname,marks]
##     d[ano]=x
##     i+=1
##for i in d:
##     print('ano',i)
##     n=d[i]
##     for j in n:
##          print(j)
##          

#wap to enter names of employes and their salaries as input and store them in a dictionary
#wap to count the number of times a ch appears in a gn string using a dictionary
##d={}
##n=int(input('enter number of them'))
##i=1
##while i<=n:
##     employee_id=int(input('enter employ id number:'))
##     name=input('enter name:')
##     salary=int(input('enter salary in rupees:'))
##     x=[name,salary]
##     d[employee_id]=x
##     i+=1
##for i in d:
##  print('employee_id',i)
##  n=d[i]
##  for j in n:
##    print('name\n salary','\t',j)

'''-----------------correct program-------'''    
d = {}
n = int(input('Enter number of employees:'))
i = 1
while i <= n:
    employee_id = int(input('Enter employee ID number:'))
    name = input('Enter name:')
    salary = int(input('Enter salary in rupees:'))
    x = [name, salary]
    d[employee_id] = x
    i += 1
##for i in d:
##    print('Employee ID:', i)
##    print('Name:', d[i][0])
##    print('Salary:', d[i][1])
search = input('Enter employee name to search:')

for i in d:
    if d[i][0] == search:
        print('Employee ID:', i)
        print('Employee Name:', d[i][0])
        print('Salary:', d[i][1])

          
