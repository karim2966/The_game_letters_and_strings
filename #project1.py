#project1
# import2
import random
import string
small_letter=string.ascii_lowercase
capital_letter=string.ascii_uppercase
number=string.digits
digits="!?,.#"
sum=small_letter+capital_letter+number+digits
# Ask the number of questions
number_question=int(input("please enter the maimum number of question:\n"))
while(number_question<=0):
    number_question=int(input("the number of questions should be an integer>0,plase enter it again:\n "))
# Enter the characteristic characters
information1=input("""please enter your name<first name and last name> and your  id number and---- with a spase between eash part <accept chars: A-Z a-z 0-9 and (!?,.#)
tenterd text should contain at least 6 of accepted chars: """)
information2=""
for x in information1:
    if x in small_letter or x in capital_letter or x in number or x in digits:
        if x not in information2:
            information2+=x
# ENsurethat the distinctive chraracters are longer than
while (len(information2)<6):
    print("should you to tenterd text contain at least 6 of accepted chars" )
    information1=input("""please enter your name<first name and last name> and your  id number and---- with a spase between eash part <accept chars: A-Z a-z 0-9 and (!?,.#)
    tenterd text should contain at least 6 of accepted chars: """)
    information2=""
    for x in information1:
        if x in small_letter or x in capital_letter or x in number or x in digits:
            if x not in information2:
                information2+=x
print(f"your full name and id and...:{information1}")
print(f" Distinct chars are : {information2}")
# ENTER the length of the matrix and make sure .
string1=[" "]*number_question
string2=[" "]*number_question
marks=[" "]*number_question
input_user4=[" "]*number_question
input_user5=[" "]*number_question
input_user6=[" "]*number_question
answer1=[" "]*number_question
answer2=[" "]*number_question
answer3=[" "]*number_question

for i in range(number_question):
    print(f"question{i+1}")
    counter_of_chars=int(input("please.Enter the valuable value between (10,30):"))
    while(counter_of_chars<10 or counter_of_chars>30):
        print("________________________________________________________________________________")
        counter_of_chars=int(input("please.Enter the valuable value between (10,30):"))
    # //Generating two random series.
    snake1=random.choices(sum,k=counter_of_chars)
    snake2=random.choices(sum,k=counter_of_chars)
    a_string1="".join(snake1)
    a_string2="".join(snake2)
    #                              //Storage of matrices and answers
    # Correct answers
    counter1=0
    counter2=0
    counter3=0
    for f in information2:
        for b in a_string1:
            if f==b:
                counter1+=1
    for t in information2:
        for j in a_string2:
            if t==j:
                counter2+=1
    for g in a_string1:
        for v in a_string2:
            if g==v:
                counter3+=1
    #input user /ask user questions 
    print(f"question{i+1} slice1")
    print(f"distinct chars are:  {information2} " )
    print(f"The first randomly generated series")
    print(a_string1)
    input_user1=int(input("Determine the number of distinct characters in the first string & To ignore the revelation, type ignore enter 101 \n"))
    print(f"question{i+1} slice2")
    print("The second randomly generated series")
    print(a_string2)
    input_user2=int(input("Determine the number of distinct characters in the secondd string  & To ignore the revelation, type ignore enter 101\n"))
    print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_")
    print(f"question{i+1} slice3")
    print(f"The first randomly generated series:{a_string1}")
    print(f"The second randomly generated series:{a_string2}")
    input_user3=int(input("Determine the number of characters present in the two randomly generated strings\n(these characters do not necessarily have to be distinct characters) & To ignore the revelation, type ignore enter 101\n"))
    # تصحيح
    mark=0
    if input_user1==counter1:
        mark+=1
    elif input_user2==counter2:
        mark+=1
    elif input_user3==counter3:
        mark+=1
    #Storage of matrices and answers
    string1[i]=a_string1
    string2[i]=a_string2
    marks[i]=mark
    input_user4[i]=input_user1
    input_user5[i]=input_user2
    input_user6[i]=input_user3
    answer1[i]=counter1
    answer2[i]=counter2
    answer3[i]=counter3
def fun1(string1,string2):
    for u in range(number_question):
        print(f"questions {(1 + u)}")
        print(f"The first generated string {(1 + u)}:{string1[u]}")
        print(f"The second generated string {(1 + u)}:{string2[u]}")
def fun2(marks):
    plus=0
    for j in marks:
        if j==0:
            plus+=1
    print(f"the number of wrong questions is :{plus}")
def fun3(marks):
    plus=0
    for j in marks:
        if j==3:
            plus+=1
    print(f"the number of right questions is :{plus}")
def fun4(marks):
    plus=0
    for j in marks:
        if j==1 or j==2:
            plus+=1
    print(f"the number of relatively correct questions is :{plus}")
def fun5(answer1, answer2, answer3, input_user4,input_user5 , input_user6,marks):
    for t in range(number_question):

        print(f"quetions{(1 + t)}")
        print(f" question answer({(t + 1)})section One:|{input_user4[t]}| The correct answer to the question:|{answer1[t]}|")
        if (input_user4[t] == 101):
            print("You ignored the question and it was recorded as an incorrect answer")
        print(f" question answer({(t + 1)})section One:|{input_user5[t]}| The correct answer to the question:|{answer2[t]}|")
        if (input_user5[t] == 101):
            print("You ignored the question and it was recorded as an incorrect answer")
        print(f" question answer({(t + 1)})section One:|{input_user6[t]}| The correct answer to the question:|{answer3[t]}|")
        if (input_user6[t] == 101):
            print("You ignored the question and it was recorded as an incorrect answer")
        if (marks[t]==3):
            print("your answer is completely correct")
        elif (marks[t] == 0 or marks[t] == 1 or marks[t]==2):
            print("your answer is not  completely correct ")
        print("_______________________________________________________________________________________________________________________")

k=True
while(k==True):

    print("_____________________________________________________________________________________________________________________________")
    print("view the randomly generated chains for each question,type 1");
    print("view the number of wrong answers,type 2")
    print("view the number of right  answers,type 3")
    print("view the number of relatively correct answers,type 4")
    print("view your answer to the correct questions and answers for eash question and whether your answer is fully true, type 5")
    print("Exit option to exit the options display and exit the program")
    y = input()    
    print("_____________________________________________________________________________________________________________________________")
    if y=="1":
        fun1(string1,string2)
    elif y=="2":
        fun2(marks)
    elif y=="3":
        fun3(marks)
    elif y=="4":
        fun4(marks)
    elif y=="5":
        fun5(answer1, answer2, answer3, input_user4,input_user5 , input_user6,marks)
    elif(y.lower()=="exit"):
        print("thank you")
        break

   










   














