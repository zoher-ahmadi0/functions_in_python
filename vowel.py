def count_vowels(sentence):
    sum_vowels = 0
    for i in sentence:
        if i =="a" or i =="e" or i =="i" or i =="o" or i =="u" :
            sum_vowels += 1
    return sum_vowels
sentencel = input("enter your sentence:").lower()
print("the number of vowels in this sentence:",count_vowels(sentencel))
