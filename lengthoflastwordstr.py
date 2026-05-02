def lengthOfLastWord(s: str) -> int:
        arr=s.split()
        for i in arr:
            return len(arr[-1])
    
s=input("Enter a string: ")
print(lengthOfLastWord(s))