#This code is check whether two string are anagrams.

str1= input("Enter your first string:")
str2=input("Enter your second string:")

if sorted(str1.lower())==sorted(str2.lower())  :
	print("This is an anagram")
	
else:
	print("Not anagram")	
