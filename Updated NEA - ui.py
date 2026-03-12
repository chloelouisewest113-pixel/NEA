#Imports

import nltk
import random 
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import sqlite3
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

#Subroutines

def text_pre_processing():

    #Open and read the text file 
    
    print("Thank you for choosing to use my text processing program! Please add your txt file.")

    print("Please input the name of your file followed by .txt")

    text = ""
    
    while text == "":
        try:
            text = open(input()).read().lower()
        except FileNotFoundError:
            print("Directory / file not found")
    print("Thank you!")

#Remove 'stopwords' - words that are commonly used and unimpactful (eg. and, it , is, a, an) ect

    print("Checking libraries are up-to-date...")

    nltk.download('stopwords')
    nltk.download('punkt_tab')

    print("Complete!")
    
    s_words = set(stopwords.words('english'))
    words = word_tokenize(text)
    wordsFiltered = []

    for w in words:
        if w not in s_words:
            wordsFiltered.append(w)

    return wordsFiltered
    

def semantic_fields_original(contents):
    
    #Semantic Field of Love 
    love_counter = 0
    love = ["love", "affection", "passion", "desire", "devotion", "adoration", "infatuation", "tenderness", "intimacy",
    "fondness", "romance", "enchantment", "sweetheart", "beloved", "longing", "warmth", "admiration", "attraction", "flirtation", "courtship"]

    #Semantic Field of Death 
    death_counter = 0
    death = ["death", "dying", "demise", "passing", "expiration", "end", "fatality", "mortality", "loss", "grief", "mourning", "sorrow",
    "bereavement", "tomb", "grave", "coffin", "corpse", "remains", "afterlife", "spirit", "ghost", "decay", "perish", "extinction", "obituary"]

    #Semantic Field of Life 
    life_counter = 0
    life = ["life", "existence", "vitality", "growth", "birth", "creation", "energy", "spirit", "animation", "survival", "flourishing", "thriving",
    "renewal", "vigor", "consciousness", "living", "organism", "nature", "evolution", "beginnings", "spark", "heartbeat", "wellness", "health", "sustenance"]

    #Semantic Field of Violence / Conflict
    violence_counter = 0
    violence = ["violence", "aggression", "conflict", "assault", "attack", "brutality", "force", "harm", "rage", "cruelty", "hostility", "combat", "war",
    "destruction", "upheaval", "turmoil", "threat", "intimidation", "oppression", "clash", "riot", "invasion", "domination", "retaliation", "sabotage"]

    #Semantic Field of Nature
    nature_counter = 0
    nature = ["nature", "wilderness", "forest", "meadow", "river", "ocean", "mountain", "valley", "sky", "earth", "soil", "flora", "fauna", "wildlife",
    "ecosystem", "landscape", "climate","weather", "season", "sunlight", "rainfall", "breeze", "horizon", "habitat", "terrain"]

    #Semantic Field of Emotions
    emotions_counter = 0
    emotions = [ "happiness", "joy", "sadness", "anger", "fear", "surprise", "disgust", "love", "hope", "anxiety", "calm", "excitement",
        "frustration", "envy", "pride", "shame", "guilt", "relief", "compassion", "empathy", "disappointment", "awe", "contentment", "loneliness","curiosity"]

    #Calculate each word which aligns with each semantic field
    for i in range (len(contents)):
        for j in range (len(love)):
            if contents[i] == love[j]:
                love_counter += 1
                
    for i in range (len(contents)):
        for j in range (len(death)):
            if contents[i] == death[j]:
                death_counter += 1  
                
    for i in range (len(contents)):
        for j in range (len(life)):
            if contents[i] == life[j]:
                life_counter += 1
                
    for i in range (len(contents)):
        for j in range (len(violence)):
            if contents[i] == violence[j]:
                violence_counter += 1            
                
    for i in range (len(contents)):
        for j in range (len(nature)):
            if contents[i] == nature[j]:
                nature_counter += 1
                
    for i in range (len(contents)):
        for j in range (len(emotions)):
            if contents[i] == emotions[j]:
                emotions_counter += 1
                
    #Bubble sort the counters 
    counter_list = [[["Love"],[love_counter]], [["Death"],[death_counter]], [["Life"],[life_counter]], 
    [["Violence"],[violence_counter]], [["Nature"],[nature_counter]], [["Emotions"],[emotions_counter]]]

    def bubble_sort(list):
        n = len(counter_list)
        for i in range(n):
            for j in range(0, n - i - 1):
                if list[j][1] > list[j + 1][1]:
                    list[j], list[j + 1] = list[j + 1], list[j]
        return list


    ordered_list = bubble_sort(counter_list)
    

    #Display semantic field findings
    if ordered_list[5][1] == 0:
        print("Your text included no words which correlated with any of the set semntic fields.")
    else:
        print("Your test most likely has a semantic field of", ordered_list[5][0], "as", ordered_list[5][1], "words from your text matched the semantic field.")
        print("If your text has less than 3 matches... - this means the likelyhood of having a semantic field is significantly lowered.")
        print("The other Semantic Fields and their number of matches are:")
        for i in range(len(ordered_list)):
            print(ordered_list[i][0], ":", ordered_list[i][1])


def semantic_fields(contents):

    print("Would you like to upload your own semantic field word banks? Y/N")
    answer = input()
    if answer == "Y":
        print("Input the text file for the love semantic field:")
        love_file = input()
        print("Input the text file for the death semantic field:")
        death_file = input()
        print("Input the text file for the life semantic field:")
        life_file = input()
        print("Input the text file for the violence semantic field:")
        violence_file = input()
        print("Input the text file for the nature semantic field:")
        nature_file = input()
        print("Input the text file for the love semantic field:")
        emotions_file = input()
        
    elif answer == "N":
        love_file = 'love.txt'
        death_file = 'death.txt'
        life_file = 'life.txt'
        violence_file = 'violence.txt'
        nature_file = 'nature.txt'
        emotions_file = 'emotions.txt'


 
    #Semantic Field of Love 
    love_counter = 0
    love_str = open(love_file).read().lower()
    love = []
    for w in love_str:
        love.append(w)

    #Semantic Field of Death 
    death_counter = 0
    death_str = open(death_file).read().lower()
    death = []
    for w in death_str:
        death.append(w)

    #Semantic Field of Life 
    life_counter = 0
    life_str = open(life_file).read().lower()
    life = []
    for w in life_str:
        life.append(w)

    #Semantic Field of Violence / Conflict
    violence_counter = 0
    violence_str = open(violence_file).read().lower()
    violence = []
    for w in violence_str:
        violence.append(w)

    #Semantic Field of Nature
    nature_counter = 0
    nature_str = open(nature_file).read().lower()
    nature = []
    for w in nature_str:
        nature.append(w)

    #Semantic Field of Emotions
    emotions_counter = 0
    emotions_str = open(emotions_file).read().lower()
    emotions = []
    for w in emotions_str:
        emotions.append(w) 

    #Calculate each word which aligns with each semantic field
    for i in range (len(contents)):
        for j in range (len(love)):
            if contents[i] == love[j]:
                love_counter += 1
                
    for i in range (len(contents)):
        for j in range (len(death)):
            if contents[i] == death[j]:
                death_counter += 1  
                
    for i in range (len(contents)):
        for j in range (len(life)):
            if contents[i] == life[j]:
                life_counter += 1
                
    for i in range (len(contents)):
        for j in range (len(violence)):
            if contents[i] == violence[j]:
                violence_counter += 1            
                
    for i in range (len(contents)):
        for j in range (len(nature)):
            if contents[i] == nature[j]:
                nature_counter += 1
                
    for i in range (len(contents)):
        for j in range (len(emotions)):
            if contents[i] == emotions[j]:
                emotions_counter += 1
                
    #Bubble sort the counters 
    counter_list = [[["Love"],[love_counter]], [["Death"],[death_counter]], [["Life"],[life_counter]], 
    [["Violence"],[violence_counter]], [["Nature"],[nature_counter]], [["Emotions"],[emotions_counter]]]

    def bubble_sort(list):
        n = len(counter_list)
        for i in range(n):
            for j in range(0, n - i - 1):
                if list[j][1] > list[j + 1][1]:
                    list[j], list[j + 1] = list[j + 1], list[j]
        return list


    ordered_list = bubble_sort(counter_list)
    

    #Display semantic field findings
    if ordered_list[5][1] == 0:
        print("Your text included no words which correlated with any of the set semntic fields.")
    else:
        print("Your test most likely has a semantic field of", ordered_list[5][0], "as", ordered_list[5][1], "words from your text matched the semantic field.")
        print("If your text has less than 3 matches... - this means the likelyhood of having a semantic field is significantly lowered.")
        print("The other Semantic Fields and their number of matches are:")
        for i in range(len(ordered_list)):
            print(ordered_list[i][0], ":", ordered_list[i][1])

    print("Would you like this displayed as a pie chart? Y/N")
    answer = input()
    if answer == "Y":
        display_as_pie_chart(ordered_list)
            
def display_as_pie_chart(list):

    labels = []
    sizes = []
    total = 0

    for k in range(len(list)):
        total = total + int(list[k][1])
       
    
    for i in range(len(list)):
        labels.append(list[i][0])
        sizes.append((list[i][1]/total)* 100)
                   
    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels,autopct='%1.1f%%')
    plt.show()

def dialect_identify(content):
    
    #British Spelling List
    British = ["colour", "favourite", "honour", "neighbour", "odour", "labour", "valour", "humour", 
    "armour", "candour", "clamour", "harbour", "rumour", "organise", "realise", "recognise", "authorise", 
    "apologise","capitalise", "civilise", "finalise", "generalise", "globalise","ionise", "legalise", 
    "mechanise", "modernise", "naturalise","neutralise", "prioritise", "theorise", "centre", "metre", "fibre",
    "litre", "manoeuvre", "sombre", "theatre", "catalogue", "dialogue", "analogue", "prologue", "monologue",
    "traveller", "cancelling", "cancelled", "modelling", "modelled","fuelling", "fuelled", "kidnapper", "kidnapping",
    "jewellery", "pyjamas", "tyre", "kerb", "draught", "programme","cheque", "plough", "paediatric", "aesthetic",
    "moustache", "grey", "aluminium", "mould", "smoulder", "ageing","defence", "offence", "licence", "pretence",
    "mould", "moulding", "moulded", "enrol", "enrolment","skilful", "wistful", "graceful","axe", "cox", "criss-cross",
    "practice"]

    #American Spellings List 
    American = [ "color", "favorite", "honor", "neighbor", "odor", "labor", "valor", "humor", "armor", 
    "candor", "clamor", "harbor", "rumor", "organize", "realize", "recognize", "authorize", "apologize",
    "capitalize", "civilize", "finalize", "generalize", "globalize","ionize", "legalize", "mechanize", 
    "modernize", "naturalize", "neutralize", "prioritize", "theorize", "center", "meter", "fiber", "liter",
    "maneuver", "somber", "theater", "catalog", "dialog", "analog", "prolog", "monolog", "traveler", "canceling", 
    "canceled", "modeling", "modeled", "fueling", "fueled", "kidnaper", "kidnaping", "jewelry", "pajamas", 
    "tire", "curb", "draft", "program", "check", "plow", "pediatric", "esthetic", "mustache",
    "gray", "aluminum", "mold", "smolder", "aging", "defense", "offense", "license", "pretense",
    "mold", "molding", "molded", "enroll", "enrollment","skillful", "wistful", "graceful", "ax", "cox", "crisscross",
    "practice"]

    #Compare between American and British English 
    British_spellings = 0
    American_spellings = 0

    for j in range(len(content)):
        for i in range(len(British)): 
            if content[j] == British[i]:
                British_spellings += 1
                
    for j in range (len(content)):
        for i in range (len(American)):
            if content [j] == American [i]:
                American_spellings += 1
                
    #Return the answer = depends on the one with the most spellings         
    if British_spellings > American_spellings:
        print("It is most likely that this text has been written using British English")
        print (British_spellings, "matched the British spelling of the word(s)")
        
    elif American_spellings == British_spellings and British_spellings >=1:
        print("The text had an equal number of uses of both American and British English spellings. The result is inconclusive.")
        
    elif American_spellings + British_spellings == 0:
        print("The text didn't contain any words which are spelt differntly in American English vs British English. The results is void. ")
        
    else: 
        print("It is most likely the text has been written in American English ")
        print(American_spellings, "matched the American spelling of the word(s)")

def word_frequency(contents):
    
    #Count the frequency of each word and add to the dictionary
    word_freq = {}

    for word in contents:
        if word not in word_freq:
            word_freq[word] = 1
        else:
            word_freq[word] += 1

    print(word_freq)
            
    #Sort the dictionary in decendingorder
    sorted_dict = dict(sorted(word_freq.items(), key=lambda item: item[1], reverse = True))
    
    #Make list of the 10 most common words
    most_common = []
    most_common.append(sorted_dict)
        
    #Print the most common words
    print("The top 10 most common words are...")
    for i in range(10):
        print(i+1,".", most_common[0][i])


def language_detect(contents):
    
    #Imports
     from langdetect import detect
     from langdetect import DetectorFactory
     DetectorFactory.seed = 0

    #Explain the format of response
     print("The program will return the most likely langauge. It will return this infomation in the format:")
     print("[lanaguage, probability]. Please use the following table showing the 2 letter codes with their corresponding lanaguage:")

     for i in range(2):
         print("")
     
    #Langauge code -> langauge conversions
     print("ar = Arabic,  cs = Czech,  da = Danish,  en	= English, et = Estonian,  fi = Finnish,  fr = French,  de = German,  el = Greek")
     print("he = Hebrew,  hu = Hungarian,  it = Italian,  lv = Latvian,  lt = Lithuanian,  no = Norwegian,  fa = Persian,  pl = Polish")
     print("pt = Portuguese,  ro = Romanian,  ru = Russian,  sk = Slovak,  es = Spanish,  sv = Swedish")

     print("The program belives that", detect(str(contents)), "is the most likely language")

def word_cloud(contents):
    
    #Imports
    from wordcloud import WordCloud
    import matplotlib.pyplot as plt
    import numpy as np

    #Turns the list of words into a string and removes any symbols 
    string = ""
    for i in range(len(contents)):
        if str(contents[i]).isalpha() == True:
            string = string + contents[i]
            string = string + ","

    # Create the wordcloud object
    wordcloud = WordCloud(width=480, height=480, margin=0).generate(string)

    # Display the generated image:
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis("off")
    plt.margins(x=0, y=0)
    plt.show()

def create_tables():
    #Create User Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS User(
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        forename TEXT,
        surname TEXT
    );
    ''')
    conn.commit()
    #Create Text table 
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Text (
        text_id INTEGER PRIMARY KEY AUTOINCREMENT,
        textfile TEXT,
        complete TEXT,
        user_id INTEGER,
        FOREIGN KEY (user_id) REFERENCES User(user_id)
    );
    ''')
    conn.commit()

def add_data_to_database(userID):
    #Adding text data to the database
    #Generate textID
    user_id_input= userID
    text_id_random = random.randint(1000,9999)
   
    #Take text information from user
    print("What is the filename? - format required = string.txt")
    textfile_input = input()

    print("Have you finsihed with this file")
    print("Y/N")
    answer = input()
    if answer == "Y":
        print("Marked as complete")
    complete_input = answer
    #Add the text data to the database
    cursor.execute('''
        INSERT INTO Text (text_id, textfile, complete, user_id)
        VALUES (?, ?, ?, ?);
        ''', (text_id_random, textfile_input, complete_input, user_id_input))
    conn.commit()

def add_user_to_database():
    #Add user to the database
    #Take user infomation
    print("What is your forname?")
    forname_input = input()
    print("What is your surname?")
    surname_input = input()
    user_id_random = random.randint(1000,9999)
    print("Your userID =", user_id_random)
    print("Please remember this for future use")
    #Add user to database
    cursor.execute('''
        INSERT INTO User (user_id, forename, surname)
        VALUES (?, ?, ?);
        ''', (user_id_random, forname_input, surname_input))
    conn.commit()
    #Confirm addition to database
    print("User sucessfully added.")

def create_ui():
    #Create user interface using TK Inter 
    window = Tk()
    window.minsize(400, 300)
    window.title("Saved data")

    mainFrame = Frame(window, bg="#d2e0f7", width=375, height=275, bd=3)
    mainFrame.pack(fill=BOTH)

    window.columnconfigure(0, weight=1, minsize=375)
    window.rowconfigure(0, weight=1, minsize=275)


def onClickClose(newWindow):
    #Destroy window 
    window.destroy()    

def display_user_data(userID):
#Display user data
    UserID = (userID,)
    cursor.execute('SELECT * FROM User Where user_id = ?;', UserID)
    user_files = cursor.fetchall()
    print("User Infomation")
    for i in range (len(user_files)):
        print( i,")","UserID =", user_files[i][0], "Forname =", user_files[i][1], "Surname =", user_files[i][2])
      
def display_text_data(userID):
#Display text data    
    UserID = (userID,)
    cursor.execute('SELECT * FROM Text Where user_id = ?;', UserID )
    user_files = cursor.fetchall()
    print("Text Infomation")
    for i in range (len(user_files)):
        print( i,")","TextID =", user_files[i][0], "FileName =", user_files[i][1], "Complete =", user_files[i][2])
    #Add empty lines to make display clearer 
    for i in range(3):
            print("")

def update_text_data(userID):
    display_text_data(userID)
    print("Which text would you like to mark as complete?")
    print("Enter the textID")
    textid = int(input())

    cursor.execute('''UPDATE Text SET complete = 'T' Where text_id == textid;''')

#Main code

#Create database
    
conn = sqlite3.connect('Wordprocessor_NEA.db')
cursor = conn.cursor()
create_tables()
print("Database link established")

#Complete text preprocessing to remove token words
contents = text_pre_processing()

#Checking to see if user has any saved dats in the database
print("Do you have any saved data you would like to reaccess? Y/N ")
response = input()
if response == "Y":
    using_database = True
    print("Please enter your unique userID")
    userID = input()
    display_user_data(userID)
    display_text_data(userID)
elif response == "N":
    using_database = False
    print("Would you like to save your .txt files to our data base for easier access in the future? Y/N")
    response2 = input()
    if response2 == "Y":
        add_user_to_database()
        using_database = True
    elif response == "N":
        print("Okay, thank you")

else:
    print("Input invalid")
    
#Loop to allow the user to complete multiple actions & to allow for invaild inputs    
end = False
#Main menu - options 1-5
while end != True:   
    print("Welcome!")
        
    print("Please select an action from the menu below:")
    print("1 - Identify Dialect")
    print("2 - Identify Language")
    print("3 - Detect semantic fields")
    print("4 - Word Frequency")
    print("5 - Generate a full report")
    print("6 - Add textfile to database / update text database ")

    #Saves user input
    answer = input()

    #Branch depends on user input - selection

    #Answer 1 branch - Identify Dialect (American / British)
    if answer == "1":
        end = True
        dialect_identify(contents)
        
        #Ask if the user wants to complete another action
        print("Would you like to complete another action? Y/N ")
        if input() == "Y":
            end = False

    #Answer 2 branch - Identify Language       
    elif answer == "2":
        end = True
        language_detect(contents)
        
        #Ask if the user wants to complete another action
        print("Would you like to complete another action? Y/N ")
        if input() == "Y":
            end = False

    #Answer 3 branch - Detect Semantic Fields        
    elif answer == "3":
        end = True
        semantic_fields(contents)
        
        #Ask if the user wants to complete another action
        print("Would you like to complete another action? Y/N ")
        if input() == "Y":
            end = False

    #Answer 4 branch - Word Frequency       
    elif answer == "4":
        end = True
        word_frequency(contents)
        
        #Ask if the user wants to complete another action
        print("Would you like to complete another action? Y/N ")
        if input() == "Y":
            end = False

   #Answer 5 branch - Full report         
    elif answer == "5":
        end = True

        #Ask whether they want a written report, wordcloud or both
        print("Would you you like your results displayed in a written report or in a map format?")
        print("A - Written Report ONLY")
        print("B - Written Report + Word Cloud Map")
        print("C - Word Cloud Only")
        answer2 = input()

        #Branches dependent on user input
        if answer2 == "A":
            #Written report
            print("Full report:")
            print("Identify Dialect:")
            dialect_identify(contents)
            print("Language Detect:")
            language_detect(contents)
            print("Semantic Fields Detect:")
            semantic_fields(contents)
            print("Word Frequency:")
            word_frequency(contents)
        elif answer2 == "B":
            #Word cloud + written report
            print("Full report + Map:")
            print("Identify Dialect:")
            dialect_identify(contents)
            print("Language Detect:")
            language_detect(contents)
            print("Semantic Fields Detect:")
            semantic_fields(contents)
            print("Word Frequency:")
            word_frequency(contents)
            
            word_cloud(contents)
            
        elif answer2 == "C":
            #Word cloud only
            word_cloud(contents)
            pass
        else:
            print("Non-accepted response.")
            
        print("Would you like to complete another action? Y/N ")
        if input() == "Y":
            end = False

    #Answer Branch 6
    elif answer == "6":
        end = True
        print("Would you like to add or update? - A/U")
        answer_new = input()
        if answer_new == 'A':
            print("Please input your userID:")
            user_id_input =int(input())
            add_data_to_database(user_id_input)
        elif answer_new == 'U':
            update_text_data(userID)
        else:
            print("Invalid")

        print("Would you like to complete another action? Y/N ")
        if input() == "Y":
            end = False    

    #Invalid input
    else:
        print("Non-accepted response.")

#When user is done with program            
print("Thank you for using!")

#window.mainloop()
