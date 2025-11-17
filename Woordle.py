import pygame

from english_words import get_english_words_set

web2lowerset = get_english_words_set(['gcide'], lower=True)
word_list = []
for i in web2lowerset:
   if len(i) == 5:
       word_list.append(i.upper())
# print(words)


# import nltk
# from nltk.corpus import words
#
# nltk.download('words')
#
# word_list = []
# for i in words.words():
#     if len(i) == 5:
#         word_list.append(i)
# print(len(word_list))
# print(word_list)


letters_list = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

import random

word = random.choice(word_list).upper()
print(word)
attempt = 1
found = False
r = ""
#
# def take_input():
#     x = ""
#     while x not in words or len(x) != 5:
#         x = input(": ").upper()
#
#     return x
#
# while attempt < 6 and not found:
#     guess = take_input()
#     if guess == word:
#         print("GGGGG")
#         found = True
#     else:
#         output = ""
#         count = 0
#         for i in guess:
#             if i == word[count]:
#                 output += "G"
#             elif i in word:
#                 output += "Y"
#             else:
#                 output += "-"
#                 if i not in r:
#                     r += i
#
#             count +=1
#
#         print("  "+output)
#         print(f"red: {r}")
#         non = ""
#         for i in letters:
#             if i not in r:
#                 non += i
#         print(f"not used: {non}")
#
#     attempt += 1
#
#
# print("\n")
# if found:
#     print(f"You found it in {attempt} attempts")
# else:
#     print(f"Unlucky, the word was {word}")
user_guess = ""
previous_guess = ""
past_guesses = []
past_colours = []
running = True
pygame.init()

red = (255, 0, 0)
green = (0, 255, 0)
yellow = (255, 255, 0)
grey = (120, 120, 120)

letters = {"A": grey, "B": grey, "C": grey, "D": grey, "E": grey, "F": grey, "G": grey, "H": grey, "I": grey, "J": grey,
          "K": grey, "L": grey, "M": grey, "N": grey, "O": grey, "P": grey, "Q": grey, "R": grey, "S": grey, "T": grey,
          "U": grey, "V": grey, "W": grey, "X": grey, "Y": grey, "Z": grey, }

screen = pygame.display.set_mode((410, 450))

pygame.display.set_caption("WOORDLE")

font = pygame.font.Font('freesansbold.ttf', 32)


def display_text(word, x, y):
   text = font.render(word, True, (0, 0, 0))
   textRect = text.get_rect()
   textRect.center = (x, y)
   screen.blit(text, textRect)


def keyboard_letters(letter, x, y):
   pygame.draw.rect(screen, letters[letter], pygame.Rect(x, y, 35, 35), border_top_left_radius=5,
                    border_top_right_radius=5, border_bottom_left_radius=5, border_bottom_right_radius=5)
   display_text(letter, x + 17, y + 17)


def check_word():
   global attempt, user_guess, previous_guess

   if user_guess not in word_list:
       pass
   else:
       colours = []
       attempt += 1
       past_guesses.append(user_guess)
       previous_guess = user_guess
       for i in range(len(user_guess)):
           # print(user_guess[i].upper(),letters[user_guess[i].upper()])
           # if letters[user_guess[i].upper()] == (120,120,120):
           if user_guess[i].upper() == word[i]:
               letters[user_guess[i].upper()] = "green"
               colours.append("green")
           elif user_guess[i].upper() in word:
               letters[user_guess[i].upper()] = "yellow"
               colours.append("yellow")
           else:
               letters[user_guess[i].upper()] = "red"
               colours.append("red")
       # else:
       #     colours.append(letters[user_guess[i].upper()])
       past_colours.append(colours)

       user_guess = ""


def draw_letters():
   keyboard_letters("Q", 10, 300)
   keyboard_letters("W", 50, 300)
   keyboard_letters("E", 90, 300)
   keyboard_letters("R", 130, 300)
   keyboard_letters("T", 170, 300)
   keyboard_letters("Y", 210, 300)
   keyboard_letters("U", 250, 300)
   keyboard_letters("I", 290, 300)
   keyboard_letters("O", 330, 300)
   keyboard_letters("P", 370, 300)
   keyboard_letters("A", 35, 340)
   keyboard_letters("S", 75, 340)
   keyboard_letters("D", 115, 340)
   keyboard_letters("F", 155, 340)
   keyboard_letters("G", 195, 340)
   keyboard_letters("H", 235, 340)
   keyboard_letters("J", 275, 340)
   keyboard_letters("K", 315, 340)
   keyboard_letters("L", 355, 340)
   keyboard_letters("Z", 75, 380)
   keyboard_letters("X", 115, 380)
   keyboard_letters("C", 155, 380)
   keyboard_letters("V", 195, 380)
   keyboard_letters("B", 235, 380)
   keyboard_letters("N", 275, 380)
   keyboard_letters("M", 315, 380)


def draw():
   screen.fill((255, 255, 255))
   display_text("WOORDLE", 210, 25)

   for x in range(5):
       for y in range(6):
           pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(40 * x + 110, 40 * y + 50, 35, 35), 2)

   if len(past_guesses) < 6 and previous_guess != word:
       draw_letters()
   else:
       display_text(f"The Word is {word}", 210, 350)

   # draw guess
   for i in range(len(user_guess)):
       display_text(user_guess[i], 127 + 40 * i, 30 + attempt * 40)

   # draw past guesses
   for i in range(len(past_guesses)):  # y
       for j in range(len(past_guesses[i])):  # x
           pygame.draw.rect(screen, (past_colours[i][j]), pygame.Rect(40 * j + 110, 40 * i + 50, 35, 35))
           display_text(past_guesses[i][j], 127 + 40 * j, 70 + i * 40)

   pygame.display.flip()


while running:
   draw()
   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           running = False

       if len(past_guesses) < 6 and previous_guess != word:
           if event.type == pygame.KEYDOWN and len(user_guess) != 5:
               match event.key:
                   case pygame.K_q:
                       user_guess += "Q"
                   case pygame.K_w:
                       user_guess += "W"
                   case pygame.K_e:
                       user_guess += "E"
                   case pygame.K_r:
                       user_guess += "R"
                   case pygame.K_t:
                       user_guess += "T"
                   case pygame.K_y:
                       user_guess += "Y"
                   case pygame.K_u:
                       user_guess += "U"
                   case pygame.K_i:
                       user_guess += "I"
                   case pygame.K_o:
                       user_guess += "O"
                   case pygame.K_p:
                       user_guess += "P"
                   case pygame.K_a:
                       user_guess += "A"
                   case pygame.K_s:
                       user_guess += "S"
                   case pygame.K_d:
                       user_guess += "D"
                   case pygame.K_f:
                       user_guess += "F"
                   case pygame.K_g:
                       user_guess += "G"
                   case pygame.K_h:
                       user_guess += "H"
                   case pygame.K_j:
                       user_guess += "J"
                   case pygame.K_k:
                       user_guess += "K"
                   case pygame.K_l:
                       user_guess += "L"
                   case pygame.K_z:
                       user_guess += "Z"
                   case pygame.K_x:
                       user_guess += "X"
                   case pygame.K_c:
                       user_guess += "C"
                   case pygame.K_v:
                       user_guess += "V"
                   case pygame.K_b:
                       user_guess += "B"
                   case pygame.K_n:
                       user_guess += "N"
                   case pygame.K_m:
                       user_guess += "M"
                   case pygame.K_BACKSPACE:
                       user_guess = user_guess[:len(user_guess) - 1]

               # print(user_guess)
           if event.type == pygame.KEYDOWN and len(user_guess) == 5:
               match event.key:
                   case pygame.K_BACKSPACE:
                       user_guess = user_guess[:len(user_guess) - 1]
                   case pygame.K_RETURN:
                       check_word()
import pygame

from english_words import get_english_words_set

web2lowerset = get_english_words_set(['gcide'], lower=True)
word_list = []
for i in web2lowerset:
   if len(i) == 5:
       word_list.append(i.upper())
# print(words)


# import nltk
# from nltk.corpus import words
#
# nltk.download('words')
#
# word_list = []
# for i in words.words():
#     if len(i) == 5:
#         word_list.append(i)
# print(len(word_list))
# print(word_list)


letters_list = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

import random

word = random.choice(word_list).upper()
print(word)
attempt = 1
found = False
r = ""
#
# def take_input():
#     x = ""
#     while x not in words or len(x) != 5:
#         x = input(": ").upper()
#
#     return x
#
# while attempt < 6 and not found:
#     guess = take_input()
#     if guess == word:
#         print("GGGGG")
#         found = True
#     else:
#         output = ""
#         count = 0
#         for i in guess:
#             if i == word[count]:
#                 output += "G"
#             elif i in word:
#                 output += "Y"
#             else:
#                 output += "-"
#                 if i not in r:
#                     r += i
#
#             count +=1
#
#         print("  "+output)
#         print(f"red: {r}")
#         non = ""
#         for i in letters:
#             if i not in r:
#                 non += i
#         print(f"not used: {non}")
#
#     attempt += 1
#
#
# print("\n")
# if found:
#     print(f"You found it in {attempt} attempts")
# else:
#     print(f"Unlucky, the word was {word}")
user_guess = ""
previous_guess = ""
past_guesses = []
past_colours = []
running = True
pygame.init()

red = (255, 0, 0)
green = (0, 255, 0)
yellow = (255, 255, 0)
grey = (120, 120, 120)

letters = {"A": grey, "B": grey, "C": grey, "D": grey, "E": grey, "F": grey, "G": grey, "H": grey, "I": grey, "J": grey,
          "K": grey, "L": grey, "M": grey, "N": grey, "O": grey, "P": grey, "Q": grey, "R": grey, "S": grey, "T": grey,
          "U": grey, "V": grey, "W": grey, "X": grey, "Y": grey, "Z": grey, }

screen = pygame.display.set_mode((410, 450))

pygame.display.set_caption("WOORDLE")

font = pygame.font.Font('freesansbold.ttf', 32)


def display_text(word, x, y):
   text = font.render(word, True, (0, 0, 0))
   textRect = text.get_rect()
   textRect.center = (x, y)
   screen.blit(text, textRect)


def keyboard_letters(letter, x, y):
   pygame.draw.rect(screen, letters[letter], pygame.Rect(x, y, 35, 35), border_top_left_radius=5,
                    border_top_right_radius=5, border_bottom_left_radius=5, border_bottom_right_radius=5)
   display_text(letter, x + 17, y + 17)


def check_word():
   global attempt, user_guess, previous_guess

   if user_guess not in word_list:
       pass
   else:
       colours = []
       attempt += 1
       past_guesses.append(user_guess)
       previous_guess = user_guess
       for i in range(len(user_guess)):
           # print(user_guess[i].upper(),letters[user_guess[i].upper()])
           # if letters[user_guess[i].upper()] == (120,120,120):
           if user_guess[i].upper() == word[i]:
               letters[user_guess[i].upper()] = "green"
               colours.append("green")
           elif user_guess[i].upper() in word:
               letters[user_guess[i].upper()] = "yellow"
               colours.append("yellow")
           else:
               letters[user_guess[i].upper()] = "red"
               colours.append("red")
       # else:
       #     colours.append(letters[user_guess[i].upper()])
       past_colours.append(colours)

       user_guess = ""


def draw_letters():
   keyboard_letters("Q", 10, 300)
   keyboard_letters("W", 50, 300)
   keyboard_letters("E", 90, 300)
   keyboard_letters("R", 130, 300)
   keyboard_letters("T", 170, 300)
   keyboard_letters("Y", 210, 300)
   keyboard_letters("U", 250, 300)
   keyboard_letters("I", 290, 300)
   keyboard_letters("O", 330, 300)
   keyboard_letters("P", 370, 300)
   keyboard_letters("A", 35, 340)
   keyboard_letters("S", 75, 340)
   keyboard_letters("D", 115, 340)
   keyboard_letters("F", 155, 340)
   keyboard_letters("G", 195, 340)
   keyboard_letters("H", 235, 340)
   keyboard_letters("J", 275, 340)
   keyboard_letters("K", 315, 340)
   keyboard_letters("L", 355, 340)
   keyboard_letters("Z", 75, 380)
   keyboard_letters("X", 115, 380)
   keyboard_letters("C", 155, 380)
   keyboard_letters("V", 195, 380)
   keyboard_letters("B", 235, 380)
   keyboard_letters("N", 275, 380)
   keyboard_letters("M", 315, 380)


def draw():
   screen.fill((255, 255, 255))
   display_text("WOORDLE", 210, 25)

   for x in range(5):
       for y in range(6):
           pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(40 * x + 110, 40 * y + 50, 35, 35), 2)

   if len(past_guesses) < 6 and previous_guess != word:
       draw_letters()
   else:
       display_text(f"The Word is {word}", 210, 350)

   # draw guess
   for i in range(len(user_guess)):
       display_text(user_guess[i], 127 + 40 * i, 30 + attempt * 40)

   # draw past guesses
   for i in range(len(past_guesses)):  # y
       for j in range(len(past_guesses[i])):  # x
           pygame.draw.rect(screen, (past_colours[i][j]), pygame.Rect(40 * j + 110, 40 * i + 50, 35, 35))
           display_text(past_guesses[i][j], 127 + 40 * j, 70 + i * 40)

   pygame.display.flip()


while running:
   draw()
   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           running = False

       if len(past_guesses) < 6 and previous_guess != word:
           if event.type == pygame.KEYDOWN and len(user_guess) != 5:
               match event.key:
                   case pygame.K_q:
                       user_guess += "Q"
                   case pygame.K_w:
                       user_guess += "W"
                   case pygame.K_e:
                       user_guess += "E"
                   case pygame.K_r:
                       user_guess += "R"
                   case pygame.K_t:
                       user_guess += "T"
                   case pygame.K_y:
                       user_guess += "Y"
                   case pygame.K_u:
                       user_guess += "U"
                   case pygame.K_i:
                       user_guess += "I"
                   case pygame.K_o:
                       user_guess += "O"
                   case pygame.K_p:
                       user_guess += "P"
                   case pygame.K_a:
                       user_guess += "A"
                   case pygame.K_s:
                       user_guess += "S"
                   case pygame.K_d:
                       user_guess += "D"
                   case pygame.K_f:
                       user_guess += "F"
                   case pygame.K_g:
                       user_guess += "G"
                   case pygame.K_h:
                       user_guess += "H"
                   case pygame.K_j:
                       user_guess += "J"
                   case pygame.K_k:
                       user_guess += "K"
                   case pygame.K_l:
                       user_guess += "L"
                   case pygame.K_z:
                       user_guess += "Z"
                   case pygame.K_x:
                       user_guess += "X"
                   case pygame.K_c:
                       user_guess += "C"
                   case pygame.K_v:
                       user_guess += "V"
                   case pygame.K_b:
                       user_guess += "B"
                   case pygame.K_n:
                       user_guess += "N"
                   case pygame.K_m:
                       user_guess += "M"
                   case pygame.K_BACKSPACE:
                       user_guess = user_guess[:len(user_guess) - 1]

               # print(user_guess)
           if event.type == pygame.KEYDOWN and len(user_guess) == 5:
               match event.key:
                   case pygame.K_BACKSPACE:
                       user_guess = user_guess[:len(user_guess) - 1]
                   case pygame.K_RETURN:
                       check_word()