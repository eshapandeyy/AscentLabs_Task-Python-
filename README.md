Task 1- Magic 8- Ball: Ask a question, get randomly picked answer.

What has been build:
1. "my_list" list is made that stores the answers that will be randomly selected to answer the questions
2. Taking the question from user
3. If question is quit will stop the program
4. Else we will print the random answers from the list using "random" module

Sample Run:

PS C:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks> python -u "c:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks\task1.py"

Question: This is so cool, right?

No chance

Question: quit

Quit!

-------------------------------

Task 2- Playlist Organizer: Manage a list of songs add, remove, shuffle and sort.

What has been build:
1. "playlist" list is hade to store some songs name
2. Will take input from the user saying if they want to add or remove a song or they want to quit
3. For adding the song we will use ".append()" and for removing the song we will use ".remove()" and if user choose to quit we will use "break"
4. For shuffling the playlist will use "random.shuffle()"
5. For sorting the playlist in alphabetically order, we will use "playlist.sort()"
6. For finding the longest title in playlist will use max() and key=lambda

Sample Run:

PS C:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks> python -u "c:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks\task2.py"

The Playlist: Let it go, Last Chritsmas, Blinding Lights, Purple Rain

Taks: Add or Remove a song or Quit: add

Song name to add: Tum se hi

The modified playlist: Let it go, Last Chritsmas, Blinding Lights, Purple Rain, Tum se hi 

Taks: Add or Remove a song or Quit: remove

Which song to remove: let it go

The Modified Playlist: Last Chritsmas, Blinding Lights, Purple Rain, Tum se hi

Taks: Add or Remove a song or Quit: quit

Quitting!

-----------Menu-----------
1. Sorting the playlist
2. Shuffling the playlist
3. Longest Title in playlist
4. Quit
   
Enter any one choice(1-4): 1

Sorting the playlist in Alphabetically order: Blinding Lights, Last Chritsmas, Purple Rain, Tum se hi

Enter any one choice(1-4): 2

Shuffling the Playlist: Tum se hi, Purple Rain, Last Chritsmas, Blinding Lights 

Enter any one choice(1-4): 3

Blinding Lights

Enter any one choice(1-4): 4

Quitting!

Thank You

What else could be Done: Can use Tkinter for GUI and made a window for this with buttons having all the command it would be fun

-------------------------------

Task 3- Tip & Split Calculator: Reusable functions to calculate a tip and split a bill between friends

What has been build:
1. There is a function named total_bill() which takes tip_percent and bill_amount as an argument
2. Inside the total_bill() there is tip() taking the same argument and calculating tip_amount
3. total_bill() calculated the total bill amount and returns it
4. Will take the input from user like what is the bill amount and tip amount and how many people are there for splitting the bill purpose
5. Will call the functions and get the output and then printing it

"Try and except" is used for ValueError and ZeroDevision exception

Sample Run:

PS C:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks> python -u "c:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks\task3.py"

Enter the bill amount: 50$

Enter the tip percentage: 20%

Enter number of people: 2

The total bill is:  60.00$

Each person pays:  30.00$

-------------------------------

Task 4 - Campus Slang Dictionary: Look up campus or hostel slangs and adding your own entries

What had been build:
1. "slangs" dictionary is made where some slangs(key) and it meaning(value) has been stored
2. Two functions are made named "slang_meaning()" for searching the slang meaning from the existing dictionary and "new_slan_meaning" for adding a slang with its meaning in existing dictionary
3. "slang_meaning" takes "slangs" as argument and ask user to enter the slang whose meaning they want to know and then it used "in" operator check the slang existing in the dictionary or not and gives output accordingly
4. "new_slang_meaning" takes no arguments, it asks the user for new_slang and new_meaning and adds it in existing dictionary

Match statement is used to know from the user where they want to know the meaning or add new slang or quit!

Sample Run:

S C:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks> & 'C:\Users\eshah\AppData\Local\Programs\Python\Python313\python.exe' 'c:/Users/eshah/Downloads/eshaaaa/OneDrive/Desktop/Tasks/task4.py'

-------Slangs in Dictionary------

bet
mid
mog
crash out

-------------Choice-------------------

1. To know the meaning of slang
2. To add new slang
3.Quit

Enter the choice number: 1
Enter the slang: bet
bet means: okay or consider it done

-------------------------------

Enter the choice number: 2
Enter new slang name: no cap
Enter new slang meaning: not lying
New slang added!

-------------------------------

Enter the choice number: 1
Enter the slang: no cap
no cap means: not lying

-------------------------------

Enter the choice number: 3

-------------------------------

Task 5- Digital Diary: Write daily journal entries to a file and read past ones back

What has been build:
1. There are two functions- finding() having keyword as argument and date_new() having entry_date as argument
2. "match" statement is used to let the user have the choice of whether they can do entry in the journal or they can find entries by putting keyword
3. date_new()- it helps to put entries in the diary, it uses "open(file_path,"a")" where it appends the contents in the file
4. finding()- it helps to find the entry based on keyword, uses "open(file_path,"r")" where it first reads the file and then stores the whole entry in variable entries by file.read() as one string
5. split() is used to divide the entry and store each entries in a list named as entry_list
6. With the help of for loop we find the entry which have keyword or display "Keyword not founded!"

Sample run:

PS C:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks> python -u "c:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks\task5.py"      
1. Enter a entry
2. Find a entry
--------------------
Choose option 1 or 2: 1
Enter the entry date: 21/11/2026
Appended

python -u "c:\Users\eshah\Downloads\eshaaaa\OneDrive\Desktop\Tasks\task5.py"
1. Enter a entry
2. Find a entry
--------------------
Choose option 1 or 2: 2

Type the keyword to find in entry: sure

22/11/2026
For sure, byeeee

<img width="422" height="308" alt="Screenshot 2026-12-22 104702" src="https://github.com/user-attachments/assets/834229ee-8773-49f5-a48e-c25cd437d318" />

-------------------------------

Task 6- Live Weather Check: Type any city, get the current weather, instantly.

What has been build:
1.  Takes city name as input and then gives temperature, description with emoji
2.  Used PyQt6 for User Interface
3.  Widgets involved are: Qlabel-city_name,temperature,emoji,description
                           QLineEdit-name_enter
                            QPushButton-submit_button
4. Functions made:
   1. initUI(self): it is made for doing all the formating, css styling of widgets
   2. get_weather_info(self): it is used for make request and getting info from api and if any            occur it handles the situation by having different cases
   3. errror_message(self,message): it is used to display message on window if some error occurs
   4. display_weather(self,data): it access the data from get_weather_info() and in that temperature and description is accessed to display
   5. weather_emoji(weather_id): it is a static method and returns emoji on basis of weather "id" key
      
   Weather condition codes example:
<img width="456" height="462" alt="image" src="https://github.com/user-attachments/assets/f5ad4d02-a93e-4f29-9d36-b2dc0b3c2cbe" />
<img width="438" height="465" alt="image" src="https://github.com/user-attachments/assets/1bcadb1c-d94c-4ab3-b0b2-e87073275b7d" />

According to condition codes emojis are set

Sample run:

<img width="502" height="472" alt="image" src="https://github.com/user-attachments/assets/5f3392ab-96d0-4f62-8786-a2948460397d" />











