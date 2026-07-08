import string
message = input ("Raj please write your congratulations message above: ") 
# Teacher note: For the message or input I used the text "I just wanted to say congratulations on your gold medal." 
msg_words = message.split()
captilized = msg_words[5].capitalize()
uppercased = msg_words[5].upper()
choice = input("Which capitilization of congratulations would you like. 'Congratulations' or 'CONGRATULATIONS'?")
if choice == "Congratulations":
    print(msg_words[0], msg_words[1], msg_words[2], msg_words[3], msg_words[4],captilized, msg_words[6], msg_words[7], msg_words[8], msg_words[9],)
if choice == "CONGRATULATIONS":
    print(msg_words[0], msg_words[1], msg_words[2], msg_words[3], msg_words[4], uppercased, msg_words[6], msg_words[7], msg_words[8], msg_words[9],)

# I didn't know exactly what the project wanted. I was wondering if the input would have just been "congratulations" or a full message.

    