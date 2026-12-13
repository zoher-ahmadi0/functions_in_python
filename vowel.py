def count_vowels(sentence):
    sum_vowels = 0
    for i in sentence.lower():
        if i in ["i", "o", "e", "a", "u"]:
            sum_vowels += 1
    return sum_vowels


sentencel = input("enter your sentence:")
print("the number of vowels in this sentence:",count_vowels(sentencel))
