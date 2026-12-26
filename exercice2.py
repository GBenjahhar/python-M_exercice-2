def  count_words(text):
    # convert text to lower case
    text = text.lower()
    # text.ignore(".") I can't use it because python strings do not have .ignore()

    count = {} # create an empty dictionary to store the words counts 
               # dictionary stores informatioin as key : value
    text = text.replace(".", "")
    #separate the paragraph into individual words
    words = text.split() # split creates a list of words 
   # go through every word in the list 
    for word in words:
         # check if the word is already exist in the dictionary
        if word in  count:
            count[word] += 1
        else:
            count[word] = 1   # This line adds a new key and value to the dictionary automatically.

    return count   

text =  "AI is the future. The future is now."

print (count_words (text) )