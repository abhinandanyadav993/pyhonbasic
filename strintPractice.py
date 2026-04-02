# Problem 1: Reverse a String

# Input: "python"
# Output: "nohtyp"

input ="python"
print(input[::-1])

# Problem 2: Count Vowels
#
# Input: "interview"
# Output: 4

count_input = "interview"
c = 0
for i in count_input:
    if i in "aeiou":
        c += 1
print(c)

# Problem 3: Check Palindrome
string ="madam"
print(string == string[::-1])

# Problem 4: Count Words
s = "Python is very powerful"
print(len(s.split()))

# Problem 5: First Non-Repeating Character
non_str =  "swiss"
for i in non_str:
    if non_str.count(i) ==1:
        print(i)
        break

# Problem 6: Remove Duplicate Characters
# Input: "programming"
# Output: "progamin"
dupl_str ="programming"
result =""
for i in dupl_str:
    if i not in result:
        result += i
print(result)

# Problem 7: Check Anagram
s1 = "listen"
s2 = "silent"

print(sorted(s1) == sorted(s2))

# Problem 8: Longest Word in String
long_str = "Python is very powerful language"
words = s.split()
print(max(words, key=len))

# Problem 9: Character Frequency

char_freq_str = "automation"
freq ={}
for i in char_freq_str:
    freq[i] = freq.get(i,0)+1

print(freq)

# Problem 10: Compress String
# Input: "aaabbc"
# Output: "a3b2c1"

comp_str = "aaabbc"
result = ""
count =1
for i in range(1, len(comp_str)):
    if comp_str[i]==comp_str[i-1]:
        count += 1
    else:
        result += comp_str[i-1]+ str(count)
        count = 1

result += comp_str[-1]+str(count)
print(result)


# Problem 11: Longest Substring Without Repeating Characters
s = "abcabcbb"
longest = ""
current = ""
for c in s:
    if c in current:
        current = current[current.index(c)+1:]
    current += c
    longest = max(longest, current, key=len)

print(longest)