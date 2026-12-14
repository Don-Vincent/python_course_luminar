# create a class word_analyzer with following methods
# method 1: return the tota number of characters from the string
# method 2: return the count of each character from the string
# method 3: return the duplicate characters from the string

class Word_Analyzer:

    def string_len(self, text):
        return len(text)
    
    def char_count(self, text):
        return {i: text.count(i) for i in text}

    def dup_character(self, text):
        return  set(i for i in text if text.count(i) > 1) 

word = "Programming"
obj_1 = Word_Analyzer()
print(obj_1.string_len(word))
print(obj_1.char_count(word))
print(obj_1.dup_character(word))
