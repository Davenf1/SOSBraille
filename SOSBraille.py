while True:
  braille_alphabet = {
    "a": ".     ",
    "b": ". .   ",
    "c": "..    ",
    "d": ".. .  ",
    "e": ".  .  ",
    "f": "...   ",
    "g": "....  ",
    "h": ". ..  ",
    "i": " ..   ",
    "j": " .. . ",
    "k": ".   . ",
    "l": ". . . ",
    "m": "..  . ",
    "n": ".. .. ",
    "o": ".  .. ",
    "p": "... . ",
    "q": "..... ",
    "r": ". ... ",
    "s": " .. . ",
    "t": " .. ..",
    "u": ".   ..",
    "v": ". . ..",
    "w": " .. ..",
    "x": "..  ..",
    "y": ".. ... ",
    "z": ".  ... "
 }

  print('Translation method')
  print('1. English-to-Braille')
  print('2. Braille-to-english')
  print('3. Close')

  translation_type = (input('choose translation by inputing (1/2/3): '))
  if translation_type not in ['1', '2', '3']:
    print('Invalid input, try again')
    break
  elif translation_type == '3':
    print('Closing...')
    break
  
  origin_txt = str.lower(input('Please enter your text here: '))

  if translation_type == '1':
    result_txt = ""
    for char in origin_txt.lower(): 
      result_txt = braille_alphabet.get(char, " ") + " "
      print(result_txt, end="")
    else:
      print('Sorry, translation failed')
  elif translation_type == '2':
    result_txt = ""
    for char in origin_txt.lower(): 
      result_txt = braille_alphabet.get(char, " ") + " "
      print(result_txt, end="")
    else:
      print('Sorry, translation failed')
  else:
    print('Sorry, could not process your request.')
