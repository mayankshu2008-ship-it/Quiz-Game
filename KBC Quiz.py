def input_answer():
    return input('Enter your answer:A/B/C/D:').upper() 


questions = ('What is the capital of India?', 'How many minutes does a football match last?', 'How many union territories are there in India?', 'Which is the world\'s largest river?', 'What is the total number of countries in the world?', 'Which country has the most world cup wins in football?', 'By how many centimeters the hight of Mount Everest is increasing every year?', 'Who is known as the Iron Man of India?', 'In which year the constitution of India was adopted?', 'What was the books name written by Hitler?', 'Which country is largest producer of coffee in the world?', 'When is the National Hindi Diwas celebrated?', 'The "Doomsday Clock," maintained by the Bulletin of the Atomic Scientists, currently symbolizes the risk of global catastrophe. What specific event initially prompted its creation in 1947?','Which ancient civilization is credited with the invention of the first known writing system, cuneiform?')
options = ('A. New Delhi\nB. Mumbai\nC. Kolkata\nD. Chennai', 'A. 60 minutes\nB. 90 minutes\nC. 120 minutes\nD. 30 minutes', 'A. 7\nB. 8\nC. 9\nD. 10', 'A. Amazon\nB. Nile\nC. Yangtze\nD. Mississippi', 'A. 193\nB. 195\nC. 197\nD. 199', 'A. Germany\nB. Brazil\nC. Italy\nD. Argentina', 'A. 2 centimeters\nB. 4 centimeters\nC. 6 centimeters\nD. 8 centimeters', 'A. Mahatma Gandhi\nB. Jawaharlal Nehru\nC. Sardar Vallabhbhai Patel\nD. Subhas Chandra Bose', 'A. 1947\nB. 1950\nC. 1952\nD. 1955', 'A. Mein Kampf\nB. The Art of War\nC. The Prince\nD. The Republic', 'A. Brazil\nB. Vietnam\nC. Colombia\nD. Ethiopia', 'A. 14 September\nB. 15 September\nC. 16 September\nD. 17 September', 'A. The first successful detonation of an atomic bomb\nB. The end of World War II\nC. The signing of the United Nations Charter\nD. The beginning of the Cold War', 'A. Egyptians\nB. Sumerians\nC. Babylonians\nD. Assyrians')
answers = ('A. New Delhi', 'B. 90 minutes', 'B. 8', 'B. Nile', 'B. 195', 'B. Brazil', 'C. 4 centimeters', 'A. Sardar Vallabhbhai Patel', 'B. 1950', 'A. Mein Kampf', 'A. Brazil', 'A. 14 September', 'A. The first successful detonation of an atomic bomb', 'B. Sumerians') 
money = ('1000', '2000', '3000', '5000', '10000', '20000', '40000', '80000', '160000', '320000', '640000', '1250000', '2500000', '5000000')
print('Welcome to KBC!')
print('You will be asked 14 questions and you have to answer them correctly to win the game.')
print('Here are the questions:')
for i in range(len(questions)):
    print(questions[i])
    print(options[i])
    user_answer = input_answer()
    if user_answer == answers[i][0]:
        print('Correct answer!')
        print('You have won Rs.', money[i])
        if user_answer != 'A' and user_answer != 'B' and user_answer != 'C' and user_answer != 'D':
            print('Invalid Input! Please enter A, B, C or D only.')
            exit()

    else:
        if user_answer != 'A' and user_answer != 'B' and user_answer != 'C' and user_answer != 'D':
            print('Invalid Input! Please enter A, B, C or D only.')
            exit()

        print('Incorrect answer! The correct answer is:', answers[i])
        print('You have won Rs.', money[i-1] if i > 0 else '0')
        exit()
if money == '5000000':
    print('Congratulations! You have won the game and Rs. 5000000!')
    exit()

        


    

