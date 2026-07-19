# def sum(a,b):
#     total=a+b
#     return total
# a=sum(4,5)
# print(a)


# def Student(name,rollno,cgpa):
#     print(f"Name: {name} | RollNo: {rollno} | CGPA: {cgpa}")
# Student("Akhil",10,8)
# Student(rollno=7, cgpa=9, name="Avi")


# class Car:
#     def __init__(self,arg1,arg2):
#         self.model=arg1
#         self.color=arg2

#     def Details(self):
#         print(f"Model: {self.model} | Color: {self.color}")
# obj=Car("Alto","Blue")
# obj.Details()


# n=int(input())
# arr=list(map(int,input().split()))
# for i in range(len (arr)):
#     print(arr[i], end=" ")


# arr=[10,20,40,60]
# arr.append(50)
# print(arr)


# arr1=[1,2,3,4]
# arr2=[5,6,7]
# arr1.extend(arr2)
# print(arr1)
# print(arr2)


# arr1=[1,2,3,4]
# arr2=[5,6,7]
# arr1.extend("Hello")
# print(arr1)
# print(arr2)


# arr1=[1,2,3,4]
# arr2=[5,6,7]
# arr3=arr1+arr2
# print(arr1)
# print(arr2)
# print(arr3)


# arr1=[1,2,3,4]
# arr1.remove(4)
# print(arr1)


# arr1=[1,2,3,4,1,5,3,2,4,5,3,2]
# arr1.remove(5)
# print(arr1)


# arr1=[1,2,3,4,1,5,3,2,4,5,3,2]
# arr1.sort(reverse=True)
# print(arr1)


# arr1=[1,2,3,5,4,3,2,2]
# for val in sorted(arr1):
#     print(val,end=" ")


# arr1=[1,2,3,5,4,3,2,2]
# arr1.reverse()
# print(arr1)


# for val in reversed(arr1):
#     print(val, end=" ")
# print()
# print(arr1)


# arr=[10,20,30,40,50,60,70]
# print(arr[:])
# print(arr[2:])
# print(arr[:5])
# print(arr[3:7])
# print(arr[-4:])
# print(arr[:-5:-1])


# arr=[10,11,12,13,14,15]
# a=[x for x in arr if x%2==0]
# print(a)


#Dictionay : Storing Occurrence Count
# n=int(input())
# arr=list(map(int,input().split()))
# d=dict()
# for i in arr:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# for key in d:
#     print(key,d[key])


# n=int(input())
# arr=list(map(int,input().split()))
# d=dict()
# for i in arr:
#     d[i]=d.setdefault(i,0)+1
# for key in sorted(d.keys()):
#     print(key,d[key])


# Recursion: Sum of n natural numbers

# def SUM(n):
#     if n==1:
#         return 1
#     return SUM(n-1)+n
# n=int(input())
# res=SUM(n)
# print(res)


#nth fibonacci numbers: 
# def Fibo(n):
#     if n==0 or n==1:
#         return n
#     return Fibo(n-1)+Fibo(n-2)
# n=int(input())
# res=Fibo(n)
# print(res)


#Linked List Implementation: 
# class Node:

#     def __init__(self,value):
#         self.data=value
#         self.next=None

# class SinglyLinkedList:

#     def __init__(self):
#         self.head=None

#     def Insert_End(self,value):
#         newnode=Node(value)
#         if self.head==None:
#             self.head=newnode
#         else:
#             temp=self.head
#             while temp.next!=None:
#                 temp=temp.next
#             temp.next=newnode
        
#         def Insert_Begin(self,value):
#             newnode=Node(value)
#             if self.head==None:
#                 self.head=newnode
#             else:
#                 newnode.next=self.head
#                 self.head=newnode

#     def Print_List(self):
#         if self.head==None:
#             print("Empty List")
#         else:
#             temp=self.head
#             while temp:
#                 print(temp.data,end=" -> ")
#                 temp=temp.next
#             print("None")
# list1=SinglyLinkedList()
# while True:
#     print("0 - Exit")
#     print("1 - print list")
#     print("2 - insert end")
#     n=int(input())
#     if n==0:
#         break
#     elif n==1:
#         list1.Print_List()
#     elif n==2:
#         val=int(input("Enter the node value"))
#         list1.Insert_End(val)


#Stack

stack=[]
while True:
    print("0-Exit")
    print("1-Top Element")
    print("2-Push")
    print("3-Pop")
    print("4-Size")
    print("5-Is Empty")
    n=int(input())
    if n==0:
        break
    elif n==1:
        if stack:
            print("Top, stack[-1]")
        else:
            print("Empty")
    elif n==2:
        val=int(input("Enter the value"))
        stack.append(val)
        print(f"Pushed {val} into the stack")
    elif n==3:
        if stack:
            print(f"Popped {stack.pop()} from the stack")
        else:
            print("Stack underflow")
    elif n==4:    
        print(f" Size:{len(stack)}")
    elif n==5:
        if stack:
            print("stack is not empty")
            
        else:
            print("Stack is not empty")