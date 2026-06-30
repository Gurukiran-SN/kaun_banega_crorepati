questions = [
    ["Which is the largest internal organ in the human body?", "Heart", "Brain", "Liver", "Stomach", 3],
    ["Which planet is known as the Red Planet?", "Venus", "Mars", "Jupiter", "Mercury", 2],
    ["Who wrote the book Wings of Fire?", "Ruskin Bond", "R.K. Narayan", "Jawaharlal Nehru", "Dr. A.P.J. Abdul Kalam", 4],
    ["What is the standard duration of a full professional football match?", "80 minutes", "90 minutes", "100 minutes", "120 minutes", 2],
    ["Which is the smallest state in India by land area?", "Goa", "Sikkim", "Kerala", "Tripura", 1],
    ["Which is the largest desert in the world?", "Sahara Desert", "Gobi Desert", "Kalahari Desert", "Antarctic Desert", 4],
    ["Who is the founder of Microsoft?", "Bill Gates", "Steve Jobs", "Mark Zuckerberg", "Elon Musk", 1],
    ["Which is the longest river in the world?", "Amazon River", "Nile River", "Yangtze River", "Mississippi River", 2],
    ["Who painted the Mona Lisa?", "Leonardo da Vinci", "Pablo Picasso", "Vincent van Gogh", "Michelangelo", 1],
    ["Which is the largest mammal in the world?", "Elephant", "Blue Whale", "Giraffe", "Hippopotamus", 2],
    ["Who is known as the Father of the Nation in India?", "Mahatma Gandhi", "Jawaharlal Nehru", "Subhas Chandra Bose", "Bhagat Singh", 1],
    ["Which is the largest ocean in the world?", "Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean", 4],
    ["Who is the current Prime Minister of India?", "Narendra Modi", "Rahul Gandhi", "Amit Shah", "Arvind Kejriwal", 1],
    ["Which is the tallest mountain in the world?", "Mount Everest", "K2", "Kangchenjunga", "Lhotse", 1],
    ["Who is the author of the Harry Potter series?", "J.K. Rowling", "Stephen King", "George R.R. Martin", "Agatha Christie", 1],
    ["Which is the largest country in the world by land area?", "Russia", "Canada", "China", "United States", 1]
]

# prize levels for each question (must match number of questions)
levels = [1000, 2000, 3000, 4000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 5000000, 10000000]

option_map = {'A': 1, 'B': 2, 'C': 3, 'D': 4}

for i in range(len(questions)):
    question = questions[i]
    print(f"Question for {levels[i]} is here:")
    print(f"Q. {question[0]}")
    print(f"A. {question[1]}")
    print(f"B. {question[2]}")
    print(f"C. {question[3]}")
    print(f"D. {question[4]}")
    reply = input("Enter your answer (A, B, C, or D): ").strip().upper()
    chosen = option_map.get(reply)
    if chosen is None:
        print("Invalid option. Please enter A, B, C, or D.")
        break
    if chosen == question[5]:
        print(f"Congratulations! You have won {levels[i]} rupees and do you want to quit playing? (quit)")
        select = input().strip().lower()
        # guaranteed money milestones (if any)
        if select == "quit":
            print(f"You have chosen to quit the game and your home taken money is {levels[i]}.")
            break
        # elif select == "no":
          #   print("You have chosen to continue playing and you will be playing for the next question.")
            # continue
        if i == 4:
            money = 5000
            print(f"Congratulations! You have won {money} rupees and these are your safe zone levels.")
        if i == 10:
            money = 320000
            print(f"Congratulations! You have won {money} rupees and these are your safe zone levels.")
        if i == 15:
            money = 10000000
            print(f"Congratulations! You have won {money} rupees and now you are crorepati")
        else:
            money = levels[i]
            print(f"total money you have won is {money} rupees.")
    else:
        print("Sorry, that's incorrect. Better luck next time!")
        break

        
        


print(f"Your total home taken money is {money} rupees.")

    

    



