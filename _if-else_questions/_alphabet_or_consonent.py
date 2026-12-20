 # Take a single alphabet character and determine whether it is a vowel or a consonant.
alphabet_entered = input("Please enter your alphabet: ")
while not alphabet_entered.isalpha() or len(alphabet_entered) != 1:
        print("Please enter valid character")
        alphabet_entered = input("Please enter your alphabet: ")

if(alphabet_entered == 'a'or alphabet_entered == 'e' or alphabet_entered == 'i' or alphabet_entered == 'o' or alphabet_entered == 'u'):
        print("Entered character is vowel")
else:
        print("Entered character is consonant")