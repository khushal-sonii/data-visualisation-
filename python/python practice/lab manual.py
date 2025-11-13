# list = []
# n = int(input("Enter the no of subject"))
# num = 1
# while num<=n:
#     for i in range (n):
#         marks = int(input(f"Enter the marks of subject {num} : "))
#         list.append(marks)
#         num = num + 1
# print(list)
# print(f"Average marks obtained = {sum(list)/n}")


# fruites = ("apple","banana","oragne","grapes","pineapple")
# print(fruites[0])
# print(fruites[-1])

# set1 = {1,2,3,4,5}
# set2 = {2,3,5,1,6,7}
# print(f"difference{set1-set2}")
# print(f"intersection{set1.intersection(set2)}")
# print(f"union{set1.union(set2)}")

# cities = ["surat","mumbai","rajkot","bardoli"]
# cities.append("anand")
# cities.remove("mumbai")
# print(cities)

# student = {"name":"khushal","age":18,"marks":100,"city":"surat"}
# print("The keys are :")
# for keys in student.keys():
#     print(keys)
# print("The keys are :")
# for values in student.values():
#     print(values)

# print(f"Keys :{list(student.keys())}")
# print(f"Values :{list(student.values())}")

# student["city"] = "mumbai"
# print(student)


# list = [1,2,3,4,5,6,7,6,5,4,8,9,0]
# set = set(list)
# print(set)

# students = {
#     "Amit": [78, 82, 69],
#     "Neha": [90, 85, 88],
#     "Ravi": [60, 72, 65]
# }

# def get_grade(average):
#     if average >= 90:
#         return "A  (Excellent)"
#     elif average >= 80:
#         return "B  (Good)"
#     elif average >= 70:
#         return "C  (Average)"
#     elif average >= 60:
#         return "D  (Pass)"
#     else:
#         return "F  (Fail)"

# for key,values in students.items():
#     total_marks = sum(values)
#     avg_marks = total_marks/len(key)
#     grade = get_grade(avg_marks)

#     print(f"--- {key}'s Report ---")
#     print(f"   Marks: {values}")
#     print(f" Average: {avg_marks:.2f}") 
#     print(f"   Grade: {grade}")
#     print("------------------------\n")

# Make a dictionary to store item names and their quantities.
# Add a new item
# Update quantity of an existing item
# Remove one item
# Finally print all items with their quantities.

# inventory = {"pen":5,"eraser":2}
# def add_items():
#     print(f"The inventory contains items {inventory}")
#     n = int(input("enter the no of items you want to add :"))
#     for i in range (n):
#         item_name = input("Enter the item name :")
#         item_qty = input("Enter the quantity of item :")
#         inventory[item_name] = item_qty
#     print(f"\nSuccessfully updated! New inventory: {inventory}")

# def update_items():
#       print(f"The inventory contains items {inventory}")
#       upd_item = input("Enter the name of the product u want to update")
#       if upd_item in inventory:
#             upd_qty = int(input("enter new quentity :")) 
#             inventory[upd_item] = upd_qty
#             print(f"\nSuccessfully updated! New inventory: {inventory}")
#       else:
#             print("product not found")

# def remove_items():
#       print(f"The inventory contains items {inventory}")
#       del_item = input("enter the product u want to delete :")
#       if del_item in inventory:
#            del inventory[del_item]
#            print(f"Successfully deleted! New inventory: {inventory}")
#       else:
#             print("Item not found")
  
# while True:
      
#       print("--- Inventory Menu ---")
#       print("press 1. Add a new item\npress 2. Update quantity of an existing item \npress 3. Remove one item \npress 4. Finally print all items with their quantities.")
#       user = int(input("Press the no. (1, 2, 3 ,4): "))
#       if user == 1:
#         add_items()
#       elif user == 2:
#         update_items()

#       elif user == 3:
#          remove_items()

#       elif user == 4:
#          print(inventory)
#       elif user == 5:
#         print("\n👋 Exiting program... Goodbye!")
#         break
    
#       else:
#        print("Invalid option. Please choose 1, 2, or 3.")

# sentence = input("Enter the sentence : ")
# text =sentence.split()
# count = 0 
# words = {}
# for i in text :
#     if i in words:
#         words[i] += 1
#     else:
#         words[i] = 1

# print(f"Original sentence: '{sentence}'")
# print(f"Word counts: {words}")

# for i in range(5):
#     for j in range(0,i+1):
#         print("*",end="")
#     print("")

# with open("practice.txt","r") as f:
#    data = f.read()
# new_data = data.replace("Java","python")
# print(new_data)

# with open("practice.txt","w") as f:
#    f.write(new_data)
                                          
# def check_for_word(word):
#     with open("practice.txt","r") as f:
#         data = f.read()
#         if word in data:
#           print("found")
#         else:
#           print("not found")

# check_for_word("hello")

# def check_for_line(word):
#    data = True
#    line = 0
#    with open("practice.txt","r") as f:
#       data = f.read()
#       while data:
#          data = f.readline()
#          if (word in data):
#             print(line)
#          else:
#             print("Word not found")
#          line+=1
        

# def check_for_line(word):
#     line_number = 1
#     word_found = False
#     with open("practice.txt", "r") as f:
#         for line in f:
#             if word in line:
#               print(f"Found '{word}' on line {line_number}")
#               word_found = True
#               line_number += 1
        
#             if not word_found:
#               print(f"'{word}' was not found in the file.")        
            
# check_for_line("like")

# with open("practice.txt","r") as f:
#    data = f.read()
#    nums = data.split(",")
#    count = 0
#    for value in nums:
#       if(int(value)%2 == 0):
#          count += 1
#    print(count)


# while True:
#     name = input("Enter the name of person: ")
#     name_lower = name.lower()

#     if name_lower == "keshav":
#         print("yehh!! yeh hingoli hai....")
#         break
#     else:
#         print("he is good person")

# print("Loop finished.")

# with open("notes.txt","w") as f:
#     f.write("Hello my name is khushal soni and i am persuing B.Tech from SCET")

# words = 0
# with open("notes.txt","r") as f:
#     line = f.readlines()
#     print(line)
#     print(f"Total lines = {len(line)}")
#     for word in line:
#         print(word)
#         words_in_lines = word.split()
#         words += len(words_in_lines)
#         print(f"Total words = {words}")
    
# import numpy as np
# array = np.array([1,2,3,4,5])
# print(f"max : {np.max(array)}")
# print(f"min : {np.min(array)}")
# print(f"type : {type(array)}")
# print(f"sum: {np.sum(array)}")
# print(f"sum: {np.mean(array)}")
# print(array)

# name = input("Enter your name :")
# age = int(input("Enter your age "))

# with open("notes.txt","a") as f:
#     data = f.write(f"Name : {name} Age: {age}\n")

# import numpy as np
# arr1 = np.array([1,2,3])
# arr2 = np.array([4,5,6])

# print(f"Addition : {np.add(arr1,arr2)}")
# print(f"Substraction : {np.subtract(arr1,arr2)}")
# print(f"Multiplication : {np.multiply(arr1,arr2)}")
# print(f"Dot product : {np.dot(arr1,arr2)}")

# File Analyzer
# Read a text file and display:
# Total lines
# Total words
# Total characters
# Most frequent word

# with open("notes.txt","w") as f:
#     f.write("A harpy eagle sat high on her perch, enraptured in her surroundings.\n Her yellow eyes flicked onto movement below her with laser-like precision.\n She leaned perpendicular to the branch, her feathered crest raised in curiosity and she flexed her razor-sharp talons ready to dive into a kill swoop if the movement belonged to prey.\n She did not have to wait long as out from the foliage came a rat.\n In a flash her talons released, her wings caught air, and she dove with expert form down onto the rat.\n What she landed on though was not the ground or another branch but a leather-clad falconer's glove, the rat gripped firmly in its hand which released as the bird reached down for the rodent")
    
# with open("notes.txt","r") as f:
#     para = f.read()
#     words = len(para.split())
#     lines = len(para.splitlines())
#     char = len(para)
#     print(f"Number of characters {char}")
#     print(f"Number of lines {lines}")  
#     print(f"Number of words {words}")

# from collections import Counter
# count = Counter(para.split())
# count_word,freq = count.most_common(1)[0]
# print(f"Most frequent word {count_word} appered {freq} times")

# import numpy as np
# a = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# arr = a.reshape(3,4)
# print(arr)
# arr2 = np.array([1,2,3,4])
# result = arr+arr2
# print(result)
# import pandas as pd
# data = {
#     'StudentID': [101, 102, 103, 104, 105, 106, 107, 108],
#     'Name': ['Rohan', 'Priya', 'Amit', 'Sneha', 'Vikram', 'Pooja', 'Rahul', 'Meera'],
#     'Subject': ['Math', 'Science', 'Math', 'English', 'Science', 'Math', 'English', 'Science'],
#     'Marks': [85, 92, 78, 88, 95, 65, 72, 81],
#     'City': ['Mumbai', 'Delhi', 'Mumbai', 'Pune', 'Delhi', 'Pune', 'Mumbai', 'Delhi']
# }
# df = pd.DataFrame(data)
# print("DataFrame :")
# print(df)
# print(df[0:3])
# print(df.info())
# print(df["Name"])
# print(df[["Name","Marks"]])
# print(df[df["Marks"]>80])
# print(df[df["City"] == "Mumbai"])
# # print(df["Name","Subject"]) 
# print(df[(df["City"] == "Delhi") & (df["Marks"] <85)][["Name","Subject"]])
# print(df[(df["Subject"] == "Science") & (df["Marks"] <70)])
# print(df[(df["City"] == "Pune") | (df["Marks"]<85)])


# data = {
#     "name" : ["khushal","devraj","harshit","hingoli"],
#     "age" : [18,17,15,10],
#     "city" : ["surat","mumbai","rajkot","anand"]
# }

# identity = pd.DataFrame(data)
# print(identity)
# print(identity.head(2))
# print(identity.tail(1))
# print(identity.describe())
# print("info :")
# print(identity.info())

# marks = [80, 75, 90, 85, 70]
# series = pd.Series(marks)
# print(series.mean())
# print(series.min())
# print(series.max())


# data = {
#     "name" : ["khushal","devraj","harshit","hingoli"],
#     "age" : [18,17,15,10],
#     "city" : ["surat","mumbai","rajkot","anand"]
# }

# identity = pd.DataFrame(data)
# # print(identity["name"].to_string(index=False))
# print(identity)
# print(identity.loc[1,:])

# movie = pd.read_excel("INCOME TAX BALANCE SHEET.xlsx")
# print(movie)
# print(movie.shape)
# print(movie.head())
# print(movie.columns)
# print(movie.info())


# 1
# import pandas as pd
# movie = pd.read_csv("movie.csv")
# print(movie)
# print(80 * "-")
# print(f"The most common genre :{movie["genre"].mode()}")
# print(f"The highest-rated movie/song : {movie["rating"].max(),["title", "rating"]}") 
# print(f"{movie.groupby("genre")["rating"].mean()}")

# 2
# print(movie)
# print(movie.sort_values (by = "rating" ,ascending=False , inplace=True ))
# print(movie)
# print(movie.groupby("genre")["rating"].mean())

# # 3
# movie.to_csv("cleaned_data.csv", index=False)
# max_rating = movie["rating"].max()
# print(max_rating)
# print(movie.loc[movie["rating"] == max_rating])
# print(movie.loc[movie["rating"] == max_rating])

# highest_rated = movie.loc[movie["rating"] == max_rating, "title"]
# print(highest_rated)


# import matplotlib.pyplot as plt 
# x = [1,2,3,4,5,6,7]
# y = [12,34,67,89,54,12,99]
# fig, ax =  plt.subplots(1,3)
# ax[0].plot(x,y, color = "red" , marker = "o")
# ax[0].set_title("line chart")
# plt.grid()

# ax[1].bar(x,y)
# ax[1].set_title("bar chart")

# ax[2].hist(x)
# ax[2].set_title("histogram")
# plt.tight_layout()

# plt.show()

# import matplotlib.pyplot as plt
# year = [2020,2021,2022,2023,2024,2025]
# marks = [100,85,36,98,54,69]
# plt.plot(year,marks, color = "k", marker = "h")
# plt.grid()
# plt.show()

# import numpy as np
# num = np.random.rand(100)
# print(num)
# plt.hist(num, bins=20, edgecolor='black', alpha=0.7)
# plt.title('Histogram of 100 Random Numbers (Normal Distribution)')
# plt.xlabel('Value')
# plt.ylabel('Frequency')
# plt.grid(axis='y', linestyle='--', alpha=0.7)

# plt.show()

# import pandas as pd
# movie = pd.read_csv("movie.csv")
# print(movie)
# avg_rating = movie.groupby("genre")["rating"].mean()
# print(avg_rating)
# avg_rating.plot(kind="bar", color = "skyblue" , edgecolor = "black")
# plt.title("Average Rating per Genre")
# plt.xlabel("Genre")
# plt.ylabel("Average Rating")
# plt.xticks(rotation=90)
# for i, value in enumerate(avg_rating):
#     plt.text(i, value + 0.02, round(value, 2), ha='center', fontsize=10, color='black')

# plt.tight_layout()
# plt.show()

# import pandas as pd
# movie = pd.read_csv("movie.csv")
# print(movie)
# total_song = movie.groupby("artist")["title"].count()
# print(total_song)
# total_song.plot(kind="bar", color = "skyblue" , edgecolor = "black")
# for i, value in enumerate(total_song):
#     plt.text(i, value + 0.02, round(value, 2), ha='center', fontsize=10, color='black')
# plt.tight_layout()
# plt.show()


# import pandas as pd
# import matplotlib.pyplot as plt
# movie = pd.read_csv("movie.csv")
# movies_per_year = movie.groupby("year")["title"].count()
# # plt.figure(figsize=(10, 4))
# plt.subplot(1, 2, 1)
# plt.plot(movies_per_year.index, movies_per_year.values, marker='o', color='orange')
# plt.title("Movies Released per Year")
# plt.xlabel("Year")
# plt.ylabel("Count")
# plt.grid(True)

# plt.subplot(1, 2, 2)
# plt.pie(genre_count, labels=genre_count.index, autopct="%1.1f%%", startangle=140)
# plt.title("Genre Distribution")

# plt.tight_layout()
# plt.show()

(125,8)
(335,6.5)(380,6)(412,5.5)(420,4.5)(430,4)(445,3)(450,2.5   )

