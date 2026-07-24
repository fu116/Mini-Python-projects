print("welcome to my computer quize !")
# result=[]
playing=input("Do you want to play?  ").lower()

if playing != "yes" :
      quit()

print("Okay lets play 😊 :  ")
score=0

answer=input("what does CPU stand for: ").lower()
if answer == "central processing unit":
   print('Correct! 🎉') 
   score+=1
else:
   print("Incorrect! 😢")
 
       
answer=input("what does GPU stand for: ").lower()
if answer == "graphics processing unit":
   print('Correct! 🎉') 
   score+=1
else:
   print("Incorrect! 😢")
       
answer=input("what does RAM stand for: ").lower()
if answer == "random access memory":
   print('Correct! 🎉') 
   score+=1
else:
   print("Incorrect! 😢")
       
answer=input("what does PSU stand for: ").lower()
if answer == "power supplay unit":
   print('Correct! 🎉') 
   score+=1
else:
   print("Incorrect! 😢")
       
# print(f"you have got {len(result)} questions correct")
print(f"you got {score} questions correct! 👏")
print(f"you got {int ((score * 100)/ 4 )} %.")