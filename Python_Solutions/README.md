# Challenge 001 Convert A Boolean To A String

My solution -> *[001_convert_a_boolean_to_a_string](001_convert_a_boolean_to_a_string.py)*

## **_Task condition:_**

Implement a function which convert the given boolean value into its string representation.

### **_Examples_**

```
Input: boolean_to_string(True) => Output: "True"

Input: boolean_to_string(False) => Output: "False"
```

**_NOTES:_**

- Only valid inputs will be given.

#

<br />

# Challenge 002 Hello, Name Or World!

My solution -> *[002_hello_name_or_world](002_hello_name_or_world.py)*

## **_Task condition:_**

Define a method `hello` that `returns "Hello, Name!"` to a given `name`, or says `Hello, World!` if `name` is not given (or passed as an empty String).

Assuming that `name` is a `String` and it checks for user typos to return a name with a first capital letter (Xxxx).

### **_Examples_**

```
Input: "John" => Output: "Hello, John!"

Input: "aLIce" => Output: "Hello, Alice!"

Input: "" => Output: "Hello, World!"
```

#

<br />

# Challenge 003 Parse Float

My solution -> *[003_parse_float](003_parse_float.py)*

## **_Task condition:_**

Write function `parse_float` which takes a string/list and returns a `number` or `None` if conversion is not possible.

### **_Examples_**

```
Input: "1.0" => Output: 1.0

Input: "a" => Output: None

Input: "234.0234" => Output: 234.0234
```

#

<br />

# Challenge 004 Remove Exclamation Marks

My solution -> *[004_remove_exclamation_marks](004_remove_exclamation_marks.py)*

## **_Task condition:_**

Write function `remove_exclamation_marks(s)` which removes all exclamation marks from a given string.

### **_Examples_**

```
Input: "Hello World!" => Output: "Hello World"

Input: "Hello World!!!" => Output: "Hello World"

Input: "Hi! Hello!" => Output: "Hi Hello"

Input: "" => Output: ""

Input: "Oh, no!!!" => Output: "Oh, no"
```

#

<br />

# Challenge 005 Is It A Palindrome?

My solution -> *[005_is_it_a_palindrome](005_is_it_a_palindrome.py)*

## **_Task condition:_**

Write a function that checks if a given string (case insensitive) is a `palindrome`.

A palindrome is a word, number, phrase, or other sequence of symbols that reads the same backwards as forwards, such as `madam` or `racecar`.

### **_Examples_**

```
Input: "a" => Output: True

Input: "aba" => Output: True

Input: "Abba" => Output: True

Input: "malam" => Output: True

Input: "walter" => Output: False

Input: "kodok" => Output: True

Input: "Kasue" => Output: False
```

#

<br />

# Challenge 006 Third Angle Of A Triangle

My solution -> *[006_third_angle_of_a_triangle](006_third_angle_of_a_triangle.py)*

## **_Task condition:_**

You are given two interior angles (in degrees) of a triangle.

Write a function `other_angl(first_angle, second_angle)` to return the 3rd.

### **_Examples_**

```
Input: other_angle(30, 60) => Output: 90

Input: other_angle(60, 60) => Output: 60

Input: other_angle(43, 78) => Output: 59

Input: other_angle(10, 20) => Output: 150
```

**_NOTES:_**

- Only positive integers will be tested.

#

<br />

# Challenge 007 Invert Values

My solution -> *[007_invert_values](007_invert_values.py)*

## **_Task condition:_**

Given a set of numbers, return the additive inverse of each. Each positive becomes negatives, and the negatives become positives.

### **_Examples_**

```
Input: [1, 2, 3, 4, 5] => Output: [-1, -2, -3, -4, -5]

Input: [1, -2, 3, -4, 5] => Output: [-1, 2, -3, 4, -5]

Input: [] => Output: []
```

**_NOTES:_**

- You can assume that all values are integers.
- Do not mutate the input array.

#

<br />

# Challenge 008 Find Numbers Which Are Divisible By Given Number

My solution -> *[008_find_numbers_which_are_divisible_by_given_number](008_find_numbers_which_are_divisible_by_given_number.py)*

## **_Task condition:_**

Complete the function which takes two arguments and returns all numbers which are divisible by the given divisor. First argument is an array of `numbers` and the second is the `divisor`.

### **_Examples_**

```
Input: divisible_by([1,2,3,4,5,6], 2) => Output: [2,4,6]

Input: divisible_by([1,2,3,4,5,6], 3) => Output: [3,6]

Input: divisible_by([0,1,2,3,4,5,6], 4) => Output: [0,4]

Input: divisible_by([0], 4) => Output: [0]

Input: divisible_by([1,3,5], 2) => Output: []

Input: divisible_by([0,1,2,3,4,5,6,7,8,9,10], 1) => Output: [0,1,2,3,4,5,6,7,8,9,10]
```

#

<br />

# Challenge 009 What Is Between?

My solution -> *[009_what_is_between](009_what_is_between.py)*

## **_Task condition:_**

Complete the function that takes two integers (`a, b`, where `a < b`) and return an array of all integers between the input parameters, including them.

### **_Examples_**

```
Input: between(1, 4) => Output: [1, 2, 3, 4]

Input: between(-2, 2) => Output: [-2, -1, 0, 1, 2]
```

#

<br />

# Challenge 010 Correct The Mistakes Of The Character Recognition Software

My solution -> *[010_correct_the_mistakes_of_the_character_recognition_software](010_correct_the_mistakes_of_the_character_recognition_software.py)*

## **_Task condition:_**

Character recognition software is widely used to digitise printed texts. Thus the texts can be edited, searched and stored on a computer.

When documents (especially pretty old ones written with a typewriter), are digitised character recognition softwares often make mistakes.

Your task is correct the errors in the digitised text. You only have to handle the following mistakes:

- `S` is misinterpreted as `5`
- `O` is misinterpreted as `0`
- `I` is misinterpreted as `1`

The test cases contain numbers only by mistake.

### **_Examples_**

```
Input: correct("L0ND0N") => Output: "LONDON"

Input: correct("DUBL1N") => Output: "DUBLIN"

Input: correct("51NGAP0RE") => Output: "SINGAPORE"

Input: correct("BUDAPE5T") => Output: "BUDAPEST"

Input: correct("PAR15") => Output: "PARIS"
```

#

<br />

# Challenge 011 Count The Monkeys!

My solution -> *[011_count_the_monkeys](011_count_the_monkeys.py)*

## **_Task condition:_**

You take your son to the forest to see the monkeys. You know that there are a certain number there `(n)`, but your son is too young to just appreciate the full number, he has to start counting them from `1`.

As a good parent, you will sit and count with him. Given the number `(n)`, populate an array with all numbers up to and including that number, but excluding zero.

### **_Examples_**

```
Input: monkey_count(5) => Output: [1, 2, 3, 4, 5]

Input: monkey_count(3) => Output: [1, 2, 3]

Input: monkey_count(9) => Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

Input: monkey_count(10) => Output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Input: monkey_count(20) => Output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
```

#

<br />

# Challenge 012 Digits Explosion

My solution -> *[012_digits_explosion](012_digits_explosion.py)*

## **_Task condition:_**

Given a string made of digits `[0-9]`, return a string where each digit is repeated a number of times equals to its value. 

### **_Examples_**

```
Input: explode("312") => Output: "333122"

Input: explode("102269") => Output: "12222666666999999999"

Input: explode("0") => Output: ""

Input: explode("000") => Output: ""

Input: explode("123") => Output: "122333"
```

#

<br />

# Challenge 013 Sliding Windows

My solution -> *[013_sliding_windows](013_sliding_windows.py)*

## **_Task condition:_**

Given a `length`, an `offset`, and a `list`, slide a window of that length, moving by that offset every step, over the list, returning a list of lists.

The windows may overlap each other, or skip certain elements. All windows should be of the given length; if insufficient elements remain after a certain offset, end the list of lists. It is possible to take `0` elements from an empty list, so take care to handle `window(0, offset, list)` correctly.

The length will always be non-negative; the offset will always be strictly positive.

### **_Examples_**

```
Input: window(2, 1, [0,1,2,3,4]) => Output: [[0,1], [1,2], [2,3], [3,4]]

Input: window(2, 2, [0,1,2,3,4]) => Output: [[0,1], [2,3]]

Input: window(2, 3, [0,1,2,3,4]) => Output: [[0,1], [3,4]]
```

#

<br />

# Challenge 014 esrever esreveR!

My solution -> *[014_reverse_reverse](014_reverse_reverse.py)*

## **_Task condition:_**

You must take an input string, reverse the order of the words, and reverse the order of the letters within the words.

But, as a bonus, every test input will end with a punctuation mark (! ? .) and the output should be returned with the mark at the end.

### **_Examples_**

```
Input: esrever("hello world.") => Output: "dlrow olleh."

Input: esrever("Much l33t?") => Output: "t33l hcuM?"

Input: esrever("tacocat!") => Output: "tacocat!"
```

**_NOTES:_**

- A string will always be passed in (though it may be empty) so no need for error-checking other types.

#

<br />

# Challenge 015 Find The Nth Occurrence Of A Word In A String!

My solution -> *[015_find_the_nth_occurrence_of_a_wordIn_a_string](015_find_the_nth_occurrence_of_a_wordIn_a_string.py)*

## **_Task condition:_**

You are required to implement a function that returns the index of the `nth` occurrence of a `substring` within a `string` (considering that those substring could overlap each other). If there are less than `n` occurrences of the substring, return `-1`.

### **_Examples_**

```
substring = "example"
string = "This is an example. Return the nth occurrence of example in this example string."

Input: find_nth_occurrence(substring, string, 1) => Output: 11
Input: find_nth_occurrence(substring, string, 2) => Output: 49
Input: find_nth_occurrence(substring, string, 3) => Output: 65
Input: find_nth_occurrence(substring, string, 4) => Output: -1

---------------------------
substring = "TestTest"
string = "TestTestTestTest"

Input: find_nth_occurrence(substring, string, 1) => Output: 0
Input: find_nth_occurrence(substring, string, 2) => Output: 4
Input: find_nth_occurrence(substring, string, 3) => Output: 8
Input: find_nth_occurrence(substring, string, 4) => Output: -1
```

**_NOTES:_**

- Multiple occurrences of a substring are allowed to overlap.

#

<br />

# Challenge 016 Exclamation Marks Series #5: Remove All Exclamation Marks From The End Of Words

My solution -> *[016_remove_all_exclamation_marks_from_the_end_of_words](016_remove_all_exclamation_marks_from_the_end_of_words.py)*

## **_Task condition:_**

Remove all exclamation marks from the end of words. Words are separated by a single space. There are no exclamation marks within a word.

### **_Examples_**

```
Input: remove('Hi!') => Output: 'Hi'

Input: remove('Hi!!!') => Output: 'Hi'

Input: remove('!Hi') => Output: '!Hi'

Input: remove('!Hi!') => Output: '!Hi'

Input: remove('Hi! Hi!') => Output: 'Hi Hi'

Input: remove('!!!Hi !!hi!!! !hi') => Output: '!!!Hi !!hi !hi'
```

#

<br />

# Challenge 017 Blowing Birthday Candles

My solution -> *[017_blowing_birthday_candles](017_blowing_birthday_candles.py)*

## **_Task condition:_**

Today is the special day you've been waiting for - it's your birthday! It's 8 AM and you're setting up your birthday cake for the party. It's time to put the candles on top.

You take out all the candles you've bought. As you are about to put them on the cake, you just realize that there are numbers on each candles. What are these numbers?! After searching about it on the internet, turns out these are special candles. These candles need to be blown a certain number of times before they're finally extinguished, and those numbers on the candles are the required times to blow them.

Being one who plans meticulously, you want to determine the total number of blows you need to extinguish all the candles once you've put them on the cake.

Remove all exclamation marks from the end of words. Words are separated by a single space. There are no exclamation marks within a word.

**_Task_**

Given a string containing digits (representing the strength of the candles), calculate the number of blows you need to extinguish all the candles.

Starting at the beginning of the string, each blow can only reach `3` candles, reducing their strength by one each. You can only reach more candles once those directly in front of you are extinguished.

### **_Examples_**

```
Input: '1321' => Output: 3

Input: '0323456' => Output: 9

Input: '2113' => Output: 5
```

#

<br />

# Challenge 018 Selective Fear Of Numbers

My solution -> *[018_selective_fear_of_numbers](018_selective_fear_of_numbers.py)*

## **_Task condition:_**

I've got a crazy mental illness. I dislike numbers a lot. But it's a little complicated: The number I'm afraid of depends on which day of the week it is... This is a concrete description of my mental illness:

```
Monday      => 12

Tuesday     => numbers greater than 95

Wednesday   => 34

Thursday    => 0

Friday      => numbers divisible by 2

Saturday    => 56

Sunday      => 666 or -666
```

Write a function which takes a string (day of the week) and an integer (number to be tested) so it tells the doctor if I'm afraid or not. (return a boolean)

### **_Examples_**

```
Input: am_i_afraid('Monday', 13) => Output: False

Input: am_i_afraid('Sunday', -666) => Output: True

Input: am_i_afraid('Tuesday', 2) => Output: False

Input: am_i_afraid('Tuesday', 965) => Output: True

Input: am_i_afraid('Friday', 2) => Output: True
```

#

<br />

# Challenge 019 Area Of An Arrow

My solution -> *[019_area_of_an_arrow](019_area_of_an_arrow.py)*

## **_Task condition:_**

An arrow is formed in a rectangle with sides a and b by joining the bottom corners to the midpoint of the top edge and the centre of the rectangle.

```
 ____________
|            | 
|            | 
|            | 
|            |
|            |
|     /\     |
|    /  \    | b
|   /    \   |
|  /      \  |
| /  arrow \ |
|/__________\|
     a
```

`a` and `b` are integers and > `0`.

Write a function which returns the area of the arrow.

### **_Examples_**

```
Input: arrow_area(4,2) => Output: 2

Input: arrow_area(7,6) => Output: 10.5

Input: arrow_area(25,25) => Output: 156.25
```

#

<br />

# Challenge 020 Jenny The Youngest Detective

My solution -> *[020_jenny_the_youngest_detective](020_jenny_the_youngest_detective.py)*

## **_Task condition:_**

Jenny is 9 years old. She is the youngest detective in North America. Jenny is a 3rd grader student, so when a new mission comes up, she gets a code to decipher in a form of a sticker (with numbers) in her math notebook and a comment (a sentence) in her writing notebook. All she needs to do is to figure out one word, from there she already knows what to do. And here comes your role - you can help Jenny find out what the word is!

In order to find out what the word is, you should use the sticker (`array of 3 numbers`) to retrive `3 letters` from the comment (`string`) that create the word.

- Each of the numbers in the array refers to the position of a letter in the string, in increasing order.
- Spaces are not places, you need the actual letters. No spaces.
- The returned word should be all lowercase letters.
- if you can't find one of the letters using the index numbers, return `"No mission today"`. Jenny would be very sad, but that's life... :(

### **_Examples_**

```
Input: missing([0, 3, 5], 'I love you') => Output: "ivy"

Input: missing([29, 31, 8], 'The quick brown fox jumps over the lazy dog') => Output: "bay"

Input: missing([12, 4, 6], 'Good Morning') => Output: "No mission today"
```

#

<br />

# Challenge 021 String Scramble

My solution -> *[021_string_scramble](021_string_scramble.py)*

## **_Task condition:_**

Given a string and an array of indices, rearrange the characters of the string so that each character is placed at the position specified by the corresponding index in the array.

### **_Explanation_**

```
input: "abcd", [0, 3, 1, 2]
output: "acdb"

- The character 'a' is placed at index 0.
- The character 'b' is placed at index 3.
- The character 'c' is placed at index 1.
- The character 'd' is placed at index 2.
```

### **_Examples_**

```
Input: scramble('abcd', [0, 3, 1, 2]) => Output: 'acdb'

Input: scramble('sc301s', [4,0,3,1,5,2]) => Output: 'c0s3s1'

Input: scramble('bskl5', [2,1,4,3,0]) => Output: '5sblk'
```

**_NOTES:_**

- The string and the array will be of equal length.
- The string will contain valid characters `(A-Z, a-z, or 0-9)`.
- The array will contain valid indices.

#

<br />

# Challenge 022 Return The First M Multiples Of N

My solution -> *[022_return_the_first_m_multiples_of_n](022_return_the_first_m_multiples_of_n.py)*

## **_Task condition:_**

Implement a function that takes two numbers `m` and `n` and returns an array of the first `m` multiples of the real number `n`. Assume that `m` is a positive integer.

### **_Examples_**

```
Input: multiples(3, 5) => Output: [5, 10, 15]
```

#

<br />

# Challenge 023 EAN Validation

My solution -> *[023_ean_validation](023_ean_validation.py)*

## **_Task condition:_**

A lot of goods have an International Article Number (formerly known as "European Article Number") abbreviated "EAN". EAN is a 13-digit barcode consisting of 12 digits followed by a single-digit checksum.

The single-digit checksum is calculated as follows (based upon the first 12 digits):
- The digits at the first, third, fifth, etc. positions (i.e. at the odd positions) are multiplied by `1`.
- The digits at the second, fourth, sixth, etc. positions (i.e. at the even positions) are multiplied by `3`.
- Sum these results.

If this sum is divisible by `10`, the checksum is `0`. Otherwise the checksum has the following formula:

_`checksum = 10 - (sum mod 10)`_

For example, calculate the checksum for `400330101839` (12 digits):

_`4 * 1 + 0 * 3 + 0 * 1 + 3 * 3 + 3 * 1 + 0 * 3 + 1 * 1 + 0 * 3 + 1 * 1 + 8 * 3 + 3 * 1 + 9 * 3 = 4 + 0 + 0 + 9 + 3 + 0 + 1 + 0 + 1 + 24 + 3 + 27 = 72`_

_`10 - (72 mod 10) = 8 => Checksum: 8`_

Thus, the `EAN-Code` is `4003301018398` (12 digits followed by single-digit checksum).

Validate a given `EAN-Code`. Return `True` if the given `EAN-Code` is valid, otherwise `False`.

### **_Examples_**

```
Input: validate_ean('4003301018398') => Output: True

Input: validate_ean('9783815820865') => Output: True

Input: validate_ean('9783815820864') => Output: False

Input: validate_ean('9783827317100') => Output: True
```

**_NOTES:_**

- You can assume the given code is syntactically valid, i.e. it only consists of numbers and it exactly has a length of `13` characters.

#

<br />

# Challenge 024 Pairs Of Integers From 0 To N

My solution -> *[024_pairs_of_integers_from_0_to_n](024_pairs_of_integers_from_0_to_n.py)*

## **_Task condition:_**

Write a function that accepts an integer argument `n` and generates an array containing the pairs of integers `[a, b]` that satisfy the condition

_`0 <= a <= b <= n`_

The pairs should be sorted by increasing values of `a`, then by increasing values of `b`.

### **_Examples_**

```
Input: generate_pairs(2) => Output: [[0, 0], [0, 1], [0, 2], [1, 1], [1, 2], [2, 2]]

Input: generate_pairs(0) => Output: [[0, 0]]
```

#

<br />

# Challenge 025 Simple Letter Removal

My solution -> *[025_simple_letter_removal](025_simple_letter_removal.py)*

## **_Task condition:_**

You will be given a lower case string and your task will be to remove `k` characters from that string using the following rule:

- first remove all letter 'a', followed by letter 'b', then 'c', etc...
- remove the leftmost character first.

### **_Examples_**

```
Input: solve('abracadabra', 1) => Output: 'bracadabra'

Input: solve('abracadabra', 2) => Output: 'brcadabra'

Input: solve('abracadabra', 6) => Output: 'rcdbr'

Input: solve('abracadabra', 8) => Output: 'rdr'

Input: solve('abracadabra',50) => Output: ''
```

#

<br />

# Challenge 026 Pull Your Words Together, Man!

My solution -> *[026_pull_your_words_together_man](026_pull_your_words_together_man.py)*

## **_Task condition:_**

Your friend Robbie has successfully created an AI that is capable of communicating in English!

Robbie's almost done with the project, however the machine's output isn't working as expected. Here's a sample of a sentence that it outputs:

```
["this","is","a","sentence"]
```

Every time that it tries to say a sentence, instead of formatting it in normal English orthography, it just outputs a list of words.

Robbie has pulled multiple all-nighters to get this project finished, and he needs some beauty sleep. So, he wants you to write the last part of his code, a `sentencify` function, which takes the output that the machine gives, and formats it into proper English orthography.

Your function should:

1. Capitalise the first letter of the first word.
2. Add a period (`.`) to the end of the sentence.
3. Join the words into a complete string, with spaces.
4. Do no other manipulation on the words.

### **_Examples_**

```
Input: sentencify(["i", "am", "an", "AI"]) => Output: "I am an AI."

Input: sentencify(["yes"]) => Output: "Yes."

Input: sentencify(["FIELDS", "of", "CORN", "are", "to", "be", "sown"]) => Output: "FIELDS of CORN are to be sown."

Input: sentencify(["i'm", "afraid", "I", "can't", "let", "you", "do", "that"]) => Output: "I'm afraid I can't let you do that."
```

#

<br />

# Challenge 027 Likes Vs Dislikes

My solution -> *[027_likes_vs_dislikes](027_likes_vs_dislikes.py)*

## **_Task condition:_**

YouTube had a like and a dislike button, which allowed users to express their opinions about particular content. It was set up in such a way that you cannot like and dislike a video at the same time. There are two other interesting rules to be noted about the interface: Pressing a button, which is already active, will undo your press. If you press the like button after pressing the dislike button, the like button overwrites the previous "Dislike" state. The same is true for the other way round.

Create a function that takes in a list of button inputs and returns the final state.

### **_Examples_**

```
Input: like_or_dislike([Dislike]) => Output: Dislike

Input: like_or_dislike([Like, Like]) => Output: Nothing

Input: like_or_dislike([Dislike, Like]) => Output: Like

Input: like_or_dislike([Like, Dislike, Dislike]) => Output: Nothing
```

**_NOTES:_**

- If no button is currently active, return `Nothing`.
- If the list is empty, return `Nothing`.

#

<br />

# Challenge 028 Initialize My Name

My solution -> *[028_Initialize_my_name](028_Initialize_my_name.py)*

## **_Task condition:_**

Some people just have a first name; some people have first and last names and some people have first, middle and last names.

You task is to initialize the middle names (if there is any).

### **_Examples_**

```
Input: initialize_names('Jack Ryan') => Output: 'Jack Ryan'

Input: initialize_names('Lois Mary Lane') => Output: 'Lois M. Lane'

Input: initialize_names('Dimitri') => Output: 'Dimitri'

Input: initialize_names('Alice Betty Catherine Davis') => Output: 'Alice B. C. Davis'
```

#

<br />

# Challenge 029 Find The Divisors!

My solution -> *[029_find_the_divisors](029_find_the_divisors.py)*

## **_Task condition:_**

Create a function named `divisors` that takes an integer `n > 1` and returns an array with all of the integer's divisors(except for 1 and the number itself), from smallest to largest. If the number is prime return the string `'(integer) is prime'`.

### **_Examples_**

```
Input: divisors(12) => Output: [2, 3, 4, 6]

Input: divisors(25) => Output: [5]

Input: divisors(13) => Output: '13 is prime'
```

#

<br />

# Challenge 030 Add Commas To A Number

My solution -> *[030_add_commas_to_a_number](030_add_commas_to_a_number.py)*

## **_Task condition:_**

Your task is to convert a given number into a string with commas added for easier readability. The number should be rounded to 3 decimal places and the commas should be added at intervals of three digits before the decimal point. There does not need to be a comma at the end of the number.

You will receive both positive and negative numbers.

### **_Examples_**

```
Input: commas(1) => Output: "1"

Input: commas(1000) => Output: "1,000"

Input: commas(100.2346) => Output: "100.235"

Input: commas(1000000000.23) => Output: "1,000,000,000.23"

Input: commas(-1) => Output: "-1"

Input: commas(-1000000.123) => Output: "-1,000,000.123"
```

#

<br />

# Challenge 031 Even Odd Pattern #1

My solution -> *[031_even_odd_pattern_1](031_even_odd_pattern_1.py)*

## **_Task condition:_**

Write a function that takes an `list` of numbers and returns a number.

See the examples and try to guess the pattern.

### **_Examples_**

```
Input: even_odd([1, 2, 6, 1, 6, 3, 1, 9, 6]) => Output: 393

Input: even_odd([1, 2, 3]) => Output: 5

Input: even_odd([0, 2, 3]) => Output: 3

Input: even_odd([1, 0, 3]) => Output: 3

Input: even_odd([3, 2]) => Output: 6
```

#

<br />

# Challenge 032 World Bits War

My solution -> *[032_world_bits_war](032_world_bits_war.py)*

## **_Task condition:_**

The war has expanded and become dirtier and meaner; both even and odd numbers will fight with their pointy `1s`. And negative integers are coming into play as well, with, `"ça va sans dire"`, a negative contribution (think of them as spies or saboteurs).

A number's strength is determined by the number of set bits (`1s`) in its binary representation. Negative integers work against their own side so their strength is negative. For example `-5 = -101` has strength `-2` and `+5 = +101` has strength `+2`.

The side with the largest cumulated strength wins.

Again, three possible outcomes: `odds win`, `evens win` and `tie`.

### **_Examples_**

```
Input: bits_war([1, 5, 12]) => Output: "odds win" // 1 + 101 vs 1100, 3 vs 2

Input: bits_war([7, -3, 20]) => Output: "evens win" // 111 - 11  vs 10100, 3 - 2 vs 2

Input: bits_war([7, -3, -2, 6]) => Output: "tie" // 111 - 11  vs -1 + 110, 3 - 2 vs -1 + 2
```

#

<br />

# Challenge 033 Check If Two Words Are Isomorphic To Each Other

My solution -> *[033_check_if_two_words_are_isomorphic_to_each_other](033_check_if_two_words_are_isomorphic_to_each_other.py)*

## **_Task condition:_**

Two strings `a` and `b` are called isomorphic if there is a one to one mapping possible for every character of `a` to every character of `b`. And all occurrences of every character in `a` map to same character in `b`.

You will create a function that return `True` if two given strings are isomorphic to each other, and `False` otherwise. Remember that order is important.

Your solution must be able to handle words with more than 10 characters.

### **_Examples_**

```
Input: isomorph("CBAABC", "DEFFED") => Output: True

Input: isomorph("XXX", "YYY") => Output: True

Input: isomorph("RAMBUNCTIOUSLY", "THERMODYNAMICS") => Output: True

Input: isomorph("AB", "CC") => Output: False

Input: isomorph("XXY", "XYY") => Output: False

Input: isomorph("ABAB", "CD") => Output: False
```

#

<br />

# Challenge 034 Separating Strings

My solution -> *[034_separating_strings](034_separating_strings.py)*

## **_Task condition:_**

Create a function that takes a string and separates it into a sequence of letters.

The array will be formatted as so:

```
[['J','L','L','M'],
 ['u','i','i','a'],
 ['s','v','f','n'],
 ['t','e','e','']]
```

The function should separate each word into individual letters, with the first word in the sentence having its letters in the 0th index of each 2nd dimension array, and so on.

Shorter words will have an empty string in the place once the word has already been mapped out. (See the last element in the last part of the array.)

### **_Examples_**

```
Input: sep_str("Just Live Life Man")

Output:

    [['J','L','L','M'],
     ['u','i','i','a'],
     ['s','v','f','n'],
     ['t','e','e','']]

-----------------------------

Input: sep_str("The Mitochondria is the powerhouse of the cell")

Output:

    [[ 'T', 'M', 'i', 't', 'p', 'o', 't', 'c' ],
     [ 'h', 'i', 's', 'h', 'o', 'f', 'h', 'e' ],
     [ 'e', 't', '', 'e', 'w', '', 'e', 'l' ],
     [ '', 'o', '', '', 'e', '', '', 'l' ],
     [ '', 'c', '', '', 'r', '', '', '' ],
     [ '', 'h', '', '', 'h', '', '', '' ],
     [ '', 'o', '', '', 'o', '', '', '' ],
     [ '', 'n', '', '', 'u', '', '', '' ],
     [ '', 'd', '', '', 's', '', '', '' ],
     [ '', 'r', '', '', 'e', '', '', '' ],
     [ '', 'i', '', '', '', '', '', '' ],
     [ '', 'a', '', '', '', '', '', '' ]]
```
#

<br />

# Challenge 035 The Queen On The Chessboard

My solution -> *[035_the_queen_on_the_chessboard](035_the_queen_on_the_chessboard.py)*

## **_Task condition:_**

In chess, the `queen` can be moved across any number of unoccupied squares in a straight line vertically, horizontally, or diagonally, thus combining the moves of the rook and bishop.

Given the square of a queen on a chessboard, your function must output an array of the squares the queen can move to. Squares are represented as strings using chess algebraic notation.

### Input

- A valid input position is a string of one letter from `A` to `H` followed by a digit from `1` to `8`, for example `"A1"`, `"C8"`, `"B3"`.
- If the input is anything else (e.g. not a string, or an invalid position such as `A10` or `H0`), return an empty array.

### Output

An array of positions (strings). It should be sorted in lexicographical order and should not include the starting square of the queen.

### **_Examples_**

```
Input: available_moves("A1")

Output: ["A2", "A3", "A4", "A5", "A6", "A7", "A8", "B1", "B2", "C1", "C3", "D1", "D4", "E1", "E5", "F1", "F6", "G1", "G7", "H1", "H8"]

     A   B   C   D   E   F   G   H
   + - + - + - + - + - + - + - + - +
1  | Q | x | x | x | x | x | x | x |
   + - + - + - + - + - + - + - + - +
2  | x | x |   |   |   |   |   |   |
   + - + - + - + - + - + - + - + - +
3  | x |   | x |   |   |   |   |   |
   + - + - + - + - + - + - + - + - +
4  | x |   |   | x |   |   |   |   |
   + - + - + - + - + - + - + - + - +
5  | x |   |   |   | x |   |   |   |
   + - + - + - + - + - + - + - + - +
6  | x |   |   |   |   | x |   |   |
   + - + - + - + - + - + - + - + - +
7  | x |   |   |   |   |   | x |   |
   + - + - + - + - + - + - + - + - +
8  | x |   |   |   |   |   |   | x |
   + - + - + - + - + - + - + - + - +
   
Q = queen
x = available move
```

#

<br />

# Challenge 036 Ping-Pong Service Problem

My solution -> *[036_ping_pong_service_problem](036_ping_pong_service_problem.py)*

## **_Task condition:_**

Playing ping-pong can be really fun!

Unfortunately, after a long and exciting play, you can forget whose service turn it is. Let's do something about that!

Write a function that takes as its parameter the current score as a string separated by `:`, and returns `"first"` or `"second"` depending on whose service turn it is.

We're playing old-school, so the rule is that players take turns after every five services. That is until the score is `20:20` - from that moment each player serves twice, in turn.

There's no need to check if the passed parameter is valid - the score will be always provided in correct syntax and you don't need to check if one of the players has already won - that won't be the case.

The game ends when one of the players reaches `21` points with a minimum `2` point lead.

After a score of `20:20`, the winner will be the first player to reach a `2` point lead.

### **_Examples_**

```
Input: print(service('0:0')) => Output: 'first'

Input: print(service('3:2')) => Output: 'second'

Input: print(service('21:20')) => Output: 'first'

Input: print(service('21:22')) => Output: 'second'
```

#

<br />

# Challenge 037 X Marks The Spot!

My solution -> *[037_x_marks_the_spot](037_x_marks_the_spot.py)*

## **_Task condition:_**

Write a function that takes in a positive integer `n` and returns an `n x n` matrix with an `X` in the middle. The `X` will be represented by `1's` and the rest will be `0's`.

### **_Examples_**

```
Input: 5

[[1, 0, 0, 0, 1],
 [0, 1, 0, 1, 0],
 [0, 0, 1, 0, 0],
 [0, 1, 0, 1, 0],
 [1, 0, 0, 0, 1]]

--------------------

Input: 6

[[1, 0, 0, 0, 0, 1],
 [0, 1, 0, 0, 1, 0],
 [0, 0, 1, 1, 0, 0],
 [0, 0, 1, 1, 0, 0],
 [0, 1, 0, 0, 1, 0],
 [1, 0, 0, 0, 0, 1]]
```

#

<br />

# Challenge 038 Chess Piece Values

My solution -> *[038_chess_piece_values](038_chess_piece_values.py)*

## **_Task condition:_**

Complete the function that accepts two arguments, an 8x8 array representing a chess board and a string. Depending on the value of the string which can be either `"white"` or `"black"`, calculate the value of the pieces on the table for the corresponding player (white or black).

Empty fields will be marked as a space, while the fields with pieces look like this:

```
"w-king"    - white king
"b-bishop"  - black bishop
"w-pawn"    - white pawn
```

...and so on. There is an object available for you holding the value of each piece:

```
values = {
    "queen": 9,
    "rook": 5,
    "bishop": 3,
    "knight": 3,
    "pawn": 1,
}
```

This is a rough estimation and the real piece value depends on other factors in game as well, such as the game being a closed or open one, which can favor either knights or bishops. But for our purposes we will use the mentioned values.

### **_Examples_**

```
board = [
   [" ", " ", " ", " ", " ", " ", " ", " "],
   [" ", " ", "b-queen", " ", " ", " ", " ", "w-queen"],
   [" ", "b-king", " ", " ", "w-rook", " ", " ", " "],
   [" ", " ", " ", " ", " ", " ", " ", " "],
   [" ", " ", " ", " ", " ", " ", " ", " "],
   ["w-king", " ", " ", " ", " ", " ", " ", " "],
   [" ", " ", " ", " ", " ", " ", " ", " "],
   [" ", " ", " ", " ", " ", " ", " ", " "]
]

Input: pieces_value(board, 'white') => Output: 14 (queen, rook)

Input: pieces_value(board, 'black') => Output: 9 (queen)

-------------------------------------------------

board = [
   [" ", " ", " ", " ", " ", " ", " ", " "],
   [" ", " ", "b-queen", " ", " ", " ", " ", "w-queen"],
   [" ", "b-king", " ", "b-pawn", "w-rook", " ", " ", " "],
   [" ", " ", " ", " ", "w-pawn", " ", " ", " "],
   [" ", " ", " ", " ", " ", "w-bishop", " ", " "],
   ["w-king", " ", " ", " ", " ", " ", " ", " "],
   [" ", " ", " ", "b-pawn", " ", " ", " ", " "],
   [" ", " ", " ", " ", " ", " ", " ", " "]
]

Input: pieces_value(board, 'white') => Output: 18 (queen, rook, pawn, bishop)

Input: pieces_value(board, 'black') => Output: 11 (queen, 2 pawns)
```

**_NOTES:_**

- The value of a king cannot be estimated because without it the game would be over, so DO NOT take into consideration the value of the king. You will not be tested for invalid input.

#

<br />

# Challenge 039 Mr. Safety's Treasures

My solution -> *[039_mr_safetys_treasures](039_mr_safetys_treasures.py)*

## **_Task condition:_**

Mr. Safety loves numeric locks and his Nokia 3310. He locked almost everything in his house. He is so smart and he doesn't need to remember the combinations. He has an algorithm to generate new passcodes on his Nokia cell phone.

Can you crack his numeric locks? Mr. Safety's treasures wait for you. Write an algorithm to open his numeric locks. Can you do it without his Nokia 3310?

**_Input_**

The `message` input string consists of lowercase and upercase characters. It's a real object that you want to unlock.

**_Output_**

Return a string that only consists of digits. 

### **_Examples_**

```
Input: unlock("Nokia") => Output: "66542"

Input: unlock("Valut") => Output: "82588"

Input: unlock("toilet") => Output: "864538"
```

#

<br />

# Challenge 040 Card Game

My solution -> *[040_card_game](040_card_game.py)*

## **_Task condition:_**

Lеt's create function to play cards. You receive 3 arguments: `card1` and `card2` are cards from a single deck; `trump` is the main suit, which beats all others.

You have a preloaded `deck` (in case you need it):

```
deck = ["joker","2♣","3♣","4♣","5♣","6♣","7♣","8♣","9♣","10♣","J♣","Q♣","K♣","A♣",
                "2♦","3♦","4♦","5♦","6♦","7♦","8♦","9♦","10♦","J♦","Q♦","K♦","A♦",
                "2♥","3♥","4♥","5♥","6♥","7♥","8♥","9♥","10♥","J♥","Q♥","K♥","A♥",
                "2♠","3♠","4♠","5♠","6♠","7♠","8♠","9♠","10♠","J♠","Q♠","K♠","A♠"]
```

**_Game rules_**

- If both cards have the same suit, the higher one wins
- If both cards have trump, the higher one wins
- If the cards have different suits and no one has trump, return `"Let us play again."`
- If one card has trump, but not the other, the one with the trump wins
- If there is a winner, return `"The first/second card won."`
- If the two cards are the same, return `"Someone cheats."`
- The joker always wins

### **_Examples_**

```
Input: card_game("3♣", "Q♣", "♦") => Output: "The second card won."

Input: card_game("5♥", "A♣", "♦") => Output: "Let us play again."

Input: card_game("8♠", "8♠", "♣") => Output: "Someone cheats."

Input: card_game("2♦", "A♠", "♦") => Output: "The first card won."

Input: card_game("joker", "joker", "♦") => Output: "Someone cheats."
```

#

<br />

# Challenge 041 Consecutive Count

My solution -> *[041_consecutive_count](041_consecutive_count.py)*

## **_Task condition:_**

I want to know the size of the longest consecutive elements of `X` in `Y`. You will receive two arguments: `items` and `key`. Return the length of the longest segment of consecutive `keys` in the given `items`.

### **_Examples_**

```
Input: get_consective_items(90000, 0) => Output: 4

Input: get_consective_items("abcdaaadse", "a") => Output: 3

Input: get_consective_items("abcdaaadse", "z") => Output: 0
```

**_NOTES:_**

- The items and the key will be either an integer or a string (consisting of letters only)
- If the key does not appear in the items, return `0`

#

<br />

# Challenge 042 Simple String Indices

My solution -> *[042_simple_string_indices](042_simple_string_indices.py)*

## **_Task condition:_**

You will be given a `string with brackets` and an `index of an opening bracket` and your task will be to `return the index of the matching closing bracket`. Both the input and returned index are 0-based. An opening brace will always have a closing brace. Return `-1` if there is no answer.

### **_Examples_**

```
Input: solve("((1)23(45))(aB)", 0) => Output: 10 -- the opening brace at index 0 matches the closing brace at index 10

Input: solve("((1)23(45))(aB)", 1) => Output: 3

Input: solve("((1)23(45))(aB)", 2) => Output: -1 -- there is no opening bracket at index 2, so return -1

Input: solve("((1)23(45))(aB)", 6) => Output: 9

Input: solve("((1)23(45))(aB)", 11) => Output: 14

Input: solve("((>)|?(*'))(yZ)", 11) => Output: 14
```

**_NOTES:_**

- Input will consist of letters, numbers and special characters, but no spaces. The only brackets will be `(` and `)`. 

#

<br />

# Challenge 043 Prime Reduction

My solution -> *[043_prime_reduction](043_prime_reduction.py)*

## **_Task condition:_**

Consider the prime number `23`. If we sum the square of its digits we get: `2^2 + 3^2 = 13`, then for `13: 1^2 + 3^2 = 10`, and finally for `10: 1^2 + 0^2 = 1`.

Similarly, if we start with prime number `7`, the sequence is: `7 -> 49 -> 97 -> 130 -> 10 -> 1`.

Given a range, how many primes within that range will eventually end up being `1`?

The upperbound for the range is `50,000`. A range of `(2,25)` means that: `2 <= n < 25`.

### **_Examples_**

```
Input: solve(1, 25) => Output: 4

Input: solve(100, 1000) => Output: 28

Input: solve(100, 2000) => Output: 47

Input: solve(100, 3000) => Output: 65

Input: solve(100, 4000) => Output: 95
```

#

<br />

# Challenge 044 Find Cracker

My solution -> *[044_find_cracker](044_find_cracker.py)*

## **_Task condition:_**

Someone was hacking the score. Each student's record is given as an array The objects in the array are given again as an array of scores for each name and total score.

For example:

```
arr = [
  ["name1", 445, ["B", "A", "A", "C", "A", "A"]],
  ["name2", 110, ["B", "A", "A", "A"]],
  ["name3", 200, ["B", "A", "A", "C"]],
  ["name4", 200, ["A", "A", "A", "A", "A", "A", "A"]]
]
```

The scores for each grade is:

- A: 30 points
- B: 20 points
- C: 10 points
- D: 5 points
- Everything else: 0 points

If there are `5` or more courses and all courses has a grade of `B` or above, additional `20` points are awarded. After all the calculations, the total score should be capped at `200` points.

Returns the name of the hacked name as an array when scoring with this rule. 

### **_Examples_**

```
arr = [
  ["name1", 445, ["B", "A", "A", "C", "A", "A"]],     # name1 total point is over 200 => hacked
  ["name2", 110, ["B", "A", "A", "A"]],               # name2 point is right
  ["name3", 200, ["B", "A", "A", "C"]],               # name3 point is 200 but real point is 90 => hacked
  ["name4", 200, ["A", "A", "A", "A", "A", "A", "A"]] # name4 point is right
]

Input: find_hack(arr) => Output: ["name1", "name3"]
```

#

<br />

# Challenge 045 Countdown - Longest Word

My solution -> *[045_countdown_longest_word](045_countdown_longest_word.py)*

## **_Task condition:_**

Countdown is a British game show with number and word puzzles. The letters round consists of the contestant picking 9 shuffled letters - either picking from the vowel pile or the consonant pile. The contestants are given 30 seconds to try to come up with the longest English word they can think of with the available letters - letters can not be used more than once unless there is another of the same character.

Given an uppercase `9 letter` string, `letters`, find the longest word that can be made with some or all of the letters. The preloaded array `words` contains a bunch of uppercase words that you will have to loop through. Only return the longest word; if there is more than one, return the words of the same lengths in alphabetical order. If there are no words that can be made from the letters given, return `None`.

### **_Examples_**

```
Input: longest_word("ZZZZZZZZZ") => Output: None

Input: longest_word("POVMERKIA") => Output: ["VAMPIRE"]

Input: longest_word("DVAVPALEM") => Output: ["PALMED", "VALVED", "VAMPED"]
```

#

<br />

# Challenge 046 Custom FizzBuzz Array

My solution -> *[046_custom_fizz_buzz_array](046_custom_fizz_buzz_array.py)*

## **_Task condition:_**

Write a function that returns a (custom) FizzBuzz sequence of the numbers `1 to 100`.

The function should be able to take up to 4 arguments:

- The 1st and 2nd arguments are strings, `"Fizz"` and `"Buzz"` by default;
- The 3rd and 4th arguments are integers, `3` and `5` by default.

Thus, when the function is called without arguments, it will return the classic FizzBuzz sequence up to 100:

```
fizz_buzz_custom() --> [ 1, 2, "Fizz", 4, "Buzz", "Fizz", 7, ... 14, "FizzBuzz", 16, 17, ... 98, "Fizz", "Buzz" ]
```

When the function is called with (up to 4) arguments, it should return a custom FizzBuzz sequence, for example:

```
fizz_buzz_custom('Hey', 'There')      -->  [ 1, 2, "Hey", 4, "There", "Hey", ... ]

fizz_buzz_custom('Foo', 'Bar', 2, 3)  -->  [ 1, "Foo", "Bar", "Foo", 5, "FooBar", 7, ... ]
```

### **_Examples_**

```
Input: fizz_buzz_custom()[15] => Output: 16

Input: fizz_buzz_custom()[44] => Output: "FizzBuzz" (45 is divisible by 3 and 5)

Input: fizz_buzz_custom('Hey', 'There')[25] => Output: 26

Input: fizz_buzz_custom('Hey', 'There')[11] => Output: "Hey" (12 is divisible by 3)

Input: fizz_buzz_custom("What's ", "up?", 3, 7)[80] => Output: "What's " (81 is divisible by 3)
```

**_NOTES:_**

- The function must return the sequence as a `list`. 

#

<br />

# Challenge 047 Disgruntled Employee

My solution -> *[047_disgruntled_employee](047_disgruntled_employee.py)*

## **_Task condition:_**

Sir Bobsworth is a custodian at a local data center. As he suspected, Bobsworth recently found out he is to be fired on his birthday after years of pouring his soul into maintaining the facility.

Bobsworth, however, has other plans.

Bobsworth knows there are `1` to `n` switches in the breaker box of the data center. Moving from switch `1` to `n`, Bob first flips every switch off. Beginning from the first switch again, Bob then flips `every 2nd` switch. Once again starting from the first switch, Bob then flips `every 3rd` switch. Bob continues this pattern until he flips every `nth` switch & makes `n` passes.

At the end of Bobsworth's mayhem, how many switches are turned off?

Create the function `off(n)`, that receives the `nth` switch as argument `n`. The function should return an ascending array containing all of the switch numbers that remain off after Bob completes his revenge.

### **_Examples_**

```
Input: off(1) => Output: [1]

Input: off(2) => Output: [1]

Input: off(4) => Output: [1, 4]
```

**_NOTES:_**

- The parameter `n` will always be a `number >= 1`.

#

<br />

# Challenge 048 FizzBuzz Backwards

My solution -> *[048_fizz_buzz_backwards](048_fizz_buzz_backwards.py)*

## **_Task condition:_**

Traditionally in `FizzBuzz`, multiples of `3` are replaced by `"Fizz"` and multiples of `5` are replaced by `"Buzz"`. But we could also play `FizzBuzz` with any other integer pair `[n, m]` whose multiples are replaced with `Fizz` and `Buzz`.

For a sequence of numbers, `Fizzes`, `Buzzes` and `FizzBuzzes`, find the numbers whose multiples are being replaced by `Fizz` and `Buzz`. Return them as an array `[n, m]`.

The `Fizz` and `Buzz` numbers will always be integers between `1` and `50`, and the sequence will have a maximum length of `100`. The `Fizz` and `Buzz` numbers might be equal, and might be equal to `1`.

### **_Examples_**

```
Classic FizzBuzz; multiples of 3 are replaced by Fizz, multiples of 5 are replaced by Buzz:

Input: reverse_fizz_buzz([1, 2, "Fizz", 4, "Buzz", 6]) => Output: [3, 5]


Multiples of 2 are replaced by Fizz, multiples of 3 are replaced by Buzz:

Input: reverse_fizz_buzz([1, "Fizz", "Buzz", "Fizz", 5, "FizzBuzz"]) => Output: [2, 3]


Multiples of 2 are replaced by Fizz and Buzz:

Input: reverse_fizz_buzz([1, "FizzBuzz", 3, "FizzBuzz", 5, "FizzBuzz"]) => Output: [2, 2]


Fizz = 1, Buzz = 6:

Input: reverse_fizz_buzz(["Fizz", "Fizz", "Fizz", "Fizz", "Fizz", "FizzBuzz"]) => Output: [1, 6]
```

#

<br />

# Challenge 049 Surrounding Primes For A Value

My solution -> *[049_surrounding_primes_for_a_value](049_surrounding_primes_for_a_value.py)*

## **_Task condition:_**

We need a `function prime_bef_aft()` that gives the `largest prime` below a certain given value `n`, `bef_prime` and the smallest prime larger than this value, `aft_prime`.

The result should be output in a list like the following:

```
prime_bef_aft(n) => [befPrime, aftPrime]
```

If `n` is a prime number it will give two primes, n will not be included in the result.

### **_Examples_**

```
Input: prime_bef_aft(100) => Output: [97, 101]

Input: prime_bef_aft(97) => Output: [89, 101]

Input: prime_bef_aft(101) => Output: [97, 103]
```

**_NOTES:_**

- Range for the random tests: `1000 <= n <= 200000`.
- The extreme and special case `n = 2` will not be considered for the tests.

#

<br />

# Challenge 050 Closest And Smallest

My solution -> *[050_closest_and_smallest](050_closest_and_smallest.py)*

## **_Task condition:_**

Create a function `closest(strng)`. Input is a string `strng` of `n` positive numbers `(n = 0 or n >= 2)`. Let us call `weight` of a number the sum of its digits. For example `99` will have `"weight" 18`, `100` will have `"weight" 1`. Two numbers are `"close"` if the difference of their weights is small.

For each number in strng calculate its `"weight"` and then find two numbers of strng that have:

- the smallest difference of weights ie that are the closest;
- with the smallest weights;
- and with the smallest indices (or ranks, numbered from 0) in strng;

Function should return an array of two arrays, each subarray in the following format:

```
[number-weight, index in strng of the corresponding number, original corresponding number in strng]
```

The two subarrays are sorted in `ascending` order by their number weights if these weights are different, by their indexes in the string if they have the same weights.

### **_Examples_**

```
Input: closest("103 123 4444 99 2000") => Output: [[2, 4, 2000], [4, 0, 103]]

The weights are 4, 6, 16, 18, 2 (ie 2, 4, 6, 16, 18) closest() should return [[2, 4, 2000], [4, 0, 103]], because 2000 and 103 have for weight 2 and 4, their indexes in strng are 4 and 0. The smallest difference is 2. 4 (for 103) and 6 (for 123) have a difference of 2 too but they are not 
the smallest ones with a difference of 2 between their weights.

....................

Input: closest("80 71 62 53") => Output: [[8, 0, 80], [8, 1, 71]]

All the weights are 8. closest() should return [[8, 0, 80], [8, 1, 71]]
71 and 62 have also:
- the smallest weights (which is 8 for all)
- the smallest difference of weights (which is 0 for all pairs)
- but not the smallest indices in strng.

....................

Input: closest("444 2000 445 544") => Output: [[13, 2, 445], [13, 3, 544]]

The weights are 12, 2, 13, 13. closest() should return [[13, 2, 445], [13, 3, 544]] 
444 and 2000 have the smallest weights (12 and 2) but not the smallest difference of weights - they are not the closest.
Here the smallest difference is 0 and in the result the indexes are in ascending order.

...................

Input: closest("444 2000 445 644 2001 1002") => Output: [[3, 4, 2001], [3, 5, 1002]]

Here the smallest difference is 0 and in the result the indexes are in ascending order.
...................

Input: closest("239382 162 254765 182 485944 468751 49780 108 54") => Output: [[9, 1, 162], [9, 7, 108]]

The weights are: 27, 9, 29, 11, 34, 31, 28, 9, 9. closest() should return  [[9, 1, 162], [9, 7, 108]].
108 and 54 have the smallest difference of weights too, they also have the smallest weights but they don't have the smallest ranks in the original string.
..................

Input: closest("54 239382 162 254765 182 485944 468751 49780 108") => Output: [[9, 0, 54], [9, 2, 162]]

```

**_NOTES:_**

-  If `n == 0 closest("")` should return `[]`.

#

<br />

# Challenge 051 Rot13

My solution -> *[051_rot13](051_rot13.py)*

## **_Task condition:_**

ROT13 is a simple letter substitution cipher that replaces a letter with the letter 13 letters after it in the alphabet. ROT13 is an example of the Caesar cipher.

Create a function that takes a string and returns the string ciphered with Rot13. If there are numbers or special characters included in the string, they should be returned as they are. Only letters from the latin/english alphabet should be shifted, like in the original Rot13 "implementation".

### **_Examples_**

```
Input: rot13('test') => Output: 'grfg'

Input: rot13('Test') => Output: 'Grfg'

Input: rot13('aA bB zZ 1234 *!?%') => Output: 'nN oO mM 1234 *!?%'
```

**_NOTES:_**

- Please note that using `encode` is considered cheating.

#

<br />

# Challenge 052 The Road-Kill Detective

My solution -> *[052_the_road_kill_detective](052_the_road_kill_detective.py)*

## **_Task condition:_**

My name is State Trooper Mark ("skidmark" ) McDingle. My job is maintaining 117 miles of the Interstate, keeping it clean and clear of dead varmints. It is a serious job and I take my job seriously.

I am the **Road-Kill Detective**

Every time I find some dead critter I scrape it up and record what type it was in my dead-critter notebook. Mostly I just cruise up and down the interstate and only find a few racoons or the occasional squirrel... But recently the road-kill has become much more exotic. There must be some illegal private zoo back in the woods with a major security problem. But that's none of my business... Anything beyond the fog-line is out of my jurisdiction.

### **_Evidence_**

Here are some photos of what I came across last week:

- There was a thing that looked like a **_hyena_** `==========h===yyyyyy===eeee=n==a========`
- a long black and white smudge that probably once was a **_penguin_** `======pe====nnnnnn=======================n=n=ng====u==iiii=iii==nn========================n=`
- and an unlucky **_bear_** that was hit going the other direction `=====r=rrr=rra=====eee======bb====b=======`

### **_Task_**

Even for a professional like me, the identification of flattened exotic animals is not always easy!

If it ever happens that I can't find all of the remains, or if there are gaps or other parts that I don't recognise, then I record it as `??` in my dead-critter notebook.

What I really need is a program that I can scan my photos into which can give back the correct answer straight away.

Something like this:

Input: photo (not null)
Output: the detected animal name, or `??` if unknown


### **_Examples_**

```
Input: road_kill("====l===e===r=======riuqs=====") => Output: "squirrel"

Input: road_kill("===g=eccc==kkkooBo=") => Output: "??"

Input: road_kill("==gggg=iiiiirrrr===aaaaaff==fffeee") => Output: "giraffe"
```

**_NOTES:_**

- An list of all `"known"` animals is preloaded in a variable called `ANIMALS`.

#

<br />

# Challenge 053 Count IP Addresses

My solution -> *[053_count_ip_addresses](053_count_ip_addresses.py)*

## **_Task condition:_**

Implement a function that receives two `IPv4` addresses, and returns the number of addresses between them (including the first one, excluding the last one).

All inputs will be valid `IPv4` addresses in the form of strings. The last address will always be greater than the first one.

### **_Examples_**

```
Input: ips_between("150.0.0.0", "150.0.0.1") => Output: 1

Input: ips_between("10.0.0.0", "10.0.0.50") => Output: 50

Input: ips_between("20.0.0.10", "20.0.1.0") => Output: 246

Input: ips_between("10.11.12.13", "10.11.13.0") => Output: 243

Input: ips_between("160.0.0.0", "160.0.1.0") => Output: 256

Input: ips_between("10.0.0.0", "10.0.1.0") => Output: 256

Input: ips_between("94.95.217.20", "240.137.22.216") => Output: 2452176324

Input: ips_between("236.4.19.226", "236.9.54.139") => Output: 336553
```

#

<br />

# Challenge 054 Integers: Recreation One

My solution -> *[054_integers_recreation_one](054_integers_recreation_one.py)*

## **_Task condition:_**

Find all integers between `m` and `n` (`m` and `n` are integers with `1 <= m <= n`) such that the `sum` of their squared divisors is itself a square.

We will return an array of subarrays.

The subarrays will have two elements: first the number the squared divisors of which is a square and then the sum of the squared divisors.

`1, 246, 2, 123, 3, 82, 6, 41` are the divisors of number `246`.

Squaring these divisors we get: `1, 60516, 4, 15129, 9, 6724, 36, 1681`.

The `sum` of these squares is `84100` which is `290 * 290`.

### **_Examples_**

```
Input: list_squared(1, 250) => Output: [[1, 1], [42, 2500], [246, 84100]]

Input: list_squared(42, 250) => Output: [[42, 2500], [246, 84100]]

Input: list_squared(250, 500) => Output: [[287, 84100]]
```

#

<br />

# Challenge 055 Mystery Function #1

My solution -> *[055_mystery_function_1](055_mystery_function_1.py)*

## **_Task condition:_**

There's a mystery function which is already available to use. It's a simple function called `mystery`. It accepts a string as a parameter and outputs a string. The exercise depends on guessing what this function actually does.

You can call the mystery function like this:

```
my_output = mystery("my_input")
```

Using your own test cases, try to call the mystery function with different input strings and try to analyze its output in order to guess what is does. You are free to call the mystery function in your own test cases however you want.

When you think you've understood how my mystery function works, prove it by reimplementing its logic in a function that you should call `'solved(x)'`. To validate your code, your function `'solved'` should return the same output as my function `'mystery'` given the same inputs.

### **_Examples_**

```
Input: solved("Hello World") => Output: "HWdellloor"

Input: solved("foobar") => Output: "abfoor"

Input: solved("I see what you did there!") => Output: "     !Iaddeeeehhirsttuwy"

Input: solved("") => Output: ""

Input: solved("abcd") => Output: "abcd"

Input: solved("abcde") => Output: "abde"
```

#

<br />

# Challenge 056 Feynman's Square Question

My solution -> *[056_feynmans_square_question](056_feynmans_square_question.py)*

## **_Task condition:_**

Richard Phillips Feynman was a well-known American physicist and a recipient of the Nobel Prize in Physics. He worked in theoretical physics and pioneered the field of quantum computing.

Recently, an old farmer found some papers and notes that are believed to have belonged to Feynman. Among notes about mesons and electromagnetism, there was a napkin where he wrote a simple puzzle: "how many different squares are there in a grid of `NxN` squares?".

For example, when `N=2`, the answer is `5`: the `2x2` square itself, plus the four `1x1` squares in its corners.

Complete the function that solves Feynman's question in general. The input to your function will always be a positive integer.

### **_Examples_**

```
Input: count_squares(1) => Output: 1

Input: count_squares(2) => Output: 5

Input: count_squares(3) => Output: 14

Input: count_squares(5) => Output: 55

Input: count_squares(8) => Output: 204

Input: count_squares(15) => Output: 1240
```

#

<br />

# Challenge 057 Part 1: Evil Programming Government Restrictions

My solution -> *[057_part_1_evil_programming_government_restrictions](057_part_1_evil_programming_government_restrictions.py)*

## **_Task condition:_**

The evil programming government has banned the use of numbers. Your task, if you choose to accept it is to return numbers, without using numbers.

Problems:

- You can't use number literals in your source code.
- You can't use the length property directly in your code.

Goal:

- You have to return `"I can write numbers like, 1, 2, 3.'"`.

### **_Examples_**

```
Input: print(anarchy()) => Output: "I can write numbers like, 1, 2, 3."
```

#

<br />

# Challenge 058 Find The Word Pair!

My solution -> *[058_find_the_word_pair.py](058_find_the_word_pair.py)*

## **_Task condition:_**

Given an array of `words` and a `target` compound word, your objective is to find the two words which combine into the target word, returning both words in the order they appear in the array, and their respective indices in the order they combine to form the target word. Words in the array you are given may repeat, but there will only be one unique pair that makes the target compound word. If there is no match found, return `None`.

### **_Examples_**

```
arr1 = ['super','bow','bowl','tar','get','book','let']
arr2 = ['bow','crystal','organic','ally','rain','line']
arr3 = ['top','main','tree','ally','fin','line']
arr4 = ['bel', 'bed', 'low', 'grab', 'be', 'knight']

Input: compound_match(arr1, 'superbowl') => Output: ['super','bowl', [0,2]]

Input: compound_match(arr2, 'crystalline') => Output: ['crystal','line', [1,5]]

Input: compound_match(arr2, 'rainbow') => Output: ['bow','rain', [4,0]]

Input: compound_match(arr2, 'organically') => Output: ['organic','ally', [2,3]]

Input: compound_match(arr3, 'mainline') => Output: ['main','line', [1,5]]

Input: compound_match(arr3, 'treetop') => Output: ['top','tree', [2,0]]

Input: compound_match(arr3, 'finally') => Output: ['ally','fin', [4,3]]

Input: compound_match(arr3, 'treefinally') => Output: None

Input: compound_match(arr4, 'below') => Output: ['low','be', [4,2]]

Input: compound_match(arr4, 'bellow') => Output: ['bel','low',[0,2]]

Input: compound_match(arr4, 'beknight') => Output: ['be','knight',[4,5]]
```

**_NOTES:_**

- Some arrays will be very long and may include duplicates, so keep an eye on efficiency.

#

<br />

# Challenge 059 If you can read this...

My solution -> *[059_if_you_can_read_this](059_if_you_can_read_this.py)*

## **_Task condition:_**

You'll have to translate a string to Pilot's alphabet (NATO phonetic alphabet).

```
NATO = {
    "A": "Alfa",
    "B": "Bravo",
    "C": "Charlie",
    "D": "Delta",
    "E": "Echo",
    "F": "Foxtrot",
    "G": "Golf",
    "H": "Hotel",
    "I": "India",
    "J": "Juliett",
    "K": "Kilo",
    "L": "Lima",
    "M": "Mike",
    "N": "November",
    "O": "Oscar",
    "P": "Papa",
    "Q": "Quebec",
    "R": "Romeo",
    "S": "Sierra",
    "T": "Tango",
    "U": "Uniform",
    "V": "Victor",
    "W": "Whiskey",
    "X": "Xray",
    "Y": "Yankee",
    "Z": "Zulu",
    "0": "Zero",
    "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four",
    "5": "Five",
    "6": "Six",
    "7": "Seven",
    "8": "Eight",
    "9": "Nine"
}
```

```
"IF YOU CAN READ THIS IM NEVER GONNA GIVE YOU UP NEVER GONNA LET YOU DOWN NEVER GONNA RUN AROUND AND DESERT YOU"

India Foxtrot Yankee Oscar Uniform Charlie Alpha
November Romeo Echo Alpha Delta Tango Hotel
India Sierra India Mike November Echo Victor Echo
Romeo Golf Oscar November November Alpha
Golf India Victor Echo Yankee Oscar Uniform
Uniform Papa November Echo Victor Echo Romeo
Golf Oscar November November Alpha Lima Echo
Tango Yankee Oscar Uniform Delta Oscar
Whiskey November November Echo Victor Echo
Romeo Golf Oscar November November Alpha
Romeo Uniform November Alpha Romeo Oscar Uniform
November Delta Alpha November Delta Delta Echo
Sierra Echo Romeo Tango Yankee Oscar Uniform
```

### Input:

`If, you can read?`

### Output:

`India Foxtrot , Yankee Oscar Uniform Charlie Alfa November Romeo Echo Alfa Delta ?`

### **_Examples_**

```
Input: print(to_nato('If you can read')) => Output: "India Foxtrot Yankee Oscar Uniform Charlie Alfa November Romeo Echo Alfa Delta"

Input: print(to_nato('Did not see that coming')) => Output: "Delta India Delta November Oscar Tango Sierra Echo Echo Tango Hotel Alfa Tango Charlie Oscar Mike India November Golf"

Input: print(to_nato('.d?d!')) => Output: ". Delta ? Delta !"
```

**_NOTES:_**

- There is a preloaded dictionary that you can use, named `NATO`. It uses uppercase keys, e.g. `NATO['A']` is `"Alfa"`.
- The set of used punctuation is `,.!?`.
- Punctuation should be kept in your return string, but spaces should not.
- `Xray` should not have a dash within.
- Every word and punctuation mark should be seperated by a space `' '`.
- There should be no trailing whitespace.

#

<br />

# Challenge 060 Factorial decomposition

My solution -> *[060_factorial_decomposition](060_factorial_decomposition.py)*

## **_Task condition:_**

The aim of the task is to decompose `n!` (factorial n) into its prime factors.

```
n = 12; decomp(12) -> "2^10 * 3^5 * 5^2 * 7 * 11"
since 12! is divisible by 2 ten times, by 3 five times, by 5 two times and by 7 and 11 only once.

n = 22; decomp(22) -> "2^19 * 3^9 * 5^4 * 7^3 * 11^2 * 13 * 17 * 19"

n = 25; decomp(25) -> 2^22 * 3^10 * 5^6 * 7^3 * 11^2 * 13 * 17 * 19 * 23
```

Prime numbers should be in increasing order. When the exponent of a prime is 1 don't put the exponent.

### **_Examples_**

```
Input: decomp(5) => Output: "2^3 * 3 * 5"

Input: decomp(14) => Output: "2^11 * 3^5 * 5^2 * 7^2 * 11 * 13"

Input: decomp(17) => Output: "2^15 * 3^6 * 5^3 * 7^2 * 11 * 13 * 17"

Input: decomp(22) => Output: "2^19 * 3^9 * 5^4 * 7^3 * 11^2 * 13 * 17 * 19"

Input: decomp(25) => Output: "2^22 * 3^10 * 5^6 * 7^3 * 11^2 * 13 * 17 * 19 * 23"

Input: decomp(79) => Output: "2^74 * 3^36 * 5^18 * 7^12 * 11^7 * 13^6 * 17^4 * 19^4 * 23^3 * 29^2 * 31^2 * 37^2 * 41 * 43 * 47 * 53 * 59 * 61 * 67 * 71 * 73 * 79"

Input: decomp(98) => Output: "2^95 * 3^46 * 5^22 * 7^16 * 11^8 * 13^7 * 17^5 * 19^5 * 23^4 * 29^3 * 31^3 * 37^2 * 41^2 * 43^2 * 47^2 * 53 * 59 * 61 * 67 * 71 * 73 * 79 * 83 * 89 * 97"

Input: decomp(3988) => Output: "2^3981 * 3^1990 * 5^994 * 7^662 * 11^396 * 13^330 * 17^247 * 19^220 * 23^180 * 29^141 * 31^132 * 37^109 * 41^99 * 43^94 * 47^85 * 53^76 * 59^68 * 61^66 * 67^59 * 71^56 * 73^54 * 79^50 * 83^48 * 89^44 * 97^41 * 101^39 * 103^38 * 107^37 * 109^36 * 113^35 * 127^31 * 131^30 * 137^29 * 139^28 * 149^26 * 151^26 * 157^25 * 163^24 * 167^23 * 173^23 * 179^22 * 181^22 * 191^20 * 193^20 * 197^20 * 199^20 * 211^18 * 223^17 * 227^17 * 229^17 * 233^17 * 239^16 * 241^16 * 251^15 * 257^15 * 263^15 * 269^14 * 271^14 * 277^14 * 281^14 * 283^14 * 293^13 * 307^12 * 311^12 * 313^12 * 317^12 * 331^12 * 337^11 * 347^11 * 349^11 * 353^11 * 359^11 * 367^10 * 373^10 * 379^10 * 383^10 * 389^10 * 397^10 * 401^9 * 409^9 * 419^9 * 421^9 * 431^9 * 433^9 * 439^9 * 443^9 * 449^8 * 457^8 * 461^8 * 463^8 * 467^8 * 479^8 * 487^8 * 491^8 * 499^7 * 503^7 * 509^7 * 521^7 * 523^7 * 541^7 * 547^7 * 557^7 * 563^7 * 569^7 * 571^6 * 577^6 * 587^6 * 593^6 * 599^6 * 601^6 * 607^6 * 613^6 * 617^6 * 619^6 * 631^6 * 641^6 * 643^6 * 647^6 * 653^6 * 659^6 * 661^6 * 673^5 * 677^5 * 683^5 * 691^5 * 701^5 * 709^5 * 719^5 * 727^5 * 733^5 * 739^5 * 743^5 * 751^5 * 757^5 * 761^5 * 769^5 * 773^5 * 787^5 * 797^5 * 809^4 * 811^4 * 821^4 * 823^4 * 827^4 * 829^4 * 839^4 * 853^4 * 857^4 * 859^4 * 863^4 * 877^4 * 881^4 * 883^4 * 887^4 * 907^4 * 911^4 * 919^4 * 929^4 * 937^4 * 941^4 * 947^4 * 953^4 * 967^4 * 971^4 * 977^4 * 983^4 * 991^4 * 997^4 * 1009^3 * 1013^3 * 1019^3 * 1021^3 * 1031^3 * 1033^3 * 1039^3 * 1049^3 * 1051^3 * 1061^3 * 1063^3 * 1069^3 * 1087^3 * 1091^3 * 1093^3 * 1097^3 * 1103^3 * 1109^3 * 1117^3 * 1123^3 * 1129^3 * 1151^3 * 1153^3 * 1163^3 * 1171^3 * 1181^3 * 1187^3 * 1193^3 * 1201^3 * 1213^3 * 1217^3 * 1223^3 * 1229^3 * 1231^3 * 1237^3 * 1249^3 * 1259^3 * 1277^3 * 1279^3 * 1283^3 * 1289^3 * 1291^3 * 1297^3 * 1301^3 * 1303^3 * 1307^3 * 1319^3 * 1321^3 * 1327^3 * 1361^2 * 1367^2 * 1373^2 * 1381^2 * 1399^2 * 1409^2 * 1423^2 * 1427^2 * 1429^2 * 1433^2 * 1439^2 * 1447^2 * 1451^2 * 1453^2 * 1459^2 * 1471^2 * 1481^2 * 1483^2 * 1487^2 * 1489^2 * 1493^2 * 1499^2 * 1511^2 * 1523^2 * 1531^2 * 1543^2 * 1549^2 * 1553^2 * 1559^2 * 1567^2 * 1571^2 * 1579^2 * 1583^2 * 1597^2 * 1601^2 * 1607^2 * 1609^2 * 1613^2 * 1619^2 * 1621^2 * 1627^2 * 1637^2 * 1657^2 * 1663^2 * 1667^2 * 1669^2 * 1693^2 * 1697^2 * 1699^2 * 1709^2 * 1721^2 * 1723^2 * 1733^2 * 1741^2 * 1747^2 * 1753^2 * 1759^2 * 1777^2 * 1783^2 * 1787^2 * 1789^2 * 1801^2 * 1811^2 * 1823^2 * 1831^2 * 1847^2 * 1861^2 * 1867^2 * 1871^2 * 1873^2 * 1877^2 * 1879^2 * 1889^2 * 1901^2 * 1907^2 * 1913^2 * 1931^2 * 1933^2 * 1949^2 * 1951^2 * 1973^2 * 1979^2 * 1987^2 * 1993^2 * 1997 * 1999 * 2003 * 2011 * 2017 * 2027 * 2029 * 2039 * 2053 * 2063 * 2069 * 2081 * 2083 * 2087 * 2089 * 2099 * 2111 * 2113 * 2129 * 2131 * 2137 * 2141 * 2143 * 2153 * 2161 * 2179 * 2203 * 2207 * 2213 * 2221 * 2237 * 2239 * 2243 * 2251 * 2267 * 2269 * 2273 * 2281 * 2287 * 2293 * 2297 * 2309 * 2311 * 2333 * 2339 * 2341 * 2347 * 2351 * 2357 * 2371 * 2377 * 2381 * 2383 * 2389 * 2393 * 2399 * 2411 * 2417 * 2423 * 2437 * 2441 * 2447 * 2459 * 2467 * 2473 * 2477 * 2503 * 2521 * 2531 * 2539 * 2543 * 2549 * 2551 * 2557 * 2579 * 2591 * 2593 * 2609 * 2617 * 2621 * 2633 * 2647 * 2657 * 2659 * 2663 * 2671 * 2677 * 2683 * 2687 * 2689 * 2693 * 2699 * 2707 * 2711 * 2713 * 2719 * 2729 * 2731 * 2741 * 2749 * 2753 * 2767 * 2777 * 2789 * 2791 * 2797 * 2801 * 2803 * 2819 * 2833 * 2837 * 2843 * 2851 * 2857 * 2861 * 2879 * 2887 * 2897 * 2903 * 2909 * 2917 * 2927 * 2939 * 2953 * 2957 * 2963 * 2969 * 2971 * 2999 * 3001 * 3011 * 3019 * 3023 * 3037 * 3041 * 3049 * 3061 * 3067 * 3079 * 3083 * 3089 * 3109 * 3119 * 3121 * 3137 * 3163 * 3167 * 3169 * 3181 * 3187 * 3191 * 3203 * 3209 * 3217 * 3221 * 3229 * 3251 * 3253 * 3257 * 3259 * 3271 * 3299 * 3301 * 3307 * 3313 * 3319 * 3323 * 3329 * 3331 * 3343 * 3347 * 3359 * 3361 * 3371 * 3373 * 3389 * 3391 * 3407 * 3413 * 3433 * 3449 * 3457 * 3461 * 3463 * 3467 * 3469 * 3491 * 3499 * 3511 * 3517 * 3527 * 3529 * 3533 * 3539 * 3541 * 3547 * 3557 * 3559 * 3571 * 3581 * 3583 * 3593 * 3607 * 3613 * 3617 * 3623 * 3631 * 3637 * 3643 * 3659 * 3671 * 3673 * 3677 * 3691 * 3697 * 3701 * 3709 * 3719 * 3727 * 3733 * 3739 * 3761 * 3767 * 3769 * 3779 * 3793 * 3797 * 3803 * 3821 * 3823 * 3833 * 3847 * 3851 * 3853 * 3863 * 3877 * 3881 * 3889 * 3907 * 3911 * 3917 * 3919 * 3923 * 3929 * 3931 * 3943 * 3947 * 3967"

Input: decomp(3989) => Output: "2^3981 * 3^1990 * 5^994 * 7^662 * 11^396 * 13^330 * 17^247 * 19^220 * 23^180 * 29^141 * 31^132 * 37^109 * 41^99 * 43^94 * 47^85 * 53^76 * 59^68 * 61^66 * 67^59 * 71^56 * 73^54 * 79^50 * 83^48 * 89^44 * 97^41 * 101^39 * 103^38 * 107^37 * 109^36 * 113^35 * 127^31 * 131^30 * 137^29 * 139^28 * 149^26 * 151^26 * 157^25 * 163^24 * 167^23 * 173^23 * 179^22 * 181^22 * 191^20 * 193^20 * 197^20 * 199^20 * 211^18 * 223^17 * 227^17 * 229^17 * 233^17 * 239^16 * 241^16 * 251^15 * 257^15 * 263^15 * 269^14 * 271^14 * 277^14 * 281^14 * 283^14 * 293^13 * 307^12 * 311^12 * 313^12 * 317^12 * 331^12 * 337^11 * 347^11 * 349^11 * 353^11 * 359^11 * 367^10 * 373^10 * 379^10 * 383^10 * 389^10 * 397^10 * 401^9 * 409^9 * 419^9 * 421^9 * 431^9 * 433^9 * 439^9 * 443^9 * 449^8 * 457^8 * 461^8 * 463^8 * 467^8 * 479^8 * 487^8 * 491^8 * 499^7 * 503^7 * 509^7 * 521^7 * 523^7 * 541^7 * 547^7 * 557^7 * 563^7 * 569^7 * 571^6 * 577^6 * 587^6 * 593^6 * 599^6 * 601^6 * 607^6 * 613^6 * 617^6 * 619^6 * 631^6 * 641^6 * 643^6 * 647^6 * 653^6 * 659^6 * 661^6 * 673^5 * 677^5 * 683^5 * 691^5 * 701^5 * 709^5 * 719^5 * 727^5 * 733^5 * 739^5 * 743^5 * 751^5 * 757^5 * 761^5 * 769^5 * 773^5 * 787^5 * 797^5 * 809^4 * 811^4 * 821^4 * 823^4 * 827^4 * 829^4 * 839^4 * 853^4 * 857^4 * 859^4 * 863^4 * 877^4 * 881^4 * 883^4 * 887^4 * 907^4 * 911^4 * 919^4 * 929^4 * 937^4 * 941^4 * 947^4 * 953^4 * 967^4 * 971^4 * 977^4 * 983^4 * 991^4 * 997^4 * 1009^3 * 1013^3 * 1019^3 * 1021^3 * 1031^3 * 1033^3 * 1039^3 * 1049^3 * 1051^3 * 1061^3 * 1063^3 * 1069^3 * 1087^3 * 1091^3 * 1093^3 * 1097^3 * 1103^3 * 1109^3 * 1117^3 * 1123^3 * 1129^3 * 1151^3 * 1153^3 * 1163^3 * 1171^3 * 1181^3 * 1187^3 * 1193^3 * 1201^3 * 1213^3 * 1217^3 * 1223^3 * 1229^3 * 1231^3 * 1237^3 * 1249^3 * 1259^3 * 1277^3 * 1279^3 * 1283^3 * 1289^3 * 1291^3 * 1297^3 * 1301^3 * 1303^3 * 1307^3 * 1319^3 * 1321^3 * 1327^3 * 1361^2 * 1367^2 * 1373^2 * 1381^2 * 1399^2 * 1409^2 * 1423^2 * 1427^2 * 1429^2 * 1433^2 * 1439^2 * 1447^2 * 1451^2 * 1453^2 * 1459^2 * 1471^2 * 1481^2 * 1483^2 * 1487^2 * 1489^2 * 1493^2 * 1499^2 * 1511^2 * 1523^2 * 1531^2 * 1543^2 * 1549^2 * 1553^2 * 1559^2 * 1567^2 * 1571^2 * 1579^2 * 1583^2 * 1597^2 * 1601^2 * 1607^2 * 1609^2 * 1613^2 * 1619^2 * 1621^2 * 1627^2 * 1637^2 * 1657^2 * 1663^2 * 1667^2 * 1669^2 * 1693^2 * 1697^2 * 1699^2 * 1709^2 * 1721^2 * 1723^2 * 1733^2 * 1741^2 * 1747^2 * 1753^2 * 1759^2 * 1777^2 * 1783^2 * 1787^2 * 1789^2 * 1801^2 * 1811^2 * 1823^2 * 1831^2 * 1847^2 * 1861^2 * 1867^2 * 1871^2 * 1873^2 * 1877^2 * 1879^2 * 1889^2 * 1901^2 * 1907^2 * 1913^2 * 1931^2 * 1933^2 * 1949^2 * 1951^2 * 1973^2 * 1979^2 * 1987^2 * 1993^2 * 1997 * 1999 * 2003 * 2011 * 2017 * 2027 * 2029 * 2039 * 2053 * 2063 * 2069 * 2081 * 2083 * 2087 * 2089 * 2099 * 2111 * 2113 * 2129 * 2131 * 2137 * 2141 * 2143 * 2153 * 2161 * 2179 * 2203 * 2207 * 2213 * 2221 * 2237 * 2239 * 2243 * 2251 * 2267 * 2269 * 2273 * 2281 * 2287 * 2293 * 2297 * 2309 * 2311 * 2333 * 2339 * 2341 * 2347 * 2351 * 2357 * 2371 * 2377 * 2381 * 2383 * 2389 * 2393 * 2399 * 2411 * 2417 * 2423 * 2437 * 2441 * 2447 * 2459 * 2467 * 2473 * 2477 * 2503 * 2521 * 2531 * 2539 * 2543 * 2549 * 2551 * 2557 * 2579 * 2591 * 2593 * 2609 * 2617 * 2621 * 2633 * 2647 * 2657 * 2659 * 2663 * 2671 * 2677 * 2683 * 2687 * 2689 * 2693 * 2699 * 2707 * 2711 * 2713 * 2719 * 2729 * 2731 * 2741 * 2749 * 2753 * 2767 * 2777 * 2789 * 2791 * 2797 * 2801 * 2803 * 2819 * 2833 * 2837 * 2843 * 2851 * 2857 * 2861 * 2879 * 2887 * 2897 * 2903 * 2909 * 2917 * 2927 * 2939 * 2953 * 2957 * 2963 * 2969 * 2971 * 2999 * 3001 * 3011 * 3019 * 3023 * 3037 * 3041 * 3049 * 3061 * 3067 * 3079 * 3083 * 3089 * 3109 * 3119 * 3121 * 3137 * 3163 * 3167 * 3169 * 3181 * 3187 * 3191 * 3203 * 3209 * 3217 * 3221 * 3229 * 3251 * 3253 * 3257 * 3259 * 3271 * 3299 * 3301 * 3307 * 3313 * 3319 * 3323 * 3329 * 3331 * 3343 * 3347 * 3359 * 3361 * 3371 * 3373 * 3389 * 3391 * 3407 * 3413 * 3433 * 3449 * 3457 * 3461 * 3463 * 3467 * 3469 * 3491 * 3499 * 3511 * 3517 * 3527 * 3529 * 3533 * 3539 * 3541 * 3547 * 3557 * 3559 * 3571 * 3581 * 3583 * 3593 * 3607 * 3613 * 3617 * 3623 * 3631 * 3637 * 3643 * 3659 * 3671 * 3673 * 3677 * 3691 * 3697 * 3701 * 3709 * 3719 * 3727 * 3733 * 3739 * 3761 * 3767 * 3769 * 3779 * 3793 * 3797 * 3803 * 3821 * 3823 * 3833 * 3847 * 3851 * 3853 * 3863 * 3877 * 3881 * 3889 * 3907 * 3911 * 3917 * 3919 * 3923 * 3929 * 3931 * 3943 * 3947 * 3967 * 3989"

Input: decomp(3990) => Output: "2^3982 * 3^1991 * 5^995 * 7^663 * 11^396 * 13^330 * 17^247 * 19^221 * 23^180 * 29^141 * 31^132 * 37^109 * 41^99 * 43^94 * 47^85 * 53^76 * 59^68 * 61^66 * 67^59 * 71^56 * 73^54 * 79^50 * 83^48 * 89^44 * 97^41 * 101^39 * 103^38 * 107^37 * 109^36 * 113^35 * 127^31 * 131^30 * 137^29 * 139^28 * 149^26 * 151^26 * 157^25 * 163^24 * 167^23 * 173^23 * 179^22 * 181^22 * 191^20 * 193^20 * 197^20 * 199^20 * 211^18 * 223^17 * 227^17 * 229^17 * 233^17 * 239^16 * 241^16 * 251^15 * 257^15 * 263^15 * 269^14 * 271^14 * 277^14 * 281^14 * 283^14 * 293^13 * 307^12 * 311^12 * 313^12 * 317^12 * 331^12 * 337^11 * 347^11 * 349^11 * 353^11 * 359^11 * 367^10 * 373^10 * 379^10 * 383^10 * 389^10 * 397^10 * 401^9 * 409^9 * 419^9 * 421^9 * 431^9 * 433^9 * 439^9 * 443^9 * 449^8 * 457^8 * 461^8 * 463^8 * 467^8 * 479^8 * 487^8 * 491^8 * 499^7 * 503^7 * 509^7 * 521^7 * 523^7 * 541^7 * 547^7 * 557^7 * 563^7 * 569^7 * 571^6 * 577^6 * 587^6 * 593^6 * 599^6 * 601^6 * 607^6 * 613^6 * 617^6 * 619^6 * 631^6 * 641^6 * 643^6 * 647^6 * 653^6 * 659^6 * 661^6 * 673^5 * 677^5 * 683^5 * 691^5 * 701^5 * 709^5 * 719^5 * 727^5 * 733^5 * 739^5 * 743^5 * 751^5 * 757^5 * 761^5 * 769^5 * 773^5 * 787^5 * 797^5 * 809^4 * 811^4 * 821^4 * 823^4 * 827^4 * 829^4 * 839^4 * 853^4 * 857^4 * 859^4 * 863^4 * 877^4 * 881^4 * 883^4 * 887^4 * 907^4 * 911^4 * 919^4 * 929^4 * 937^4 * 941^4 * 947^4 * 953^4 * 967^4 * 971^4 * 977^4 * 983^4 * 991^4 * 997^4 * 1009^3 * 1013^3 * 1019^3 * 1021^3 * 1031^3 * 1033^3 * 1039^3 * 1049^3 * 1051^3 * 1061^3 * 1063^3 * 1069^3 * 1087^3 * 1091^3 * 1093^3 * 1097^3 * 1103^3 * 1109^3 * 1117^3 * 1123^3 * 1129^3 * 1151^3 * 1153^3 * 1163^3 * 1171^3 * 1181^3 * 1187^3 * 1193^3 * 1201^3 * 1213^3 * 1217^3 * 1223^3 * 1229^3 * 1231^3 * 1237^3 * 1249^3 * 1259^3 * 1277^3 * 1279^3 * 1283^3 * 1289^3 * 1291^3 * 1297^3 * 1301^3 * 1303^3 * 1307^3 * 1319^3 * 1321^3 * 1327^3 * 1361^2 * 1367^2 * 1373^2 * 1381^2 * 1399^2 * 1409^2 * 1423^2 * 1427^2 * 1429^2 * 1433^2 * 1439^2 * 1447^2 * 1451^2 * 1453^2 * 1459^2 * 1471^2 * 1481^2 * 1483^2 * 1487^2 * 1489^2 * 1493^2 * 1499^2 * 1511^2 * 1523^2 * 1531^2 * 1543^2 * 1549^2 * 1553^2 * 1559^2 * 1567^2 * 1571^2 * 1579^2 * 1583^2 * 1597^2 * 1601^2 * 1607^2 * 1609^2 * 1613^2 * 1619^2 * 1621^2 * 1627^2 * 1637^2 * 1657^2 * 1663^2 * 1667^2 * 1669^2 * 1693^2 * 1697^2 * 1699^2 * 1709^2 * 1721^2 * 1723^2 * 1733^2 * 1741^2 * 1747^2 * 1753^2 * 1759^2 * 1777^2 * 1783^2 * 1787^2 * 1789^2 * 1801^2 * 1811^2 * 1823^2 * 1831^2 * 1847^2 * 1861^2 * 1867^2 * 1871^2 * 1873^2 * 1877^2 * 1879^2 * 1889^2 * 1901^2 * 1907^2 * 1913^2 * 1931^2 * 1933^2 * 1949^2 * 1951^2 * 1973^2 * 1979^2 * 1987^2 * 1993^2 * 1997 * 1999 * 2003 * 2011 * 2017 * 2027 * 2029 * 2039 * 2053 * 2063 * 2069 * 2081 * 2083 * 2087 * 2089 * 2099 * 2111 * 2113 * 2129 * 2131 * 2137 * 2141 * 2143 * 2153 * 2161 * 2179 * 2203 * 2207 * 2213 * 2221 * 2237 * 2239 * 2243 * 2251 * 2267 * 2269 * 2273 * 2281 * 2287 * 2293 * 2297 * 2309 * 2311 * 2333 * 2339 * 2341 * 2347 * 2351 * 2357 * 2371 * 2377 * 2381 * 2383 * 2389 * 2393 * 2399 * 2411 * 2417 * 2423 * 2437 * 2441 * 2447 * 2459 * 2467 * 2473 * 2477 * 2503 * 2521 * 2531 * 2539 * 2543 * 2549 * 2551 * 2557 * 2579 * 2591 * 2593 * 2609 * 2617 * 2621 * 2633 * 2647 * 2657 * 2659 * 2663 * 2671 * 2677 * 2683 * 2687 * 2689 * 2693 * 2699 * 2707 * 2711 * 2713 * 2719 * 2729 * 2731 * 2741 * 2749 * 2753 * 2767 * 2777 * 2789 * 2791 * 2797 * 2801 * 2803 * 2819 * 2833 * 2837 * 2843 * 2851 * 2857 * 2861 * 2879 * 2887 * 2897 * 2903 * 2909 * 2917 * 2927 * 2939 * 2953 * 2957 * 2963 * 2969 * 2971 * 2999 * 3001 * 3011 * 3019 * 3023 * 3037 * 3041 * 3049 * 3061 * 3067 * 3079 * 3083 * 3089 * 3109 * 3119 * 3121 * 3137 * 3163 * 3167 * 3169 * 3181 * 3187 * 3191 * 3203 * 3209 * 3217 * 3221 * 3229 * 3251 * 3253 * 3257 * 3259 * 3271 * 3299 * 3301 * 3307 * 3313 * 3319 * 3323 * 3329 * 3331 * 3343 * 3347 * 3359 * 3361 * 3371 * 3373 * 3389 * 3391 * 3407 * 3413 * 3433 * 3449 * 3457 * 3461 * 3463 * 3467 * 3469 * 3491 * 3499 * 3511 * 3517 * 3527 * 3529 * 3533 * 3539 * 3541 * 3547 * 3557 * 3559 * 3571 * 3581 * 3583 * 3593 * 3607 * 3613 * 3617 * 3623 * 3631 * 3637 * 3643 * 3659 * 3671 * 3673 * 3677 * 3691 * 3697 * 3701 * 3709 * 3719 * 3727 * 3733 * 3739 * 3761 * 3767 * 3769 * 3779 * 3793 * 3797 * 3803 * 3821 * 3823 * 3833 * 3847 * 3851 * 3853 * 3863 * 3877 * 3881 * 3889 * 3907 * 3911 * 3917 * 3919 * 3923 * 3929 * 3931 * 3943 * 3947 * 3967 * 3989"
```

**_NOTES:_**

- the function is `decomp(n)` and should return the decomposition of `n!` into its prime factors in increasing order of the primes, as a string.
- factorial can be a very big number (`4000!` has `12674` digits, `n` can go from `300` to `4000`).

#

<br />

# Challenge 061 John and Ann sign up for Codewars

My solution -> *[061_john_and_ann_sign_up_for_codewars](061_john_and_ann_sign_up_for_codewars.py)*

## **_Task condition:_**

John and his wife Ann have decided to go to Codewars. On the first day Ann will do `one` kata and John - he wants to know how it is working - `0` kata.

Let us call `a(n)` - and `j(n)` - the number of katas done by Ann - and John - at day `n`. We have `a(0) = 1` and in the same manner `j(0) = 0`.

They have chosen the following rules:

- On day n the number of katas done by Ann should be `n` minus the number of katas done by John at day `t`, `t` being equal to the number of katas done by Ann herself at day `n - 1`
- On day `n` the number of katas done by John should be `n` minus the number of katas done by Ann at day `t`, `t` being equal to the number of katas done by John himself at day `n - 1`

Whoops! I think they need to lay out a little clearer exactly what there're getting themselves into!

Could you write:

- functions `ann(n)` and `john(n)` that return the list of the number of katas Ann/John does on the first `n` days;
- functions `sum_ann(n)` and `sum_john(n)` that return the total number of katas done by Ann/John on the first `n` days

### **_Examples_**

```
Input: john(11) => Output: [0, 0, 1, 2, 2, 3, 4, 4, 5, 6, 6]

Input: ann(6) => Output: [1, 1, 2, 2, 3, 3]

Input: sum_john(75) => Output: 1720

Input: sum_ann(115) => Output: 4070
```

**_NOTES:_**

- Keep an eye on performance.

#

<br />

# Challenge 062 Drunk friend

My solution -> *[062_drunk_friend](062_drunk_friend.py)*

## **_Task condition:_**

You're hanging out with your friends in a bar, when suddenly one of them is so drunk, that he can't speak, and when he wants to say something, he writes it down on a paper. However, none of the words he writes make sense to you. He wants to help you, so he points at a `beer` and writes `"yvvi"`. You start to understand what he's trying to say, and you write a script, that decodes his words.

Keep in mind that numbers, as well as other characters, can be part of the input, and you should keep them like they are. You should also test if the input is a string. If it is not, return `"Input is not a string"`.

### **_Examples_**

```
Input: decode("yvvi") => Output: "beer"

Input: decode("Blf zoivzwb szw 10 yvvih") => Output: "You already had 10 beers"

Input: decode("Ovg'h hdrn rm gsv ulfmgzrm!") => Output: "Let's swim in the fountain!"

Input: decode({"brand": "Starobrno" }) => Output: "Input is not a string"

Input: decode("Tl slnv, blf'iv wifmp") => Output: "Go home, you're drunk"

Input: decode("Hfiv r xzm wzmxv lm xlk'h xzi, slow nb yvvi") => Output: "Sure i can dance on cop's car, hold my beer"

Input: decode(True) => Output: "Input is not a string"

Input: decode("Hvv? R'n mlg gszg wifmp, rAn orderly trail of ants is marching across the park picnic area.

It looks something like this:

..ant..ant.ant...ant.ant..ant.ant....ant..ant.ant.ant...ant..

But suddenly there is a rumour that a dropped chicken sandwich has been spotted on the ground ahead. The ants surge forward! Oh No, it's an ant stampede!!

Some of the slower ants are trampled, and their poor little ant bodies are broken up into scattered bits.

The resulting carnage looks like this:

...ant...ant..nat.ant.t..ant...ant..ant..ant.anant..t

Can you find how many ants have died? xzm hgroo gzpv nb xolgsvh luu") => Output: "See? I'm not that drunk, i can still take my clothes off"

Input: decode(123) => Output: "Input is not a string"

Input: decode(["Beer"]) => Output: "Input is not a string"
```

#

<br />

# Challenge 063 Dead Ants

My solution -> *[063_dead_ants](063_dead_ants.py)*

## **_Task condition:_**

An orderly trail of ants is marching across the park picnic area.

It looks something like this:

```
..ant..ant.ant...ant.ant..ant.ant....ant..ant.ant.ant...ant..
```

But suddenly there is a rumour that a dropped chicken sandwich has been spotted on the ground ahead. The ants surge forward! Oh No, it's an ant stampede!!

Some of the slower ants are trampled, and their poor little ant bodies are broken up into scattered bits.

The resulting carnage looks like this:

```
...ant...ant..nat.ant.t..ant...ant..ant..ant.anant..t
```

Can you find how many ants have died?

### **_Examples_**

```
Input: dead_ant_count("ant ant ant ant") => Output: 0

Input: dead_ant_count("") => Output: 0

Input: dead_ant_count(" ") => Output: 0

Input: dead_ant_count("ant anantt aantnt") => Output: 2

Input: dead_ant_count("ant ant .... a nt") => Output: 1

Input: dead_ant_count("ant ant ant ant") => Output: 0

Input: dead_ant_count("") => Output: 0

Input: dead_ant_count(" ") => Output: 0

Input: dead_ant_count("ant anantt aantnt") => Output: 2

Input: dead_ant_count("ant ant .... a nt") => Output: 1

Input: dead_ant_count("antatn ant ant") => Output: 1

Input: dead_ant_count("ant a ant anatttt") => Output: 4

Input: dead_ant_count("antantantan") => Output: 1

Input: dead_ant_count("aaaaannnntttt") => Output: 5

Input: dead_ant_count("aaaannnnntttt") => Output: 5

Input: dead_ant_count("aaaannnnttttt") => Output: 5

Input: dead_ant_count("a n t") => Output: 1

Input: dead_ant_count("... .. ...") => Output: 0

Input: dead_ant_count("$$$ant..a") => Output: 1

Input: dead_ant_count(".n..tt.n.nt..t.ntant..aaaaa..tn.na.aaat..n..tn.ntan.t") => Output: 10

Input: dead_ant_count("ant ant .... a nt") => Output: 1
```

**_NOTES:_**

- When in doubt, assume that the scattered bits are from the same ant. e.g. 2 heads and 1 body = 2 dead ants, not 3.

#

<br />

# Challenge 064 Data compression using run-length encoding

My solution -> *[064_data_compression_using_run_length_encoding](064_data_compression_using_run_length_encoding.py)*

## **_Task condition:_**

`Run-length encoding` (`RLE`) is a very simple form of lossless data compression in which runs of data are stored as a single data value and count.

A simple form of `RLE` would encode the string `"AAABBBCCCD"` as `"3A3B3C1D"` meaning, first there are `3 A`, then `3 B`, then `3 C` and last there is `1 D`.

Your task is to write a `RLE` encoder and decoder using this technique. The texts to encode will always consist of only uppercase characters, no numbers.

### **_Examples_**

```
Input: encode("A") => Output: "1A"

Input: encode("AAA") => Output: "3A"

Input: encode("AB") => Output: "1A1B"

Input: encode("AAABBBCCCA") => Output: "3A3B3C1A"


Input: decode("1A") => Output: "A"

Input: decode("3A") => Output: "AAA"

Input: decode("1A1B") => Output: "AB"

Input: decode("3A3B3C1A") => Output: "AAABBBCCCA"


Input: encode(decode("10A1B")) => Output: "10A1B"

Input: encode(decode("1A1B1C1D1E1F1G1H1I1J1K1L1M1N1O1P1Q1R1S1T1U1V1W1X1Y1Z")) => Output: "1A1B1C1D1E1F1G1H1I1J1K1L1M1N1O1P1Q1R1S1T1U1V1W1X1Y1Z"

Input: decode(encode("AAAAAAAAAAB")) => Output: "AAAAAAAAAAB"

Input: decode(encode("ABCDEFGHIJKLMNOPQRSTUVWXYZ")) => Output: "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
```

#

<br />

# Challenge 065 Coding 3min: Trypophobia

My solution -> *[065_coding_3min_trypophobia](065_coding_3min_trypophobia.py)*

## **_Task condition:_**

Unfortunately, you have trypophobia, You always want to clear up some of the things that have occurred many times.

Give you a number array(2D array) `arr`, remove the most common number in each subarray from that array.

If more than one numbers have same repeat times, remove all of them.

```
For a = [[3,3,3,3,3,3,3,3,3]], the output should be [[]]

Because 3 is the most common number.

For a = [[3,4,5],[4,4,4]], the output should be [[3,5],[]]

Because 4 is the most common number. Remove all 4 from each subarray.

For a = [[3,4,5],[3,4,5]], the output should be [[],[]]

Because 3,4,5 is the most common numbers, they all repeated 2 times. Remove all of them from each subarray.
```

### **_Examples_**

```
Input: sc([[3,3,3,3,3,3,3,3,3]]) => Output: [[]]

Input: sc([[3,3,3,3,3,3,3,3,3,4,5]]) => Output: [[4,5]]

Input: sc([[3,4,5]]) => Output: [[]]

Input: sc([[3,4,5],[3,4,5]]) => Output: [[],[]]

Input: sc([[3,4,5],[4,4,4]]) => Output: [[3,5],[]]

Input: sc([[3,4,4,5],[3,4,4,5],[3,4,4,5],[3,4,4,5]]) => Output: [[3,5],[3,5],[3,5],[3,5]]

Input: sc([[]]) => Output: [[]]

Input: sc([]) => Output: []
```

#

<br />

# Challenge 066 Simple Fun #358: Vertical Histogram Of Letters

My solution -> *[066_simple_fun_358_vertical_histogram_of_letters](066_simple_fun_358_vertical_histogram_of_letters.py)*

## **_Task condition:_**

You are given a string s. Your task is to count the number of each letter (A-Z), and make a vertical histogram as result. Look at the following examples to understand the rules.

For s = `"XXY YY ZZZ123ZZZ AAA BB C"`, the output should be:

```
          *
          *
          *
*       * *
* *   * * *
* * * * * *
A B C X Y Z
```

## **_Rules:_**

- You just need to count the uppercase letters. Any other character will be ignored.
- Using `*` to represent the number of characters.
- The order of output is form `A to Z`. Characters that do not appear in the string are ignored.
- To beautify the histogram, there is a space between every pair of columns.
- There are no extra spaces at the end of each row. Also, use `"\n"` to separate rows.

### **_Examples_**

```
Input: vertical_histogram_of("XXY YY ZZZ123ZZZ AAA BB C") => Output: "          *\n          *\n          *\n*       * *\n* *   * * *\n* * * * * *\nA B C X Y Z"

Input: vertical_histogram_of("AAABBC") => Output: "*\n* *\n* * *\nA B C"

Input: vertical_histogram_of("A") => Output: "*\nA"

Input: vertical_histogram_of("") => Output: ""

Input: vertical_histogram_of("abc123") => Output: ""
```

#

<br />

# Challenge 067 WeIrD StRiNg CaSe

My solution -> *[067_weird_string_case](067_weird_string_case.py)*

## **_Task condition:_**

Write a function that accepts a string, and returns the same string with all even indexed characters in each word upper cased, and all odd indexed characters in each word lower cased. The indexing just explained is zero based, so the zeroth index is even, therefore that character should be upper cased. `Indexing resets for each word`. In other words, the first letter of every word is index 0 (even), so it must always be uppercase, etc.

The passed in string will only consist of alphabetical characters and spaces(`' '`). Spaces will only be present if there are multiple words. Words will be separated by a single space(`' '`).

```
"String" => "StRiNg"

"Weird string case" => "WeIrD StRiNg CaSe"
```

### **_Examples_**

```
Input: to_weird_case("This") => Output: "ThIs"

Input: to_weird_case("is") => Output: "Is"

Input: to_weird_case("THIs iS a TEST") => Output: "ThIs Is A TeSt"
```

#

<br />

# Challenge 068 Base64 Numeric Translator

My solution -> *[068_base64_numeric_translator](068_base64_numeric_translator.py)*

## **_Task condition:_**

Our standard numbering system is `base-10`, that uses digits `0` through `9`. Binary is `base-2`, using only `1s` and `0s`. And hexadecimal is `base-16`, using digits `0` to `9` and `A` to `F`. A hexadecimal `F` has a `base-10` value of `15`.

`Base-64` has `64` individual characters ("digits") which translate to the `base-10` values of `0` to `63`. These are (in ascending order):

```
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
```

(so `A` is equal to `0` and `/` is equal to `63`)

Complete the method that will take a `base-64` number (as a string) and output its `base-10` value as an integer.

```
"/"   -->  63
"BA"  -->  64
"BB"  -->  65
"BC"  -->  66
"WIN" -->  90637
```

### **_Examples_**

```
Input: base64_to_base10("A") => Output: 0

Input: base64_to_base10("/") => Output: 63

Input: base64_to_base10("BA") => Output: 64

Input: base64_to_base10("//") => Output: 4095

Input: base64_to_base10("WIN") => Output: 90637
```

#

<br />

# Challenge 069 Best travel

My solution -> *[069_best_travel](069_best_travel.py)*

## **_Task condition:_**

John and Mary want to travel between a few towns `A, B, C ...`. Mary has on a sheet of paper a list of distances between these towns. `ls = [50, 55, 57, 58, 60]`. John is tired of driving and he says to Mary that he doesn't want to drive more than `t = 174 miles` and he will visit only `3 towns`.

Which distances, hence which towns, they will choose so that the sum of the distances is the biggest possible to please Mary and John?

With list `ls` and `3` towns to visit they can make a choice between: `[50,55,57],[50,55,58],[50,55,60],[50,57,58],[50,57,60],[50,58,60],[55,57,58],[55,57,60],[55,58,60],[57,58,60]`.

The sums of distances are then: `162, 163, 165, 165, 167, 168, 170, 172, 173, 175`.

The biggest possible sum taking a limit of `174` into account is then `173` and the distances of the `3` corresponding towns is `[55, 58, 60]`.

The function `choose_best_sum(t, k, ls)` will take as parameters `t` (maximum sum of distances, integer >= 0), `k` (number of towns to visit, k >= 1) and `ls` (list of distances, all distances are positive or zero integers and this list has at least one element). The function returns the "best" sum ie the biggest possible sum of `k` distances less than or equal to the given limit `t`, if that sum exists, or otherwise `None`.

`ts = [50, 55, 56, 57, 58] choose_best_sum(163, 3, ts) -> 163`

`xs = [50] choose_best_sum(163, 3, xs) -> None`

`ys = [91, 74, 73, 85, 73, 81, 87] choose_best_sum(230, 3, ys) -> 228`

### **_Examples_**

```
ts = [50, 55, 56, 57, 58]
Input: choose_best_sum(163, 3, ts) => Output: 163

ts = [50]
Input: choose_best_sum(163, 3, ts) => Output: None
        
ts = [91, 74, 73, 85, 73, 81, 87]
Input: choose_best_sum(230, 3, ts) => Output: 228
Input: choose_best_sum(331, 2, ts) => Output: 178
Input: choose_best_sum(331, 4, ts) => Output: 331
Input: choose_best_sum(331, 5, ts) => Output: None
Input: choose_best_sum(331, 1, ts) => Output: 91
Input: choose_best_sum(700, 6, ts) => Output: 491

xs = [100, 76, 56, 44, 89, 73, 68, 56, 64, 123, 2333, 144, 50, 132, 123, 34, 89]
Input: choose_best_sum(230, 4, xs) => Output: 230
Input: choose_best_sum(430, 5, xs) => Output: 430
Input: choose_best_sum(430, 8, xs) => Output: None
Input: choose_best_sum(880, 8, xs) => Output: 876
Input: choose_best_sum(2430, 15, xs) => Output: 1287
Input: choose_best_sum(100, 2, xs) => Output: 100
Input: choose_best_sum(276, 3, xs) => Output: 276
Input: choose_best_sum(3760, 17, xs) => Output: 3654
Input: choose_best_sum(3760, 40, xs) => Output: None
Input: choose_best_sum(50, 1, xs) => Output: 50
Input: choose_best_sum(1000, 18, xs) => Output: None

xs = [100, 64, 123, 2333, 144, 50, 132, 123, 34, 89]
Input: choose_best_sum(230, 4, xs) => Output: None
Input: choose_best_sum(230, 2, xs) => Output: 223
Input: choose_best_sum(2333, 1, xs) => Output: 2333
Input: choose_best_sum(2333, 8, xs) => Output: 825

xs = [1000, 640, 1230, 2333, 1440, 500, 1320, 1230, 340, 890, 732, 1346]
Input: choose_best_sum(2300, 4, xs) => Output: 2212
Input: choose_best_sum(2300, 5, xs) => Output: None
Input: choose_best_sum(2332, 3, xs) => Output: 2326
Input: choose_best_sum(23331, 8, xs) => Output: 10789
Input: choose_best_sum(331, 2, xs) => Output: None
```

**_NOTES:_**

- Try not to modify the input list of distances `ls`

#

<br />

# Challenge 070 Ball Upwards

My solution -> *[070_ball_upwards](070_ball_upwards.py)*

## **_Task condition:_**

You throw a ball vertically upwards with an initial speed **_`v0 (in km per hour)`_**.

The height `h` of the ball at each time `t` is given by **_`h = v0 * t - 0.5 * g * t * t`_** where `g` is the Earth's gravity (**_`g ≈ 9.81 m/s^2`_**).

A device is recording at every tenth of second the height of the ball.

For example, with `v0 = 15 km/h`, the device gets something of the following form:
`(0, 0.0), (1, 0.367...), (2, 0.637...), (3, 0.808...), (4, 0.881..) ...` where the first number is the time in tenths of a second and the second number the height in meter.

Write a function with a parameter `v0 (in km per hour)` that returns the `time in tenth of second` of the `maximum height` recorded by the device.

Given initial speed `v0 = 15` --> should return `4`

Given initial speed `v0 = 25` --> should return `7`

### **_Examples_**

```
Input: max_ball(37) => Output: 10

Input: max_ball(45) => Output: 13

Input: max_ball(99) => Output: 28

Input: max_ball(85) => Output: 24
```

**_NOTES:_**

- Remember to convert the velocity from `km/h` to `m/s` or from `m/s` to `km/h` when necessary.
- The maximum height recorded by the device is not necessarily the maximum height reached by the ball.

#

<br />

# Challenge 071 Turkish National Identity Number

My solution -> *[071_turkish_national_identity_number](071_turkish_national_identity_number.py)*

## **_Task condition:_**

Every Turkish citizen has an identity number whose validity can be checked by these set of rules:

- It has `11` digits and the first digit can't be zero
- Take the sum of `1st`, `3rd`, `5th`, `7th` and `9th` digit and multiply it by `7`. Then subtract the sum of `2nd`, `4th`, `6th` and `8th` digits from this value. `Modulo 10` of the result should be equal to the `10th` digit
- Sum of first ten digits' `modulo 10` should be equal to the `11th` digit

Your task is to write a function to check if the given number is a valid `Turkish ID number`, and return `True` or `False` accordingly. Return `False` for any invalid input too (e.g. strings).

```
input = 10167994524

1 + 1 + 7 + 9 + 5 = 23  // sum of 1st, 3rd, 5th, 7th and 9th digit
23 * 7 = 161            // sum multiplied by 7
0 + 6 + 9 + 4 = 19      // sum of 2nd, 4th, 6th and 8th digits
161 - 19 = 142          // subtracted from the first value

142 % 10 = 2            // modulo 10 of the result
10167994524             // should be equal to the 10th digit
         ^

1 + 0 + 1 + 6 + 7 + 9 + 9 + 4 + 5 + 2 = 44
                        // sum of first 10 digits
44 % 10 = 4             // modulo 10 of the result
10167994524             // should be equal to the 11th digit
          ^
```

### **_Examples_**

```
Input: check_valid_tr_number(6923522112) => Output: False

Input: check_valid_tr_number(692352217312) => Output: False

Input: check_valid_tr_number("x5810a78432") => Output: False

Input: check_valid_tr_number(36637640050) => Output: True

Input: check_valid_tr_number(12762438338) => Output: False
```

#

<br />

# Challenge 072 Single character palindromes

My solution -> *[072_single_character_palindromes](072_single_character_palindromes.py)*

## **_Task condition:_**

You will be given a string and you task is to check if it is possible to convert that string into a palindrome by removing a single character. If the string is already a palindrome, return `"OK"`. If it is not, and we can convert it to a palindrome by removing one character, then return `"remove one"`, otherwise return `"not possible"`. The order of the characters should not be changed.

```
"abba"   -> "OK"           - this is a palindrome
"abbaa"  -> "remove one"   - remove the 'a' at the extreme right
"abbaab" -> "not possible" - cannot be made a palindrome 
```

### **_Examples_**

```
Input: solve("abba") => Output: "OK"

Input: solve("abbaa") => Output: "remove one"

Input: solve("abbaab") => Output: "not possible"

Input: solve("madmam") => Output: "remove one"

Input: solve("raydarm") => Output: "not possible"

Input: solve("hannah") => Output: "OK"
```

#

<br />

# Challenge 073 Simple Simple Simple String Expansion

My solution -> *[073_simple_simple_simple_string_expansion](073_simple_simple_simple_string_expansion.py)*

## **_Task condition:_**

Given a string that includes alphanumeric characters `("3a4B2d")` return the expansion of that string: The numeric values represent the occurrence of each letter following that numeric value. There should be no numeric characters in the final string.

Your code should be able to work for both lower and capital case letters.

```
"3D2a5d2f"  -->  "DDDaadddddff"    # basic example: 3 * "D" + 2 * "a" + 5 * "d" + 2 * "f"
"3abc"      -->  "aaabbbccc"       # not "aaabc", nor "abcabcabc"; 3 * "a" + 3 * "b" + 3 * "c"
"3d332f2a"  -->  "dddffaa"         # multiple consecutive digits: 3 * "d" + 2 * "f" + 2 * "a"
"abcde"     -->  "abcde"           # no digits
"1111"      -->  ""                # no characters to repeat
""          -->  ""                # empty string
```

### **_Examples_**

```
Input: string_expansion("3D2a5d2f") => Output: "DDDaadddddff"

Input: string_expansion("4D1a8d4j3k") => Output: "DDDDaddddddddjjjjkkk"

Input: string_expansion("4D2a8d4j2f") => Output: "DDDDaaddddddddjjjjff"

Input: string_expansion("3n6s7f3n") => Output: "nnnssssssfffffffnnn"

Input: string_expansion("0d4n8d2b") => Output: "nnnnddddddddbb"

Input: string_expansion("0c3b1n7m") => Output: "bbbnmmmmmmm"

Input: string_expansion("7m3j4ik2a") => Output: "mmmmmmmjjjiiiikkkkaa"

Input: string_expansion("3A5m3B3Y") => Output: "AAAmmmmmBBBYYY"

Input: string_expansion("5M0L8P1") => Output: "MMMMMPPPPPPPP"

Input: string_expansion("2B") => Output: "BB"

Input: string_expansion("7M1n3K") => Output: "MMMMMMMnKKK"

Input: string_expansion("A4g1b4d") => Output: "Aggggbdddd"


Input: string_expansion("111111") => Output: ""

Input: string_expansion("4d324n2") => Output: "ddddnnnn"

Input: string_expansion("5919nf3u") => Output: "nnnnnnnnnfffffffffuuu"

Input: string_expansion("2n1k523n4i") => Output: "nnknnniiii"

Input: string_expansion("6o23M32d") => Output: "ooooooMMMdd"

Input: string_expansion("1B44n3r") => Output: "Bnnnnrrr"

Input: string_expansion("M21d1r32") => Output: "Mdr"

Input: string_expansion("23M31r2r2") => Output: "MMMrrr"

Input: string_expansion("8494mM25K2A") => Output: "mmmmMMMMKKKKKAA"

Input: string_expansion("4A46D6B3C") => Output: "AAAADDDDDDBBBBBBCCC"

Input: string_expansion("23D42B3A") => Output: "DDDBBAAA"

Input: string_expansion("143D36C1A") => Output: "DDDCCCCCCA"


Input: string_expansion("asdf") => Output: "asdf"

Input: string_expansion("23jbjl1eb") => Output: "jjjbbbjjjllleb"

Input: string_expansion("43ibadsr3") => Output: "iiibbbaaadddsssrrr"

Input: string_expansion("123p9cdbjs") => Output: "pppcccccccccdddddddddbbbbbbbbbjjjjjjjjjsssssssss"

Input: string_expansion("2309ew7eh") => Output: "eeeeeeeeewwwwwwwwweeeeeeehhhhhhh"

Input: string_expansion("312987rfebd") => Output: "rrrrrrrfffffffeeeeeeebbbbbbbddddddd"

Input: string_expansion("126cgec") => Output: "ccccccggggggeeeeeecccccc"

Input: string_expansion("1chwq3rfb") => Output: "chwqrrrfffbbb"

Input: string_expansion("389fg21c") => Output: "fffffffffgggggggggc"

Input: string_expansion("239vbsac") => Output: "vvvvvvvvvbbbbbbbbbsssssssssaaaaaaaaaccccccccc"

Input: string_expansion("davhb327vuc") => Output: "davhbvvvvvvvuuuuuuuccccccc"

Input: string_expansion("cvyb239bved2dv") => Output: "cvybbbbbbbbbbvvvvvvvvveeeeeeeeedddddddddddvv"


Input: string_expansion("") => Output: ""
```

**_NOTES:_**

- The first occurrence of a numeric value should be the number of times each character behind it is repeated, until the next numeric value appears
- If there are multiple consecutive numeric characters, only the last one should be used (ignore the previous ones)
- Empty strings should return an empty string.

#

<br />

# Challenge 074 Prefill an Array

My solution -> *[074_prefill_an_array](074_prefill_an_array.py)*

## **_Task condition:_**

Create the function `prefill` that returns an array of `n` elements that all have the same value `v`. See if you can do this without using a loop.

You have to validate input:

- `v` can be anything (primitive or otherwise)
- if `v` is ommited, fill the array with `None`
- if `n` is `0`, return an empty array
- if `n` is anything other than an `integer` or `integer-formatted string` (e.g. `"123"`) that is `>=0`, throw a `TypeError`

When throwing a `TypeError`, the message should be `n is invalid`, where you replace `n` for the actual value passed to the function.

```
prefill(3,1) --> [1,1,1]

prefill(2,"abc") --> ['abc','abc']

prefill("1", 1) --> [1]

prefill(3, prefill(2,'2d')) --> [['2d','2d'],['2d','2d'],['2d','2d']]

prefill("xyz", 1) --> throws TypeError with message "xyz is invalid"
```

### **_Examples_**

```
Input: prefill(3, 1) => Output: [1,1,1]

Input: prefill(2, 'abc') => Output: ['abc','abc']

Input: prefill('1', 1) => Output: [1]

Input: prefill(3, prefill(2, '2d')) => Output: [['2d','2d'],['2d','2d'],['2d','2d']]

Input: prefill('xyz', 1) => Output: TypeError
```

#

<br />

# Challenge 075 Well efficiency calculator

My solution -> *[075_well_efficiency_calculator](075_well_efficiency_calculator.py)*

## **_Task condition:_**

You have a `20 x 20` preloaded array of oil saturation in some region. Your task is to answer whether it is efficient to place the well at the given point. A well is efficient if its efficiency is bigger or equal to given threshold.

Input parameters in that function are:

- `x` and `y` integer coordinates of the well (indexes of 2D array, using `x` for rows, `y` for columns)
- efficiency threshold (float)

The preloaded `FIELD` contains values from `0.00` to `0.99` inclusive, such as:

```
0.98, 0.65, 0.23, 0.39, 0.99...
```

```
x = 10
y = 10
threshold = 3.5
expected result => True

x = 7
y = 3
threshold = 4.5
expected result => False
```

To calculate the current efficiency of a well, you should sum up all saturations of cells adjacent to the specified cell plus the saturation of the specified cell itself.

The efficiency of the marked point with `0.43` is `5.3` (sum of all cells in square).

If you need to calculate the efficiency at the edge of the field, you should just take in account only cells in the field.

### **_Examples_**

```
Input: is_efficient(10, 10, 2.5) => Output: True

Input: is_efficient(12, 3, 1.5) => Output: True

Input: is_efficient(12, 3, 7.5) => Output: False

Input: is_efficient(17, 11, 3) => Output: True

Input: is_efficient(8, 9, 6) => Output: False
```

#

<br />

# Challenge 076 Count the Errors in the Log File

My solution -> *[076_count_the_errors_in_the_log_file](076_count_the_errors_in_the_log_file.py)*

## **_Task condition:_**

**Congratulations!** You just deployed your company's first server!

Unfortunately, it has a lot of problems, and your boss is very upset about this. He wants you to gather every single error from the log file and send it to him. Since he needs it by the end of the day, you must write code to do this, otherwise you will never finish on time, and could even get fired! To do a favor to the development team who will probably just receive the list of errors from your inconsiderate boss as you give it to him, you must sort the list by number of occurrences, from highest to lowest.

#### Problem

There is a file named `server.log` which contains all activity on the server, including errors. You must search through this file and return a dictionary with every error and its number of occurrences.

#### Constraints

- The file will always be called `"server.log"` exactly and will always contain at least one error (otherwise why are you doing this). The file will always exist.
- Every line of the file is its own event, so no line of the file will have multiple errors.
- Each error will start with `"ERROR: "` exactly, and no lines will have `"ERROR: "` without anything after. `"ERROR: "` should only be counted if it is fully uppercase.
- All errors are case insensitive and should be stored fully lowercase without `"ERROR: "`.
- If anything comes before `"ERROR: "` the error should be ignored and not counted.
- Order does not matter for errors that occur the same amount of times.

server.log:
```
Event1
ERROR: eRRor1
ERROR: ERRor2
ERROR: ErRor2
ERROR: ErROr1
ERROR: Error3
ERROR: ErrOr2
ERROR: ErroR3
ERROR: ERRoR5
ERROR: Error1
ERROR: errOr5
ERROR: ErRor4
Event2
Event2
Event3 ERROR: error2
ERROR: eRrOR1
Event1
Err: error4
error: error4
ErROr: error4
```

Output:
```
{'error1': 4, 'error2': 3, 'error3': 2, 'error5': 2, 'error4': 1}
# error3 and error5 could be in any order
```

#### Test Cases

- The file will have at most `200` lines
- There will always be at least one valid error in a file
- The file will always exist and be valid, and will always be named server.log
- Order will `NEVER` be checked for elements that occur the same amount of times
- Order will `ALWAYS` be checked for elements that occur a different amount of times
- There will be `5` fixed tests and `5` random tests

### **_Examples_**

```
def write_log(content):
    with open("server.log", "w") as f:
        f.write(content)

=======================================

write_log("ERROR: Disk_Failure")

Input: map_errors() => Output: {"disk_failure": 1}

=======================================

write_log(
    "ERROR: Network_Down\n"
    "ERROR: Timeout\n"
    "ERROR: Network_Down\n"
    "ERROR: Timeout\n"
    "ERROR: Network_Down"
)

Input: map_errors() => Output: {"network_down": 3, "timeout": 2}

=======================================

write_log(
    "ERROR: Error_A\n"
    "ERROR: Error_B\n"
    "ERROR: Error_A\n"
    "ERROR: Error_B\n"
    "ERROR: Error_C"
)

Input: map_errors() => Output: {"error_a": 2, "error_b": 2, "error_c": 1}

=======================================

write_log(
    "ERROR: alpha\n"
    "ERROR: beta\n"
    "ERROR: beta\n"
    "ERROR: gamma\n"
    "ERROR: gamma\n"
    "ERROR: gamma\n"
    "ERROR: delta"
)

Input: map_errors() => Output: {"gamma": 3, "beta": 2, "alpha": 1, "delta": 1}
```

#

<br />

# Challenge 077 Mexican Wave

My solution -> *[077_mexican_wave](077_mexican_wave.py)*

## **_Task condition:_**

> _The wave (known as the Mexican wave in the English-speaking world outside North America) is an example of metachronal rhythm achieved in a packed stadium when successive groups of spectators briefly stand, yell, and raise their arms. Immediately upon stretching to full height, the spectator returns to the usual seated position. The result is a wave of standing spectators that travels through the crowd, even though individual spectators never move away from their seats. In many large arenas the crowd is seated in a contiguous circuit all the way around the sport field, and so the wave is able to travel continuously around the arena; in discontiguous seating arrangements, the wave can instead reflect back and forth through the crowd. When the gap in seating is narrow, the wave can sometimes pass through it. Usually only one wave crest will be present at any given time in an arena, although simultaneous, counter-rotating waves have been produced._

Your task is to create a function that turns a string into a Mexican Wave. You will be passed a string and you must return an array of strings where an uppercase letter is a person standing up.

#### Rules

1.  The input string will always consist of lowercase letters and spaces, but may be empty, in which case you must return an empty array.
2.  If the character in the string is whitespace then pass over it as if it was an empty seat

```
"hello" => ["Hello", "hEllo", "heLlo", "helLo", "hellO"]
" s p a c e s " => [ " S p a c e s ", " s P a c e s ", " s p A c e s ", " s p a C e s ", " s p a c E s ", " s p a c e S "]
```

### **_Examples_**

```
Input: wave("hello") => Output: ["Hello", "hEllo", "heLlo", "helLo", "hellO"]

Input: wave("codewars") => Output: ["Codewars", "cOdewars", "coDewars", "codEwars", "codeWars", "codewArs", "codewaRs", "codewarS"]

Input: wave("") => Output: []

Input: wave("two words") => Output: ["Two words", "tWo words", "twO words", "two Words", "two wOrds", "two woRds", "two worDs", "two wordS"]

Input: wave(" gap ") => Output: [" Gap ", " gAp ", " gaP "]

Input: wave("a       b    ") => Output: ["A       b    ", "a       B    "]

Input: wave("this is a few words") => Output: ["This is a few words", "tHis is a few words", "thIs is a few words", "thiS is a few words", "this Is a few words", "this iS a few words", "this is A few words", "this is a Few words", "this is a fEw words", "this is a feW words", "this is a few Words", "this is a few wOrds", "this is a few woRds", "this is a few worDs", "this is a few wordS"]
```

#

<br />

# Challenge 078 Weight for weight

My solution -> *[078_weight_for_weight](078_weight_for_weight.py)*

## **_Task condition:_**

My friend John and I are members of the "Fat to Fit Club (FFC)". John is worried because each month a list with the weights of members is published and each month he is the last on the list which means he is the heaviest.

I am the one who establishes the list so I told him: "Don't worry any more, I will modify the order of the list". It was decided to attribute a `"weight"` to numbers. The weight of a number will be from now on the sum of its digits.

For example `99` will have "weight" `18`, `100` will have "weight" `1` so in the list `100` will come before `99`.

Given a string with the weights of FFC members in normal order can you give this string ordered by "weights" of these numbers?

```
"56 65 74 100 99 68 86 180 90" ordered by numbers weights becomes: 

"100 180 90 56 65 74 68 86 99"
```

When two numbers have the same "weight", let us class them as if they were strings (alphabetical ordering) and not numbers:

`180` is before `90` since, having the same "weight" (`9`), it comes before as a string.

All numbers in the list are positive numbers and the list can be empty.

### **_Examples_**

```
Input: order_weight("103 123 4444 99 2000") => Output: "2000 103 123 4444 99"

Input: order_weight("2000 10003 1234000 44444444 9999 11 11 22 123") => Output: "11 11 2000 10003 22 123 1234000 44444444 9999"

Input: order_weight("") => Output: ""
```

**_NOTES:_**

- It may happen that the input string have leading, trailing whitespaces and more than a unique whitespace between two consecutive numbers

#

<br />

# Challenge 079 Give me a Diamond

My solution -> *[079_give_me_a_diamond](079_give_me_a_diamond.py)*

## **_Task condition:_**

Jamie is a programmer, and James' girlfriend. She likes diamonds, and wants a diamond string from James. Since James doesn't know how to make this happen, he needs your help.

You need to return a string that looks like a diamond shape when printed on the screen, using asterisk (`*`) characters. Trailing spaces should be removed, and every line must be terminated with a newline character (`\n`).

Return `None` if the input is an even number or negative, as it is not possible to print a diamond of even or negative size.

_A size 3 diamond:_
```
 *
***
 *
```
...which would appear as a string of `" *\n***\n *\n"`

_A size 5 diamond:_
```
  *
 ***
*****
 ***
  *
```
...that is `"  *\n ***\n*****\n ***\n  *\n"`

### **_Examples_**

```
Input: diamond(1) => Output: "*\n"

Input: diamond(2) => Output: None

Input: diamond(3) => Output: " *\n***\n *\n"

Input: diamond(5) => Output: "  *\n ***\n*****\n ***\n  *\n"

Input: diamond(0) => Output: None

Input: diamond(-3) => Output: None
```

#

<br />

# Challenge 080 Give me a Diamond

My solution -> *[080_good_vs_evil](080_good_vs_evil.py)*

## **_Task condition:_**

Middle Earth is about to go to war. The forces of good will have many battles with the forces of evil. Different races will certainly be involved. Each race has a certain `worth` when battling against others. On the side of good we have the following races, with their associated `worth`:

| Race     | Worth |
| :------: | :---: |
| Hobbits  | 1     |
| Men      | 2     |
| Elves    | 3     |
| Dwarves  | 3     |
| Eagles   | 4     |
| Wizards  | 10    |

On the side of evil we have:

| Race     | Worth |
| :------: | :---: |
| Orcs     | 1     |
| Men      | 2     |
| Wargs    | 2     |
| Goblins  | 2     |
| Uruk Hai | 3     |
| Trolls   | 5     |
| Wizards  | 10    |

Although weather, location, supplies and valor play a part in any battle, if you add up the worth of the side of good and compare it with the worth of the side of evil, the side with the larger worth will tend to win.

Thus, given the count of each of the races on the side of good, followed by the count of each of the races on the side of evil, determine which side wins.

#### Input:

The function will be given two parameters. Each parameter will be a string of multiple integers separated by a single space. Each string will contain the count of each race on the side of good and evil.

The first parameter will contain the count of each race on the side of good in the following order:

- `Hobbits, Men, Elves, Dwarves, Eagles, Wizards`.

The second parameter will contain the count of each race on the side of evil in the following order:

- `Orcs, Men, Wargs, Goblins, Uruk Hai, Trolls, Wizards`.

All values are non-negative integers. The resulting sum of the worth for each side will not exceed the limit of a 32-bit integer.

#### Output:

Return `"Battle Result: Good triumphs over Evil"` if good wins, `"Battle Result: Evil eradicates all trace of Good"` if evil wins, or `"Battle Result: No victor on this battle field"` if it ends in a tie.

### **_Examples_**

```
Input: good_vs_evil("1 1 1 1 1 1", "1 1 1 1 1 1 1") => Output: "Battle Result: Evil eradicates all trace of Good"

Input: good_vs_evil("0 0 0 0 0 10", "0 1 1 1 1 0 0") => Output: "Battle Result: Good triumphs over Evil"

Input: good_vs_evil("1 0 0 0 0 0", "1 0 0 0 0 0 0") => Output: "Battle Result: No victor on this battle field"
```

#

<br />

# Challenge 081 Validate Credit Card Number

My solution -> *[081_validate_credit_card_number](081_validate_credit_card_number.py)*

## **_Task condition:_**

You will implement the Luhn Algorithm, which is used to help validate credit card numbers.

Given a positive integer of up to `16 digits`, return `true` if it is a valid credit card number, and `false` if it is not.

Here is the algorithm:

- Double every other digit, scanning from right to left, starting from the second digit (from the right).

Another way to think about it is: if there are an even number of digits, double every other digit starting with the first; if there are an odd number of digits, double every other digit starting with the second:

```
1714 ==> [1*, 7, 1*, 4] ==> [2, 7, 2, 4]

12345 ==> [1, 2*, 3, 4*, 5] ==> [1, 4, 3, 8, 5]

891 ==> [8, 9*, 1] ==> [8, 18, 1]
```

- If a resulting number is greater than `9`, replace it with the sum of its own digits (which is the same as subtracting `9` from it):

```
[8, 18*, 1] ==> [8, (1+8), 1] ==> [8, 9, 1]

or:

[8, 18*, 1] ==> [8, (18-9), 1] ==> [8, 9, 1]
```

- Sum all of the final digits:

```
[8, 9, 1] ==> 8 + 9 + 1 = 18
```

- Finally, take that sum and divide it by `10`. If the remainder equals zero, the original credit card number is valid.

```
18 (modulus) 10 ==> 8 , which is not equal to 0, so this is not a valid credit card number
```

### **_Examples_**

```
Input: validate(1714) => Output: False

Input: validate(12345) => Output: False

Input: validate(891) => Output: False

Input: validate(123) => Output: False

Input: validate(1) => Output: False

Input: validate(2121) => Output: True

Input: validate(1230) => Output: True
```

#

<br />

# Challenge 082 Snail

My solution -> *[082_snail](082_snail.py)*

## **_Task condition:_**

Given an `n x n` array, return the array elements arranged from outermost elements to the middle element, traveling clockwise.

```
array = [[1, 2, 3],
         [4, 5, 6],
         [7, 8, 9]]
snail(array) #=> [1, 2, 3, 6, 9, 8, 7, 4, 5]
```

For better understanding, please follow the numbers of the next array consecutively:

```
array = [[1, 2, 3],
         [8, 9, 4],
         [7, 6, 5]]
snail(array) #=> [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

### **_Examples_**

```
array = [[1, 2, 3],
         [4, 5, 6],
         [7, 8, 9]]

Input: snail(array) => Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]

array = [[1, 2, 3],
         [8, 9, 4],
         [7, 6, 5]]

Input: snail(array) => Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

array = [[]]

Input: snail(array) => Output: []

```

#

<br />

# Challenge 083 Not prime numbers

My solution -> *[083_not_prime_numbers](083_not_prime_numbers.py)*

## **_Task condition:_**

You are given two positive integers `a` and `b` (`a < b <= 20000`). Complete the function which returns a list of all those numbers in the interval `[a, b)` whose digits are made up of prime numbers (`2, 3, 5, 7`) but which are not primes themselves.

Be careful about your timing!

### **_Examples_**

```
Input: not_primes(2, 222) => Output: [22, 25, 27, 32, 33, 35, 52, 55, 57, 72, 75, 77]

Input: not_primes(2, 77) => Output: [22, 25, 27, 32, 33, 35, 52, 55, 57, 72, 75]

Input: not_primes(2700, 3000) => Output: [2722, 2723, 2725, 2727, 2732, 2733, 2735, 2737, 2752, 2755, 2757, 2772, 2773, 2775]

Input: not_primes(500, 999) => Output: [522, 525, 527, 532, 533, 535, 537, 552, 553, 555, 572, 573, 575, 722, 723, 725, 732, 735, 737, 752, 753, 755, 772, 775, 777]

Input: not_primes(999, 2500) => Output: [2222, 2223, 2225, 2227, 2232, 2233, 2235, 2252, 2253, 2255, 2257, 2272, 2275, 2277, 2322, 2323, 2325, 2327, 2332, 2335, 2337, 2352, 2353, 2355, 2372, 2373, 2375]
```

#

<br />

# Challenge 084 Connect Four

My solution -> *[084_connect_four](084_connect_four.py)*

## **_Task condition:_**

*[Connect Four - Wikipedia Description](https://en.wikipedia.org/wiki/Connect_Four)*

> _Connect Four is a game in which the players choose a color and then take turns dropping colored tokens into a six-row, seven-column vertically suspended grid. The pieces fall straight down, occupying the lowest available space within the column. The objective of the game is to be the first to form a horizontal, vertical, or diagonal line of four of one's own tokens._

The grid is `6` row by `7` columns, those being named from `A` to `G`.

You will receive a list of strings showing the order of the pieces which dropped in columns:

```
pieces_position_list = ["A_Red",
                        "B_Yellow",
                        "A_Red",
                        "B_Yellow",
                        "A_Red",
                        "B_Yellow",
                        "G_Red",
                        "B_Yellow"]
```

The list may contain up to `42` moves and shows the order the players are playing.

The first player who connects four items of the same color is the winner.

You should return `"Yellow"`, `"Red"` or `"Draw"` accordingly.

### **_Examples_**

```
Input: who_is_winner([
   "C_Yellow", "E_Red", "G_Yellow", "B_Red", "D_Yellow", "B_Red", "B_Yellow", "G_Red", "C_Yellow", "C_Red",
   "D_Yellow", "F_Red", "E_Yellow", "A_Red", "A_Yellow", "G_Red", "A_Yellow", "F_Red", "F_Yellow", "D_Red",
   "B_Yellow", "E_Red", "D_Yellow", "A_Red", "G_Yellow", "D_Red", "D_Yellow", "C_Red"
])

Output: "Yellow"

Input: who_is_winner([
   "C_Yellow", "B_Red", "B_Yellow", "E_Red", "D_Yellow", "G_Red", "B_Yellow", "G_Red", "E_Yellow", "A_Red",
   "G_Yellow", "C_Red", "A_Yellow", "A_Red", "D_Yellow", "B_Red", "G_Yellow", "A_Red", "F_Yellow", "B_Red",
   "D_Yellow", "A_Red", "F_Yellow", "F_Red", "B_Yellow", "F_Red", "F_Yellow", "G_Red", "A_Yellow", "F_Red",
   "C_Yellow", "C_Red", "G_Yellow", "C_Red", "D_Yellow", "D_Red", "E_Yellow", "D_Red", "E_Yellow", "C_Red",
   "E_Yellow", "E_Red"
])

Output: "Yellow"

Input: who_is_winner([
   "F_Yellow", "G_Red", "D_Yellow", "C_Red", "A_Yellow", "A_Red", "E_Yellow", "D_Red", "D_Yellow", "F_Red",
   "B_Yellow", "E_Red", "C_Yellow", "D_Red", "F_Yellow", "D_Red", "D_Yellow", "F_Red", "G_Yellow", "C_Red",
   "F_Yellow", "E_Red", "A_Yellow", "A_Red", "C_Yellow", "B_Red", "E_Yellow", "C_Red", "E_Yellow", "G_Red",
   "A_Yellow", "A_Red", "G_Yellow", "C_Red", "B_Yellow", "E_Red", "F_Yellow", "G_Red", "G_Yellow", "B_Red",
   "B_Yellow", "B_Red"
])

Output: "Red"

Input: who_is_winner([
   "A_Yellow", "B_Red", "B_Yellow", "C_Red", "G_Yellow", "C_Red", "C_Yellow", "D_Red", "G_Yellow", "D_Red",
   "G_Yellow", "D_Red", "F_Yellow", "E_Red", "D_Yellow"
])

Output: "Red"

Input: who_is_winner([
   "A_Red", "B_Yellow", "A_Red", "B_Yellow", "A_Red", "B_Yellow", "G_Red", "B_Yellow"
])

Output: "Yellow"

Input: who_is_winner([
   "A_Red", "B_Yellow", "A_Red", "E_Yellow", "F_Red", "G_Yellow", "A_Red", "G_Yellow"
])

Output: "Draw"
```

#

<br />

# Challenge 085 Text align justify

My solution -> *[085_text_align_justify](085_text_align_justify.py)*

## **_Task condition:_**

Your task is to emulate text justification in monospace font. You will be given a single-lined text and the expected justification width. The longest word will never be greater than this width.

Here are the rules:

- Use spaces to fill in the gaps between words.
- Each line should contain as many words as possible.
- Use `'\n'` to separate lines.
- Last line should not terminate in `'\n'`
- `'\n'` is not included in the length of a line.
- Gaps between words can't differ by more than one space.
- Lines should end with a word not a space.
- Large gaps go first, then smaller ones (`'Lorem--ipsum--dolor--sit-amet,'` (`2`, `2`, `2`, `1` spaces)).
- Last line should not be justified, use only one space between words.
- Lines with one word do not need gaps (`'somelongword\n'`).

Example with `width = 30`:

```
Lorem  ipsum  dolor  sit amet,
consectetur  adipiscing  elit.
Vestibulum    sagittis   dolor
mauris,  at  elementum  ligula
tempor  eget.  In quis rhoncus
nunc,  at  aliquet orci. Fusce
at   dolor   sit   amet  felis
suscipit   tristique.   Nam  a
imperdiet   tellus.  Nulla  eu
vestibulum    urna.    Vivamus
tincidunt  suscipit  enim, nec
ultrices   nisi  volutpat  ac.
Maecenas   sit   amet  lacinia
arcu,  non dictum justo. Donec
sed  quam  vel  risus faucibus
euismod.  Suspendisse  rhoncus
rhoncus  felis  at  fermentum.
Donec lorem magna, ultricies a
nunc    sit    amet,   blandit
fringilla  nunc. In vestibulum
velit    ac    felis   rhoncus
pellentesque. Mauris at tellus
enim.  Aliquam eleifend tempus
dapibus. Pellentesque commodo,
nisi    sit   amet   hendrerit
fringilla,   ante  odio  porta
lacus,   ut   elementum  justo
nulla et dolor.
```

Also you can always take a look at how justification works in your text editor or directly in HTML (`css: text-align: justify`).

### **_Examples_**

```
Input: justify("123 45 6", 7) => Output: "123  45\n6"

Input: justify("", 10) => Output: ""

text = """\
Lorem  ipsum  dolor  sit amet,
consectetur  adipiscing  elit.
Vestibulum    sagittis   dolor
mauris,  at  elementum  ligula
tempor  eget.  In quis rhoncus
nunc,  at  aliquet orci. Fusce
at   dolor   sit   amet  felis
suscipit   tristique.   Nam  a
imperdiet   tellus.  Nulla  eu
vestibulum    urna.    Vivamus
tincidunt  suscipit  enim, nec
ultrices   nisi  volutpat  ac.
Maecenas   sit   amet  lacinia
arcu,  non dictum justo. Donec
sed  quam  vel  risus faucibus
euismod.  Suspendisse  rhoncus
rhoncus  felis  at  fermentum.
Donec lorem magna, ultricies a
nunc    sit    amet,   blandit
fringilla  nunc. In vestibulum
velit    ac    felis   rhoncus
pellentesque. Mauris at tellus
enim.  Aliquam eleifend tempus
dapibus. Pellentesque commodo,
nisi    sit   amet   hendrerit
fringilla,   ante  odio  porta
lacus,   ut   elementum  justo
nulla et dolor."""

Input: justify(" ".join(text.split()), 30) => Output: text
```

#

<br />

# Challenge 086 Encrypt this!

My solution -> *[086_encrypt_this](086_encrypt_this.py)*

## **_Task condition:_**

You want to create secret messages which can be deciphered by the *[Decipher this!](087_decipher_this.py)*. Here are the conditions:

1. Your message is a string containing space separated words.
2. You need to encrypt each word in the message using the following rules:
   - The first letter must be converted to its `ASCII code`.
   - The second letter must be switched with the last letter
3. Keepin' it simple: There are no special characters in the input.

```
encrypt_this("Hello") == "72olle"
encrypt_this("good") == "103doo"
encrypt_this("hello world") == "104olle 119drlo"
```

### **_Examples_**

```
Input: encrypt_this("") => Output: ""

Input: encrypt_this("A wise old owl lived in an oak") => Output: "65 119esi 111dl 111lw 108dvei 105n 97n 111ka"

Input: encrypt_this("The more he saw the less he spoke") => Output: "84eh 109ero 104e 115wa 116eh 108sse 104e 115eokp"

Input: encrypt_this("The less he spoke the more he heard") => Output: "84eh 108sse 104e 115eokp 116eh 109ero 104e 104dare"

Input: encrypt_this("Why can we not all be like that wise old bird") => Output: "87yh 99na 119e 110to 97ll 98e 108eki 116tah 119esi 111dl 98dri"

Input: encrypt_this("Thank you Piotr for all your help") => Output: "84kanh 121uo 80roti 102ro 97ll 121ruo 104ple"
```

#

<br />

# Challenge 087 Decipher this!

My solution -> *[087_decipher_this](087_decipher_this.py)*

## **_Task condition:_**

You are given a secret message you need to decipher. Here are the things you need to know to decipher it:

For each word:

- the second and the last letter is switched (e.g. `Hello` becomes `Holle`)
- the first letter is replaced by its character code (e.g. `H` becomes `72`)
- there are no special characters used, only letters and spaces
- words are separated by a single space
- there are no leading or trailing spaces

```
'72olle 103doo 100ya' --> 'Hello good day'
'82yade 115te 103o'   --> 'Ready set go'
```

### **_Examples_**

```
Input: decipher_this("65 119esi 111dl 111lw 108dvei 105n 97n 111ka") => Output: "A wise old owl lived in an oak"

Input: decipher_this("84eh 109ero 104e 115wa 116eh 108sse 104e 115eokp") => Output: "The more he saw the less he spoke"

Input: decipher_this("84eh 108sse 104e 115eokp 116eh 109ero 104e 104dare") => Output: "The less he spoke the more he heard"

Input: decipher_this("87yh 99na 119e 110to 97ll 98e 108eki 116tah 119esi 111dl 98dri") => Output: "Why can we not all be like that wise old bird"

Input: decipher_this("84kanh 121uo 80roti 102ro 97ll 121ruo 104ple") => Output: "Thank you Piotr for all your help"
```

#

<br />

# Challenge 088 How many feelings?

My solution -> *[088_how_many_feelings](088_how_many_feelings.py)*

## **_Task condition:_**

You have two arguments: `string` - a string of random letters(only lowercase) and `array` - an array of strings(feelings). Your task is to return how many specific feelings are in the `array`.

```
string -> 'yliausoenvjw'
array -> ['anger', 'awe', 'joy', 'love', 'grief']
output -> '3 feelings.' // 'awe', 'joy', 'love'

string -> 'griefgriefgrief'
array -> ['anger', 'awe', 'joy', 'love', 'grief']
output -> '1 feeling.' // 'grief'

string -> 'abcdkasdfvkadf'
array -> ['desire', 'joy', 'shame', 'longing', 'fear']
output -> '0 feelings.'
```

If the feeling can be formed once - plus one to the answer.

If the feeling can be formed several times from different letters - plus one to the answer.

Eeach letter in `string` participates in the formation of all feelings. `'angerw' -> 2 feelings: 'anger' and 'awe'`. 

### **_Examples_**

```
Input: count_feelings("longi", ["anger", "awe", "joy", "longing", "grief"]) => Output: "0 feelings."

Input: count_feelings("yliausoenvjw", ["anger", "awe", "joy", "love", "grief"]) => Output: "3 feelings."

Input: count_feelings("angerw", ["anger", "awe", "joy", "love", "grief"]) => Output: "2 feelings."

Input: count_feelings("griefgriefgrief", ["anger", "awe", "joy", "love", "grief"]) => Output: "1 feeling."

Input: count_feelings("abcdkasdfvkadf", ["desire", "joy", "shame", "longing", "fear"]) => Output: "0 feelings."
```

#

<br />

# Challenge 089 Is it an isogram?

My solution -> *[089_is_it_an_isogram](089_is_it_an_isogram.py)*

## **_Task condition:_**

An `isogram` (also known as a `"nonpattern word"`) is a logological term for a word or phrase without a repeating letter. It is also used by some to mean a word or phrase in which each letter appears the same number of times, not necessarily just once.

You task is to write a function that takes a string argument and returns `True` if the string has the properties of being an isogram and `False` otherwise.

Properties:

- cannot be empty
- each letter appears the same number of times (not necessarily just once)
- letter case is not important (= case insensitive)
- non-letter characters (e.g. hyphens) should be ignored

### **_Examples_**

```
Input: is_isogram("eeen") => Output: False

Input: is_isogram("isogram") => Output: True

Input: is_isogram("aba") => Output: False

Input: is_isogram("moOse") => Output: False

Input: is_isogram("isIsogram") => Output: False
```

#

<br />

# Challenge 090 Playing with passphrases

My solution -> *[090_playing_with_passphrases](090_playing_with_passphrases.py)*

## **_Task condition:_**

Everyone knows passphrases. One can choose passphrases from poems, songs, movies names and so on but frequently they can be guessed due to common cultural references. You can get your passphrases stronger by different means. One is the following:

Choose a text in capital letters including or not digits and non alphabetic characters,

1. shift each letter by a given number but the transformed letter must be a letter (`circular shift`),
2. replace each digit by its complement to `9`,
3. keep such as non alphabetic and non digit characters,
4. downcase each letter in odd position, upcase each letter in even position (the first character is in position `0`),
5. reverse the whole result.

```
your text: "BORN IN 2015!", shift 1

1 + 2 + 3 -> "CPSO JO 7984!"

4 "CpSo jO 7984!"

5 "!4897 Oj oSpC"
```

With longer passphrases it's better to have a small and easy program. Would you write it?

### **_Examples_**

```
Input: play_pass("I LOVE YOU!!!", 1) => Output: "!!!vPz fWpM J"

Input: play_pass("MY GRANMA CAME FROM NY ON THE 23RD OF APRIL 2015", 2) => Output: "4897 NkTrC Hq fT67 GjV Pq aP OqTh gOcE CoPcTi aO"

Input: play_pass("AAABBCCY", 1) => Output: "zDdCcBbB"

Input: play_pass("MY GRANMA CAME FROM NY ON THE 23RD OF APRIL 2015", 2) => Output: "4897 NkTrC Hq fT67 GjV Pq aP OqTh gOcE CoPcTi aO"

Input: play_pass("TO BE HONEST WITH YOU I DON'T USE THIS TEXT TOOL TOO OFTEN BUT HEY... MAYBE YOUR NEEDS ARE DIFFERENT.", 5) => Output: ".ySjWjKkNi jWf xIjJs wZtD JgDfR ...dJm yZg sJyKt tTy qTtY YcJy xNmY JxZ Y'StI N ZtD MyNb yXjStM Jg tY"

Input: play_pass("IN 2012 TWO CAMBRIDGE UNIVERSITY RESEARCHERS ANALYSED PASSPHRASES FROM THE AMAZON PAY SYSTEM...", 20) => Output: "...gYnMsM SuJ HiTuGu yBn gIlZ MyMuLbJmMuJ XyMsFuHu mLyBwLuYmYl sNcMlYpChO YaXcLvGuW IqN 7897 hC"

Input: play_pass("IN 2012 TWO CAMBRIDGE UNIVERSITY RESEARCHERS ANALYSED PASSPHRASES FROM THE AMAZON PAY SYSTEM...", 10) => Output: "...wOdCiC IkZ XyJkWk oRd wYbP CoCkBrZcCkZ NoCiVkXk cBoRmBkOcOb iDsCbOfSxE OqNsBlWkM YgD 7897 xS"

Input: play_pass("1ONE2TWO3THREE4FOUR5FIVE6SIX7SEVEN8EIGHT9NINE", 5) => Output: "JsNs0yMlNj1sJaJx2cNx3jAnK4WzTk5jJwMy6tBy7jSt8"

Input: play_pass("AZ12345678ZA", 1) => Output: "bA12345678aB"

Input: play_pass("!!!VPZ FWPM J", 25) => Output: "I LoVe yOu!!!"

Input: play_pass("BOY! YOU WANTED TO SEE HIM? IT'S YOUR FATHER:-)", 15) => Output: ")-:gTwIpU GjDn h'iX ?bXw tTh dI StIcPl jDn !NdQ"

Input: play_pass("FOR THIS REASON IT IS RECOMMENDED THAT PASSPHRASES NOT BE REUSED ACROSS DIFFERENT OR UNIQUE SITES AND SERVICES.", 15) => Output: ".hTrXkGtH ScP HtIxH TjFxCj gD IcTgTuUxS HhDgRp sThJtG Tq iDc hThPgWeHhPe iPwI StScTbBdRtG Hx iX CdHpTg hXwI GdU"

Input: play_pass("ONCE UPON A TIME YOU DRESSED SO FINE (1968)", 12) => Output: ")1308( qZuR Ae pQeEqDp gAk qYuF M ZaBg qOzA"

Input: play_pass("AH, YOU'VE GONE TO THE FINEST SCHOOL ALL RIGHT, MISS LONELY", 12) => Output: "KxQzAx eEuY ,fTsUd xXm xAaToE FeQzUr qTf aF QzAs qH'GaK ,tM"

Input: play_pass("THE SPECIES, NAMED AFTER THE GREEK GOD OF THE UNDERWORLD, LIVES SOME 3,600 FEET UNDERGROUND.", 8) => Output: ".LvCwZoZmLvC BmMn 993,6 mUwA AmDqT ,lTzWeZmLvC MpB Nw lWo sMmZo mPb zMbNi lMuIv ,AmQkMxA MpB"
```

#

<br />

# Challenge 091 The most common letter

My solution -> *[091_the_most_common_letter](091_the_most_common_letter.py)*

## **_Task condition:_**

Find the most common letter (not a space) in the given `string` (comprised of at least 3 lowercase words) and replace it with the given `letter`.

If such letters are two or more, choose the one that appears earliest in the `string`.

```
('my mom loves me as never did', 't') => 'ty tot loves te as never did'
('real talk bro', 'n') => 'neal talk bno'
('great job go ahead', 'k') => 'grekt job go khekd'
```

### **_Examples_**

```
Input: replace_common("my mom loves me as never did", "t") => Output: "ty tot loves te as never did"

Input: replace_common("real talk bro", "n") => Output: "neal talk bno"

Input: replace_common("great job go ahead", "k") => Output: "grekt job go khekd"

Input: replace_common("yyyaaa twwww ttt uuu ccca", "p") => Output: "yyyppp twwww ttt uuu cccp"
```

#

<br />

# Challenge 092 Dashatize it

My solution -> *[092_dashatize_it](092_dashatize_it.py)*

## **_Task condition:_**

Given an integer, return a string with dash `'-'` marks before and after each odd digit, but do not begin or end the string with a dash mark.

```
274 -> "2-7-4"
6815 -> "68-1-5"
```

### **_Examples_**

```
Input: dashatize(274) => Output: "2-7-4"

Input: dashatize(5311) => Output: "5-3-1-1"

Input: dashatize(86320) => Output: "86-3-20"

Input: dashatize(974302) => Output: "9-7-4-3-02"

Input: dashatize(0) => Output: "0"

Input: dashatize(-1) => Output: "1"

Input: dashatize(-28369) => Output: "28-3-6-9"
```

#

<br />

# Challenge 093 Basic Encryption

My solution -> *[093_basic_encryption](093_basic_encryption.py)*

## **_Task condition:_**

The most basic encryption method is to map a char to another char by a certain math rule. Because every char has an `ASCII` value, we can manipulate this value with a simple math expression. For example `'a' + 1` would give us `'b'`, because `'a'` value is `97` and `'b'` value is `98`.

You will need to write a method which does exactly that - get a string as text and an int as the rule of manipulation, and should return encrypted text. for example:

```
encrypt("a", 1) = "b"
```

Full `ASCII` table is used on our question (`256 chars`) - so `0-255` are the valid values.

If the value exceeds `255`, it should `'wrap'`. ie. if the value is `345` it should wrap to `89`. 

### **_Examples_**

```
Input: encrypt("", 1) => Output: ""

Input: encrypt("a", 1) => Output: "b"

Input: encrypt("please encrypt me", 2) => Output: "rngcug\"gpet{rv\"og"
```

#

<br />

# Challenge 094 Simple Fun #170: Sum Groups

My solution -> *[094_simple_fun_170_sum_groups](094_simple_fun_170_sum_groups.py)*

## **_Task condition:_**

Given an array of integers, sum consecutive even numbers and consecutive odd numbers. Repeat the process while it can be done and return the length of the final array.

For `arr = [2, 1, 2, 2, 6, 5, 0, 2, 0, 5, 5, 7, 7, 4, 3, 3, 9]`

The result should be `6`.

```
[2, 1, 2, 2, 6, 5, 0, 2, 0, 5, 5, 7, 7, 4, 3, 3, 9]  -->
        2+2+6       0+2+0     5+5+7+7       3+3+9
[2, 1,   10,    5,    2,        24,     4,   15   ] -->
                              2+24+4
[2, 1,   10,    5,             30,           15   ]

The length of final array is 6
```

- `[input]` integer array `arr` - a non-empty array, `1 ≤ arr.length ≤ 1000`, `0 ≤ arr[i] ≤ 1000`
- `[output]` an integer - the length of the final array

### **_Examples_**

```
Input: sum_groups([2, 1, 2, 2, 6, 5, 0, 2, 0, 5, 5, 7, 7, 4, 3, 3, 9]) => Output: 6

Input: sum_groups([2, 1, 2, 2, 6, 5, 0, 2, 0, 3, 3, 3, 9, 2]) => Output: 5

Input: sum_groups([2]) => Output: 1

Input: sum_groups([1, 2]) => Output: 2

Input: sum_groups([1, 1, 2, 2]) => Output: 1
```

#

<br />

# Challenge 095 Product of consecutive Fib numbers

My solution -> *[095_product_of_consecutive_fib_numbers](095_product_of_consecutive_fib_numbers.py)*

## **_Task condition:_**

The Fibonacci numbers are the numbers in the following integer sequence (`Fn`): `0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, ...`

such that:

_F(0) = 0_

_F(1) = 1_

_F(n) = F(n − 1) + F(n − 2)_

Given a number, say `prod` (for product), we search two Fibonacci numbers `F(n)` and `F(n + 1)` verifying:

_F(n) ∗ F(n + 1) = prod_

Your function takes an integer (`prod`) and returns tuple:

- if `F(n) * F(n + 1) = prod`:

```
(F(n), F(n + 1), True)
```

- if you do not find two consecutive `F(n)` verifying `F(n) * F(n + 1) = prod`:

```
(F(n), F(n + 1), False)
```

where `F(n)` is the smallest one such as `F(n) * F(n + 1) > prod`.

```
714 ---> (21, 34, True)
--> since F(8) = 21, F(9) = 34 and 714 = 21 * 34

800 --->  (34, 55, False)
--> since F(8) = 21, F(9) = 34, F(10) = 55 and 21 * 34 < 800 < 34 * 55
```

### **_Examples_**

```
Input: product_fib(4895) => Output: [55, 89, True]

Input: product_fib(5895) => Output: [89, 144, False]
```

#

<br />

# Challenge 096 Alex & snooker: scores

My solution -> *[096_alex_and_snooker_scores](096_alex_and_snooker_scores.py)*

## **_Task condition:_**

Alex is a devoted fan of the Snooker Masters and, in particular, recorded the results of all the matches. Help Alex determine the score of the matches.

A string with a score is presented as follows: `"24-79(72); 16-101(53); ..."`
- `"24"` - points scored by the first player;
- `"79"` - the number of points scored by the second player.
- `"(72)"` - the maximum score for one approach.

Also, a player's score may be expressed as `105(53,52)`:
- `"105"` - points in the frame, `"53"` and `"52"` - two separate numbers (not floats) giving the maximum points in the frame.

Frames are separated by `";"` and the players' scores by `"-"`.

It should count the number of frames won by each player and output the data as a `"[10,7]"`.

### **_Examples_**

```
score = "24-79(72); 16-101(53); 86(58)-27; 31-90(74); 0-115(115); 67-40; 61-21; 81(55)-23; 51-14; 124(56,68)-4; 67-12; 108(85)-15; 1-117(117); 1-92(92); 130(112)-0; 1-106(53); 59-39"

Input: frame(score) => Output: [10,7]
```

#

<br />

# Challenge 097 1 Two 3 Four 5!

My solution -> *[097_1_two_3_four_5](097_1_two_3_four_5.py)*

## **_Task condition:_**

You are given a non-negative integer `num` containing at most `15` digits.

Your task is to transform each digit into either its original digit or a repeated, case-alternating repitition of the digit's English word, according to the rules below.

Treat the input as if it is `1-indexed` (The first digit in the input is at position `1`).

The rules depend on whether the total number of digits is even or odd.

### Even-length numbers

When `num` has an even number of digits:
- Even digits are converted to their English word.
- Odd digits remain unchanged.
- The converted English word must contain exactly as many characters as the digit's position, starting as lowercase. See below for a more in-depth explanation.

### Odd-length numbers

When `num` has an odd number of digits, the rules are reversed:
- Odd digits are converted to their English word.
- Even digits remain unchanged.
- The converted English word must contain exactly as many characters as the digit's position, starting as uppercase. See below for a more in-depth explanation.

### Repeating words

A converted digit is represented by its English word, repeated as necessary to produce exactly the same number of characters as its position.

The case changes each time the end of the word is reached.

For example, the word `four` produces:

```
position 1: f
position 2: fo
position 3: fou
position 4: four
position 5: fourF
position 6: fourFO
position 7: fourFOU
position 8: fourFOUR
position 9: fourFOURf
position 10: fourFOURfo
position 11: fourFOURfou
position 12: fourFOURfour
```

The resulting pieces are concatenated together and returned as a single string.

For an even-length number:

```
num = 47309534

position: 1 2 3 4    5 6 7 8 
digit:    4 7 3 0    9 5 3 4
          f 7 3 zero 9 5 3 fourFOUR
          
result: "f73zero953fourFOUR"
```

For an odd-length number:

```
num = 34266262106

position: 1 2 3 4 5 6 7 8 9         10 11
digit:    3 4 2 6 6 2 6 2 1         0  6
          T 4 2 6 6 2 6 2 ONEoneONE 0  6

result: "T4266262ONEoneONE06"
```

The exact capitalization and number of characters in each converted word follow the rules above.

The return value is always a string.

### **_Examples_**

```
Input: conv(0) => Output: "0"

Input: conv(11) => Output: "11"

Input: conv(1101) => Output: "11zer1"

Input: conv(54563) => Output: "F4FIV6THREE"

Input: conv(47309534) => Output: "f73zero953fourFOUR"

Input: conv(34266262106) => Output: "T4266262ONEoneONE06"

Input: conv(15795379351687) => Output: "15795379351sixSIXsixSIXeightEIGHTeig7"

Input: conv(157953793516872) => Output: "OFISEVNINEFIVEfTHREEtSEVENseNINEnineTHREEthreFIVEfiveFIONEoneONEon68SEVENsevenSEVE2"
```

#

<br />

# Challenge 098 Alfred's Laundry Robot

My solution -> *[098_alfreds_laundry_robot](098_alfreds_laundry_robot.py)*

## **_Task condition:_**

Alfred Pennyworth has created a robot to drop off Batman's leotards at the launderette, but he needs some help coding the robot's path-finding function through Gotham City.

Gotham City is laid out as a perfect `1 km × 1 km` grid and is navigated using north, east, south, and west (`n, e, s, w`) commands. There are two launderettes for the robot to choose from, but unfortunately, the robot can sometimes get lost.

Write a function that returns `True` if the robot's final position is the location of either launderette, and `False` otherwise.

Launderette location 1: `e, n, e, e, n`.  
Launderette location 2: `w, n, w, n, w, w, n`. 

### **_Examples_**

```
Input: path_finding("eneen") => Output: True

Input: path_finding("wnwnwwn") => Output: True

Input: path_finding("seennen") => Output: True

Input: path_finding("nsnnenwwswwwn") => Output: True

Input: path_finding("nsnnnenwnwswwwn") => Output: False

Input: path_finding("nsnsnsnsnsnsnseww") => Output: False

Input: path_finding("neswneswwsne") => Output: False
```

#

<br />

# Challenge 099 Pascal's Triangle #2

My solution -> *[099_pascals_triangle_2](099_pascals_triangle_2.py)*

## **_Task condition:_**

Here you will create the classic *[Pascal's triangle](https://en.wikipedia.org/wiki/Pascal%27s_triangle)*.

Your function will be passed the depth of the triangle and your code has to return the corresponding `Pascal's triangle` up to that depth.

The triangle should be returned as a nested array. For example:

```
pascal(5) -> [[1], [1,1], [1,2,1], [1,3,3,1], [1,4,6,4,1]]
```

To build the triangle, start with a single `1` at the top, for each number in the next row you just take the two numbers above it and add them together, except for the edges, which are all `1`. e.g.:

```
      1
    1   1
  1   2   1
1   3   3   1
```

### **_Examples_**

```
Input: pascal(1) => Output: [[1]]

Input: pascal(5) => Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
```

#

<br />

# Challenge 100 Wave Sorting

My solution -> *[100_wave_sorting](100_wave_sorting.py)*

## **_Task condition:_**

A list of integers is sorted in `“Wave”` order if alternate items are not less than their immediate neighbors (thus the other alternate items are not greater than their immediate neighbors).

Thus, the array `[4, 1, 7, 5, 6, 2, 3]` is in `Wave` order because `4 >= 1`, then `1 <= 7`, then `7 >= 5`, then `5 <= 6`, then `6 >= 2`, and finally `2 <= 3`.

The wave-sorted lists has to begin with an element not less than the next, so `[1, 4, 5, 3]` is not sorted in `Wave` because `1 < 4`.

Your task is to implement a function that takes a list of integers and sorts it into wave order.

Mutate the input in place; your function shouldn't return anything.

### **_Examples_**

```
Input: wave_sort([]) => Output: []

Input: wave_sort([1]) => Output: [1]

Input: wave_sort([1, 2]) => Output: [2, 1]

Input: wave_sort([2, 1]) => Output: [2, 1]

Input: wave_sort([1, 1, 1, 1]) => Output: [1, 1, 1, 1]

Input: wave_sort([1, 2, 3]) => Output: [3, 1, 2]

Input: wave_sort([1, 3, 2]) => Output: [3, 1, 2]

Input: wave_sort([2, 1, 3]) => Output: [3, 1, 2]

Input: wave_sort([2, 3, 1]) => Output: [3, 1, 2]

Input: wave_sort([3, 1, 2]) => Output: [3, 1, 2]

Input: wave_sort([3, 2, 1]) => Output: [3, 1, 2]

Input: wave_sort([1, 2, 34, 4, 5, 5, 5, 65, 6, 65, 5454, 4]) => Output: [5454, 1, 65, 2, 65, 4, 34, 4, 6, 5, 5, 5]
```

**_NOTES:_**

- The resulting array shouldn't necessarily match anyone in the tests, the tests merely check that the array is now wave sorted and contains the same elements as before.

#

<br />

# Challenge 101 Digit Racers

My solution -> *[101_digit_racers](101_digit_racers.py)*

## **_Task condition:_**

- Many of the digits, zero through nine showed up for a race one day.

- The digit with the most occurences in the input string got `1st` place.

- The digit that had the second most occurences got `2nd` place, and so on it went, possibly all the way to `10th` place.

- When there were ties, the digit with the largest index in the input string was listed first, `2nd` largest index listed next, and so on.

- Digits that didnt make it to the race were listed at the bottom in ascending order like this as example `"Absent digits: 3, 7"`.

- If none of the digits were absent from the race, the bottom of the winners list would display `"All digits present"`.

- The end of each line has a break except for the last.

```
Input: "00009393936611528"

Output: """1st place: 0
           2nd place: 3, 9
           3rd place: 1, 6
           4th place: 8, 2, 5
           Absent digits: 4, 7"""
```

Notice in the above example, the tied digits are listed in order of `larger indexes` first.

Input and Output:

- input: a `string` of one or more digits.

- output: a `string` formatted as in the above example.

### **_Examples_**

```
Input: digit_racers("7171")

Output: "1st place: 1, 7\n"
        "Absent digits: 0, 2, 3, 4, 5, 6, 8, 9"

-----------------------------------------------

Input: digit_racers("5501234567789")

Output: "1st place: 5\n"
        "2nd place: 7\n"
        "3rd place: 9, 8, 6, 4, 3, 2, 1, 0\n"
        "All digits present"

-----------------------------------------------

Input: digit_racers("226260"))

Output: "1st place: 2\n"
        "2nd place: 6\n"
        "3rd place: 0\n"
        "Absent digits: 1, 3, 4, 5, 7, 8, 9"

-----------------------------------------------

Input: digit_racers("666661117777009")

Output: "1st place: 6\n"
        "2nd place: 7\n"
        "3rd place: 1\n"
        "4th place: 0\n"
        "5th place: 9\n"
        "Absent digits: 2, 3, 4, 5, 8"

-----------------------------------------------

Input: digit_racers("01234567899876543210")

Output: "1st place: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9\n"
        "All digits present"

-----------------------------------------------

Input: digit_racers("555055007030059926922294411")

Output: "1st place: 5, 0\n"
        "2nd place: 9, 2\n"
        "3rd place: 1, 4\n"
        "4th place: 6, 3, 7\n"
        "Absent digits: 8"

-----------------------------------------------

Input: digit_racers("5355555555022222222999999111211199333337177770004448865")

Output: "1st place: 5\n"
        "2nd place: 2\n"
        "3rd place: 9\n"
        "4th place: 1\n"
        "5th place: 3\n"
        "6th place: 7\n"
        "7th place: 0\n"
        "8th place: 4\n"
        "9th place: 8\n"
        "10th place: 6\n"
        "All digits present"
```

#

<br />

# Challenge 102 Slices of a Series of Digits

My solution -> *[102_slices_of_a_series_of_digits](102_slices_of_a_series_of_digits.py)*

## **_Task condition:_**

Write a program that will take a `string of digits` and give you all the possible consecutive slices of length `n` in that string.

Raise an error if `n` is larger than the length of the string.

For example, the string `"01234"` has the following `2-digit` slices:

```
[0, 1], [1, 2], [2, 3], [3, 4]
```

The same string has the following `4-digit` slices:

```
[0, 1, 2, 3], [1, 2, 3, 4]
```

### **_Examples_**

```
Input: series_slices("01234", 2) => Output: [[0, 1], [1, 2], [2, 3], [3, 4]]

Input: series_slices("01234", 4) => Output: [[0, 1, 2, 3], [1, 2, 3, 4]]

Input: series_slices("01234", 6) => Output: "error expected"
```

#

<br />

# Challenge 103 Catalog

My solution -> *[103_catalog](103_catalog.py)*

## **_Task condition:_**

You are given a small extract of a catalog:

```
s = "<prod><name>drill</name><prx>99</prx><qty>5</qty></prod>

<prod><name>hammer</name><prx>10</prx><qty>50</qty></prod>

<prod><name>screwdriver</name><prx>5</prx><qty>51</qty></prod>

<prod><name>table saw</name><prx>1099.99</prx><qty>5</qty></prod>

<prod><name>saw</name><prx>9</prx><qty>10</qty></prod>

...

```

where

- `name` stands for name of an article i.e `"saw"`
- `prx` stands for price of an article
- `qty` stands for quantity of an article.

The function `catalog(s, "saw")` returns the `line(s)` corresponding to the article with `$` before the prices:

```
"table saw > prx: $1099.99 qty: 5\nsaw > prx: $9 qty: 10\n..."
```

If the article is not in the catalog return `"Nothing"`.

### **_Examples_**

```
s = """<prod><name>drill</name><prx>99</prx><qty>5</qty></prod>

<prod><name>hammer</name><prx>10</prx><qty>50</qty></prod>

<prod><name>screwdriver</name><prx>5</prx><qty>51</qty></prod>

<prod><name>table saw</name><prx>1099.99</prx><qty>5</qty></prod>

<prod><name>saw</name><prx>9</prx><qty>10</qty></prod>

<prod><name>chair</name><prx>100</prx><qty>20</qty></prod>

<prod><name>fan</name><prx>50</prx><qty>8</qty></prod>

<prod><name>wire</name><prx>10.8</prx><qty>15</qty></prod>

<prod><name>battery</name><prx>150</prx><qty>12</qty></prod>

<prod><name>pallet</name><prx>10</prx><qty>50</qty></prod>

<prod><name>wheel</name><prx>8.80</prx><qty>32</qty></prod>

<prod><name>extractor</name><prx>105</prx><qty>17</qty></prod>

<prod><name>bumper</name><prx>150</prx><qty>3</qty></prod>

<prod><name>ladder</name><prx>112</prx><qty>12</qty></prod>

<prod><name>hoist</name><prx>13.80</prx><qty>32</qty></prod>

<prod><name>platform</name><prx>65</prx><qty>21</qty></prod>

<prod><name>car wheel</name><prx>505</prx><qty>7</qty></prod>

<prod><name>bicycle wheel</name><prx>150</prx><qty>11</qty></prod>

<prod><name>big hammer</name><prx>18</prx><qty>12</qty></prod>

<prod><name>saw for metal</name><prx>13.80</prx><qty>32</qty></prod>

<prod><name>wood pallet</name><prx>65</prx><qty>21</qty></prod>

<prod><name>circular fan</name><prx>80</prx><qty>8</qty></prod>

<prod><name>exhaust fan</name><prx>62</prx><qty>8</qty></prod>

<prod><name>window fan</name><prx>62</prx><qty>8</qty></prod>"""


Input: catalog(s, "ladder") => Output: "ladder > prx: $112 qty: 12"

Input: catalog(s, "saw") => Output: "table saw > prx: $1099.99 qty: 5\r\nsaw > prx: $9 qty: 10\r\nsaw for metal > prx: $13.80 qty: 32"

Input: catalog(s, "wood pallet") => Output: "wood pallet > prx: $65 qty: 21"
```

**_NOTES:_**

- There is a blank line between two lines of the catalog.

- The same article may appear more than once. If that happens return all the lines concerned by the article (in the same order as in the catalog.

- The line separator of results `\r\n`.

#

<br />

# Challenge 104 Time-like string format

My solution -> *[104_time_like_string_format](104_time_like_string_format.py)*

## **_Task condition:_**

Build up a method that takes a positive integer and formats it to a `"time - like"` format.

The method must raise an exception if its hour length is less than `3` digits and greater than `4`.

```
800   --> '8:00'
1000  --> '10:00'
1451  --> '14:51'
3351  --> '33:51'
10000 --> raise an exception
```

### **_Examples_**

```
Input: solution(800) => Output: "8:00"

Input: solution(1000) => Output: "10:00"

Input: solution(1451) => Output: "14:51"

Input: solution(3351) => Output: "33:51"

Input: solution(10000) => Output: "Function should raise an exception"
```

#

<br />

# Challenge 105 Positions Average

My solution -> *[105_positions_average](105_positions_average.py)*

## **_Task condition:_**

Suppose you have 4 numbers: `0, 9, 6, 4` and 3 strings composed with them:

```
s1 = "6900690040"
s2 = "4690606946"
s3 = "9990494604"
```

Compare `s1` and `s2` to see how many positions they have in common: `0` at index `3`, `6` at index `4`, `4` at index `8` : `3` common positions out of ten.

Compare `s1` and `s3` to see how many positions they have in common: `9` at index `1`, `0` at index `3`, `9` at index `5` : `3` common positions out of ten.

Compare `s2` and `s3`. We find `2` common positions out of ten.

So for the `3` strings we have `8` common positions out of `30` ie `0.2666...` or `26.666...%`.

Given `n` substrings (`n >= 2`) in a string `s` our function `pos_average` will calculate the average percentage of positions that are the same between the `(n * (n-1)) / 2` sets of substrings taken amongst the given `n` substrings. It can happen that some substrings are duplicate but since their ranks are not the same in `s` they are considered as different substrings.

The function returns the percentage formatted as a float with `10` decimals but the result is tested at `1e.-9`.

Given string `s = "444996, 699990, 666690, 096904, 600644, 640646, 606469, 409694, 666094, 606490"` composing a set of `n = 10` substrings (hence `45` combinations), `pos_average` returns `29.2592592593`.

In a set the `n` substrings will have the same length (` > 0 `).

### **_Examples_**

```
Input: pos_average("466960, 069060, 494940, 060069, 060090, 640009, 496464, 606900, 004000, 944096") => Output: 26.6666666667

Input: pos_average("444996, 699990, 666690, 096904, 600644, 640646, 606469, 409694, 666094, 606490") => Output: 29.2592592593

Input: pos_average("449404, 099090, 600999, 694460, 996066, 906406, 644994, 699094, 064990, 696046") => Output: 24.4444444444

Input: pos_average("660999, 969060, 044604, 009494, 609009, 640090, 994446, 949940, 046999, 609444") => Output: 22.9629629630

Input: pos_average("996060, 606494, 964494, 460409, 609449, 969600, 960944, 960006, 666049, 090996") => Output: 24.8148148148

Input: pos_average("40664064, 60460960, 00669664, 94040464, 04006499, 00466666, 90966460, 64494990") => Output: 29.0178571429

Input: pos_average("64040600, 64464440, 60006040, 49609906, 46664409, 99464446, 90446964, 96940090") => Output: 20.5357142857

Input: pos_average("99494909, 60004094, 60090496, 64664669, 49909604, 49999064, 46009964, 44494444") => Output: 25.4464285714

Input: pos_average("46904946, 60996660, 64040460, 40449469, 46440460, 96090699, 06600440, 44046966") => Output: 27.6785714286

Input: pos_average("46099969, 64096999, 44949949, 06409969, 09064604, 90490494, 04600696, 94469969") => Output: 25.8928571429

Input: pos_average("4444444, 4444444, 4444444, 4444444, 4444444, 4444444, 4444444, 4444444") => Output: 100

Input: pos_average("0, 0, 0, 0, 0, 0, 0, 0") => Output: 100

Input: pos_average("0, 0, 1") => Output: 33.3333333333
```

#

<br />

# Challenge 106 Easy Balance Checking

My solution -> *[106_easy_balance_checking](106_easy_balance_checking.py)*

## **_Task condition:_**

You are given a (small) check book as a - sometimes - cluttered (by non-alphanumeric characters) string:

```
"1000.00
125 Market 125.45
126 Hardware 34.95
127 Video 7.45
128 Book 14.32
129 Gasoline 16.10"
```

The first line shows the original balance. Each other line (when not blank) gives information: check number, category, check amount. (Input form may change depending on the language).

First you have to clean the lines keeping only letters, digits, dots and spaces.

Then return a report as a string (underscores show spaces -- don't put them in your solution. They are there so you can see them and how many of them you need to have):

```
"Original_Balance:_1000.00
125_Market_125.45_Balance_874.55
126_Hardware_34.95_Balance_839.60
127_Video_7.45_Balance_832.15
128_Book_14.32_Balance_817.83
129_Gasoline_16.10_Balance_801.73
Total_expense__198.27
Average_expense__39.65"
```

On each line of the report you have to add the new balance and then in the last two lines the total expense and the average expense. So as not to have a too long result string we don't ask for a properly formatted result.

### **_Examples_**

```
b1 = """1000.00!=

125 Market !=:125.45
126 Hardware =34.95
127 Video! 7.45
128 Book :14.32
129 Gasoline ::16.10
"""

Input: balance(b1)

Output:

"""Original Balance: 1000.00\r
125 Market 125.45 Balance 874.55\r
126 Hardware 34.95 Balance 839.60\r
127 Video 7.45 Balance 832.15\r
128 Book 14.32 Balance 817.83\r
129 Gasoline 16.10 Balance 801.73\r
Total expense  198.27\r
Average expense  39.65"""

-----------------------------------------------

b2 = """1233.00
125 Hardware;! 24.8?;
123 Flowers 93.5
127 Meat 120.90
120 Picture 34.00
124 Gasoline 11.00
123 Photos;! 71.4?;
122 Picture 93.5
132 Tyres;! 19.00,?;
129 Stamps 13.6
129 Fruits{} 17.6
129 Market;! 128.00?;
121 Gasoline;! 13.6?;"""

Input: balance(b2)

Output:

"""Original Balance: 1233.00\r
125 Hardware 24.80 Balance 1208.20\r
123 Flowers 93.50 Balance 1114.70\r
127 Meat 120.90 Balance 993.80\r
120 Picture 34.00 Balance 959.80\r
124 Gasoline 11.00 Balance 948.80\r
123 Photos 71.40 Balance 877.40\r
122 Picture 93.50 Balance 783.90\r
132 Tyres 19.00 Balance 764.90\r
129 Stamps 13.60 Balance 751.30\r
129 Fruits 17.60 Balance 733.70\r
129 Market 128.00 Balance 605.70\r
121 Gasoline 13.60 Balance 592.10\r
Total expense  640.90\r
Average expense  53.41"""
```

**_NOTES:_**

- It may happen that one (or more) line(s) is (are) blank.
- Round to `2` decimals your calculated results (without traling 0).
- The line separator of results must be `\r\n`.

#

<br />

# Challenge 107 Cancellable Item Transactions

My solution -> *[107_cancellable_item_transactions](107_cancellable_item_transactions.py)*

## **_Task condition:_**

#### 1. Transaction Log

You're given a string of item transactions, for example:

- `"2A3B4C1A2A"`
- `"5X6X1Y2Z1Y8X"`

Each transaction consists of a number followed by a letter, indicating the quantity of an item.

For example, `"4A"` means `4` units of item `A`.

The string should be processed from left to right.

#### 2. Cancellation Rule

Sometimes, a letter appears on its own. This means that the most recent transaction of that item is removed, if one exists.

_If there is no recent transaction for that item, the operation has no effect._

#### 3. Pricelist

You're also given a pricelist (hashmap/dictionary), mapping each item to its unit price

**Your task is to calculate the total price using the `transaction` string and `pricelist`**

**_Constraints:_**

- Multiple consecutive cancellations may occur
- Negative quantities will be tested
- Quantities with multiple digits will be tested

### **_Examples_**

```
Input: calculate({"X":0,"Y":0,"Z":0},"5X6Y20Z1X6Y") => Output: 0

Input: calculate({"R":1,"Q":2,"E":3,"X":4},"4R1Q4X2E1R2X") => Output: 37

Input: calculate({"T":12,"F":6},"2F5T1T") => Output: 84

Input: calculate({"G":1,"M":1,"F":1,"H":1,"J":1},"5J2F7M1H9G6M1H") => Output: 31

Input: calculate({"E":67},"1E") => Output: 67

Input: calculate({"X":3,"Y":3,"Z":3},"2X-1Y7X2Z-1Z9Y5X-3Y") => Output: 60

Input: calculate({"W":12},"9W6W-2W8W5W-4W1W") => Output: 276

Input: calculate({"X":1,"Y":2,"Z":5},"10X22Y12Z2X") => Output: 116

Input: calculate({"K":0,"P":2,"B":6,"M":4},"50K10P42B521M4K125B") => Output: 3106

Input: calculate({"A":3,"B":1,"C":4},"3C2B1AC") => Output: 5

Input: calculate({"D":6,"B":10,"G":2},"5D4GG6B2D1GBD") => Output: 32

Input: calculate({"A":4,"B":3,"C":2,"D":1},"6D1A3B5A2C3AAAA") => Output: 19

Input: calculate({"S":12,"I":56,"G":2,"M":1,"A":8}, "5G1S7M2I9A6SMISGAS") => Output: 0

Input: calculate({"T":1,"V":5},"6TVTT2V") => Output: 10

Input: calculate({"L":2,"M":4,"N":6,"O":8},"12LO3MLL5L1O4N") => Output: 54

Input: calculate({"W":2,"D":4},"DWDWDWWD") => Output: 0
```

#

<br />

# Challenge 108 Ranking NBA teams

My solution -> *[108_ranking_nba_teams](108_ranking_nba_teams.py)*

## **_Task condition:_**

You are given a string with results of NBA teams separated by commas e.g:

r = `"Los Angeles Clippers 104 Dallas Mavericks 88,New York Knicks 101 Atlanta Hawks 112,Indiana Pacers 103 Memphis Grizzlies 112,  Los Angeles Clippers 100 Boston Celtics 120"`

A team name is composed of one, two or more words built with letters or digits: `Atlanta Hawks`, `Philadelphia 76ers`...

Given a string of results `r` and the name of a team (parameter : `to_find`) your function `nba_cup(result_sheet, to_find)` will return as a string

- the name of the team followed by `:` and
- the number of matches won by the team
- the number of draws
- the number of matches lost by the team
- the total number of points scored by the team
- the total number of points conceded by the team

and finally a kind of marks in our ranking system

- a team marks `3` if it is a win
- a team marks `1` if it is a draw
- a team marks `0` if it is a loss.

The return format is:

```
"Team Name:W=nb of wins;D=nb of draws;L=nb of losses;Scored=nb;Conceded=nb;Points=nb"
```

#### Remarks:

The team name `""` returns `""`.

If a team name can't be found in the given string of results you will return `"Team Name:This team didn't play!"`.

The scores must be integers. If a score is a float number (`abc.xyz...`) you will return: `"Error(float number):the concerned string"`.

```
nba_cup(r, "Los Angeles Clippers") -> "Los Angeles Clippers:W=1;D=0;L=1;Scored=204;Conceded=208;Points=3"

nba_cup(r, "Boston Celtics") -> "Boston Celtics:W=1;D=0;L=0;Scored=120;Conceded=100;Points=3"

nba_cup(r, "") -> ""

nba_cup(r, "Boston Celt") -> "Boston Celt:This team didn't play!"

r0="New York Knicks 101.12 Atlanta Hawks 112"
nba_cup(r0, "Atlanta Hawks") -> "Error(float number):New York Knicks 101.12 Atlanta Hawks 112"
```

### **_Examples_**

```
r = ("Los Angeles Clippers 104 Dallas Mavericks 88,New York Knicks 101 Atlanta Hawks 112,Indiana Pacers 103 Memphis Grizzlies 112,"
     "Los Angeles Lakers 111 Minnesota Timberwolves 112,Phoenix Suns 95 Dallas Mavericks 111,Portland Trail Blazers 112 New Orleans Pelicans 94,"
     "Sacramento Kings 104 Los Angeles Clippers 111,Houston Rockets 85 Denver Nuggets 105,Memphis Grizzlies 76 Cleveland Cavaliers 106,"
     "Milwaukee Bucks 97 New York Knicks 122,Oklahoma City Thunder 112 San Antonio Spurs 106,Boston Celtics 112 Philadelphia 76ers 95,"
     "Brooklyn Nets 100 Chicago Bulls 115,Detroit Pistons 92 Utah Jazz 87,Miami Heat 104 Charlotte Hornets 94,"
     "Toronto Raptors 106 Indiana Pacers 99,Orlando Magic 87 Washington Wizards 88,Golden State Warriors 111 New Orleans Pelicans 95,"
     "Atlanta Hawks 94 Detroit Pistons 106,Chicago Bulls 97 Cleveland Cavaliers 95,"
     "San Antonio Spurs 111 Houston Rockets 86,Chicago Bulls 103 Dallas Mavericks 102,Minnesota Timberwolves 112 Milwaukee Bucks 108,"
     "New Orleans Pelicans 93 Miami Heat 90,Boston Celtics 81 Philadelphia 76ers 65,Detroit Pistons 115 Atlanta Hawks 87,"
     "Toronto Raptors 92 Washington Wizards 82,Orlando Magic 86 Memphis Grizzlies 76,Los Angeles Clippers 115 Portland Trail Blazers 109,"
     "Los Angeles Lakers 97 Golden State Warriors 136,Utah Jazz 98 Denver Nuggets 78,Boston Celtics 99 New York Knicks 85,"
     "Indiana Pacers 98 Charlotte Hornets 86,Dallas Mavericks 87 Phoenix Suns 99,Atlanta Hawks 81 Memphis Grizzlies 82,"
     "Miami Heat 110 Washington Wizards 105,Detroit Pistons 94 Charlotte Hornets 99,Orlando Magic 110 New Orleans Pelicans 107,"
     "Los Angeles Clippers 130 Golden State Warriors 95,Utah Jazz 102 Oklahoma City Thunder 113,San Antonio Spurs 84 Phoenix Suns 104,"
     "Chicago Bulls 103 Indiana Pacers 94,Milwaukee Bucks 106 Minnesota Timberwolves 88,Los Angeles Lakers 104 Portland Trail Blazers 102,"
     "Houston Rockets 120 New Orleans Pelicans 100,Boston Celtics 111 Brooklyn Nets 105,Charlotte Hornets 94 Chicago Bulls 86,"
     "Cleveland Cavaliers 103 Dallas Mavericks 97")

teams = ("Los Angeles Clippers,Dallas Mavericks,New York Knicks,NYK,Atlanta Hawks,Indiana Pacers,Memphis Grizzlies,"
         "Los Angeles Lakers,Minnesota Timberwolves,Phoenix Suns,Portland Trail Blazers,New Orleans Pelicans,"
         "Sacramento Kings,Los Angeles Clippers,Houston Rockets,Denver Nuggets,Cleveland Cavaliers,Milwaukee Bucks,"
         "Oklahoma City Thunder, San Antonio Spurs,Boston Celtics,Philadelphia 76ers,Brooklyn Nets,Chicago Bulls,"
         "Detroit Pistons,Utah Jazz,Miami Heat,Charlotte Hornets,Toronto Raptors,Orlando Magic,Washington Wizards,"
         "Golden State Warriors,Dallas Maver")


Input: nba_cup(r, "Boston Celtics") => Output: "Boston Celtics:W=4;D=0;L=0;Scored=403;Conceded=350;Points=12"

Input: nba_cup(r, "Boston Celt") => Output: "Boston Celt:This team didn't play!"
```

#

<br />

# Challenge 109 Address Book by State

My solution -> *[109_address_book_by_state](109_address_book_by_state.py)*

## **_Task condition:_**

Given a string with friends to visit in different states:

```
ad3 = """John Daggett, 341 King Road, Plymouth MA
Alice Ford, 22 East Broadway, Richmond VA
Sal Carpenter, 73 6th Street, Boston MA"""
```

we want to produce a result that sorts the names by state and lists the name of the state followed by the name of each person residing in that state (people's names sorted). When the result is printed we get:

```
Massachusetts
.....^John Daggett 341 King Road Plymouth Massachusetts
.....^Sal Carpenter 73 6th Street Boston Massachusetts
^Virginia
.....^Alice Ford 22 East Broadway Richmond Virginia
```

Spaces not being always well seen, in the above result `^` means a white space.

The resulting string (when not printed) will be:

```
"Massachusetts\r\n..... John Daggett 341 King Road Plymouth Massachusetts\r\n..... Sal Carpenter 73 6th Street Boston Massachusetts\r\n Virginia\r\n..... Alice Ford 22 East Broadway Richmond Virginia"
```

the separator is `\r\n`.

#### States

For the lazy ones:

```
"AZ": "Arizona",
"CA": "California",
"ID": "Idaho",
"IN": "Indiana",
"MA": "Massachusetts",
"OK": "Oklahoma",
"PA": "Pennsylvania",
"VA": "Virginia"
```

### **_Examples_**

```
case0 = """John Daggett, 341 King Road, Plymouth MA
Alice Ford, 22 East Broadway, Richmond VA
Sal Carpenter, 73 6th Street, Boston MA"""

case1 = """John Daggett, 341 King Road, Plymouth MA
Alice Ford, 22 East Broadway, Richmond VA
Orville Thomas, 11345 Oak Bridge Road, Tulsa OK
Terry Kalkas, 402 Lans Road, Beaver Falls PA
Eric Adams, 20 Post Road, Sudbury MA
Hubert Sims, 328A Brook Road, Roanoke MA
Amy Wilde, 334 Bayshore Pkwy, Mountain View CA
Sal Carpenter, 73 6th Street, Boston MA"""


Input: by_state(case0) => Output: "Massachusetts\r\n..... John Daggett 341 King Road Plymouth Massachusetts\r\n..... Sal Carpenter 73 6th Street Boston Massachusetts\r\n Virginia\r\n..... Alice Ford 22 East Broadway Richmond Virginia"

Input: by_state(case1) => Output: "California\r\n..... Amy Wilde 334 Bayshore Pkwy Mountain View California\r\n Massachusetts\r\n..... Eric Adams 20 Post Road Sudbury Massachusetts\r\n..... Hubert Sims 328A Brook Road Roanoke Massachusetts\r\n..... John Daggett 341 King Road Plymouth Massachusetts\r\n..... Sal Carpenter 73 6th Street Boston Massachusetts\r\n Oklahoma\r\n..... Orville Thomas 11345 Oak Bridge Road Tulsa Oklahoma\r\n Pennsylvania\r\n..... Terry Kalkas 402 Lans Road Beaver Falls Pennsylvania\r\n Virginia\r\n..... Alice Ford 22 East Broadway Richmond Virginia"
```

**_NOTES:_**

- There can be a blank last line in the given string of addresses.
- The tests only contains CA, MA, OK, PA, VA, AZ, ID, IN for states.

#

<br />

# Challenge 110 Non-even substrings

My solution -> *[110_non_even_substrings](110_non_even_substrings.py)*

## **_Task condition:_**

Given a string of integers, return the number of odd-numbered substrings that can be formed.

For example, in the case of `"1341"`, they are `1, 1, 3, 13, 41, 341, 1341`, a total of `7` => `numbers solve("1341") = 7`.

### **_Examples_**

```
Input: solve("1347") => Output: 7

Input: solve("1357") => Output: 10

Input: solve("13471") => Output: 12

Input: solve("134721") => Output: 13

Input: solve("1347231") => Output: 20

Input: solve("13472315") => Output: 28
```

#

<br />

# Challenge 111 Sort Strings by Most Contiguous Vowels

My solution -> *[111_sort_strings_by_most_contiguous_vowels](111_sort_strings_by_most_contiguous_vowels.py)*

## **_Task condition:_**

The goal is to write a function that will receive an array of strings as its single argument, then the strings are each processed and sorted (in desending order) based on the length of the single longest sub-string of contiguous vowels (`aeiouAEIOU`) that may be contained within the string. The strings may contain letters, numbers, special characters, uppercase, lowercase, whitespace, and there may be (often will be) multiple sub-strings of contiguous vowels. We are only interested in the single longest sub-string of vowels within each string, in the input array.

```
str1 = "what a beautiful day today"
str2 = "it's okay, but very breezy"
```

When the strings are sorted, `str1` will be first as its longest sub-string of contiguous vowels `"eau"` is of length `3`, while `str2` has as its longest sub-string of contiguous vowels `"ee"`, which is of length `2`.

If two or more strings in the array have maximum sub-strings of the same length, then the strings should remain in the order in which they were found in the orginal array.

### **_Examples_**

```
Input: sort_strings_by_vowels(["aa","eee","oo","iiii"]) => Output: ["iiii","eee","aa","oo"]

Input: sort_strings_by_vowels(["a","e","ii","ooo","u"]) => Output: ["ooo","ii","a","e","u"]

Input: sort_strings_by_vowels(["ioue","ee","uoiea"]) => Output: ["uoiea", "ioue","ee"]

Input: sort_strings_by_vowels(["high","day","boot"]) => Output: ["boot","high","day"]

Input: sort_strings_by_vowels(["none","uuu","Yuuuge!!"]) => Output: ["uuu","Yuuuge!!","none"]

Input: sort_strings_by_vowels(["AIBRH","","YOUNG","GREEEN"]) => Output: ["GREEEN","AIBRH","YOUNG",""]

Input: sort_strings_by_vowels(["jyn","joan","jimmy","joey"]) => Output: ["joan","joey","jimmy","jyn"]

Input: sort_strings_by_vowels(["uijijeoj","lkjlkjww2","iiutrqy"]) => Output: ["iiutrqy","uijijeoj","lkjlkjww2"]

Input: sort_strings_by_vowels(["how about now","a beautiful trio of"]) => Output: ["a beautiful trio of","how about now"]

Input: sort_strings_by_vowels(["every","bataux","is","waaaay","loose"]) => Output: ["waaaay","bataux","loose","every","is"]
```

#

<br />

# Challenge 112 Three added Characters

My solution -> *[112_three_added_characters](112_three_added_characters.py)*

## **_Task condition:_**

Given two strings, the first being a random string and the second being the same as the first, but with three added characters somewhere in the string (`three same characters`).

Write a function that returns the added character.

You can assume that `string2` will aways be larger than `string1`, and there will always be `three` added characters in `string2`.

```
string1 = "hello"
string2 = "aaahello"
=> "a"

string1 = "abcde"
string2 = "2db2a2ec"
=> "2"

string1 = "aabbcc"
string2 = "aacccbbcc"
=> "c"
```

### **_Examples_**

```
Input: added_char("hello", "checlclo") => Output: "c"

Input: added_char("aabbcc", "aacccbbcc") => Output: "c"

Input: added_char("abcde", "2db2a2ec") => Output: "2"
```

#

<br />

# Challenge 113 Arrh, grabscrab!

My solution -> *[113_arrh_grabscrab](113_arrh_grabscrab.py)*

## **_Task condition:_**

Pirates have notorious difficulty with enunciating. They tend to blur all the letters together and scream at people.

At long last, we need a way to unscramble what these pirates are saying.

Write a function that will accept a jumble of letters as well as a dictionary, and output a list of words that the pirate might have meant.

For example:

```
grabscrab( "ortsp", ["sport", "parrot", "ports", "matey"] )
```

Should return `["sport", "ports"]`.

Return matches in the same order as in the dictionary. Return an empty array if there are no matches.

### **_Examples_**

```
Input: grabscrab("trisf", ["first"]) => Output: ["first"]

Input: grabscrab("oob", ["bob", "baobab"]) => Output: []

Input: grabscrab("ainstuomn", ["mountains", "hills", "mesa"]) => Output: ["mountains"]

Input: grabscrab("oolp", ["donkey", "pool", "horse", "loop"]) => Output: ["pool", "loop"]

Input: grabscrab("ortsp", ["sport", "parrot", "ports", "matey"]) => Output: ["sport", "ports"]

Input: grabscrab("ourf", ["one", "two", "three"]) => Output: []

Input: grabscrab("racer", ["crazer", "carer", "racar", "caers", "racer"]) => Output: ["carer", "racer"]

Input: grabscrab("abba", ["aabb", "abcd", "bbaa", "abbb", "aaab"]) => Output: ["aabb", "bbaa"]

Input: grabscrab("otni", ["child", "first", "not", "into", "toni", "thing"]) => Output: ["into", "toni"]
```

#

<br />

# Challenge 114 Adding ordinal indicator suffixes to numbers

My solution -> *[114_adding_ordinal_indicator_suffixes_to_numbers](114_adding_ordinal_indicator_suffixes_to_numbers.py)*

## **_Task condition:_**

Complete the function which should take a number and return it as a string with the correct ordinal indicator suffix (in English). That is:

- `1 ==> "1st"`
- `2 ==> "2nd"`
- `3 ==> "3rd"`
- `4 ==> "4th"`
- `... and so on`

You may assume that the function will always be passed a non-negative integer. If the function is given `0` as an argument, it should return `"0"` (as a string).

To help you get started, here is an excerpt from Wikipedia's page on **[Ordinal Indicators](https://en.wikipedia.org/wiki/Ordinal_indicator#English)**:

- `st` is used with numbers ending in 1 (e.g. 1st, pronounced first)
- `nd` is used with numbers ending in 2 (e.g. 92nd, pronounced ninety-second)
- `rd` is used with numbers ending in 3 (e.g. 33rd, pronounced thirty-third)
- As an exception to the above rules, all the "teen" numbers ending with 11, 12 or 13 use -th (e.g. 11th, pronounced eleventh, 112th, pronounced one hundred [and] twelfth)
- `th` is used for all other numbers (e.g. 9th, pronounced ninth).

### **_Examples_**

```
Input: number_to_ordinal(1) => Output: "1st"

Input: number_to_ordinal(2) => Output: "2nd"

Input: number_to_ordinal(3) => Output: "3rd"

Input: number_to_ordinal(4) => Output: "4th"
```

#

<br />

# Challenge 115 Command line parameters

My solution -> *[115_command_line_parameters](115_command_line_parameters.py)*

## **_Task condition:_**

Given an array of arguments, representing system call arguments keys and values, join it into a single, space-delimited string. You don't need to care about the application name -- your task is only about parameters.

Each element of the given array can be:

- a single string,
- a single string array,
- an array of two strings

In the last case (array of two strings) the first string should have a `"--"` prefix if it is more than one character long; or a `"-"` prefix otherwise; e.g.:

- `["foo", "bar"]` becomes `"--foo bar"`
- `["f", "bar"]` becomes `"-f bar"`

You may assume that all strings are non-empty and have no spaces.

```
["foo", "bar"]                    #  "foo bar"
[["foo", "bar"]]                  #  "--foo bar"
[["f", "bar"]]                    #  "-f bar"
[["foo", "bar"], "baz"]           #  "--foo bar baz"
[["foo"], ["bar", "baz"], "qux"]  #  "foo --bar baz qux"
```

### **_Examples_**

```
Input: args_to_string(["foo"]) => Output: "foo"

Input: args_to_string(["f"]) => Output: "f"

Input: args_to_string([["f"]]) => Output: "f"

Input: args_to_string([["foo", "bar"]]) => Output: "--foo bar"

Input: args_to_string([["f", "bar"]]) => Output: "-f bar"

Input: args_to_string([["foo", "bar"], "baz"]) => Output: "--foo bar baz"

Input: args_to_string([["foo", "bar"], ["baz", "qux"]]) => Output: "--foo bar --baz qux"
```

#

<br />

# Challenge 116 Vowel Shifting

My solution -> *[116_vowel_shifting](116_vowel_shifting.py)*

## **_Task condition:_**

You get a `text` and have to shift the vowels by `n` positions to the right. (Negative value for `n` should shift to the left.)

`Position` means the vowel's position if taken as one item in a list of all vowels within the string.

A shift by `1` would mean, that every vowel shifts to the place of the next vowel.

Shifting over the edges of the text should continue at the other edge.

Vowels are `"aeiou"` / `"AEIOU"`.

If text is null or empty, then simply return back the original text.

```
text = "This is a test!"
n = 1
output = "Thes is i tast!"

text = "This is a test!"
n = 3
output = "This as e tist!"
```

### **_Examples_**

```
Input: vowel_shift(None, 0) => Output: None

Input: vowel_shift("", 0) => Output: ""

Input: vowel_shift("This is a test!", 0) => Output: "This is a test!"

Input: vowel_shift("This is a test!", 1) => Output: "Thes is i tast!"

Input: vowel_shift("This is a test!", 3) => Output: "This as e tist!"

Input: vowel_shift("This is a test!", 4) => Output: "This is a test!"

Input: vowel_shift("This is a test!", -1) => Output: "This as e tist!"

Input: vowel_shift("This is a test!", -5) => Output: "This as e tist!"

Input: vowel_shift("Brrrr", 99) => Output: "Brrrr"

Input: vowel_shift("AEIOUaeiou", 1) => Output: "uAEIOUaeio"
```

#

<br />

# Challenge 117 Shortest Distance to a Character

My solution -> *[117_shortest_distance_to_a_character](117_shortest_distance_to_a_character.py)*

## **_Task condition:_**

Given a string `s` and a character `c`, return an array of integers representing the shortest distance from the current character in `s` to `c`.

```
s = "lovecodewars"
c = "e"
result = [3, 2, 1, 0, 1, 2, 1, 0, 1, 2, 3, 4]

s = "aaaabbbb"
c = "b"
result = [4, 3, 2, 1, 0, 0, 0, 0]

s = ""
c = "b"
result = []

s = "abcde"
c = ""
result = []
```

### **_Examples_**

```
Input: shortest_to_char("lovecodewars", "e") => Output: [3, 2, 1, 0, 1, 2, 1, 0, 1, 2, 3, 4]

Input: shortest_to_char("aaaaa", "a") => Output: [0, 0, 0, 0, 0]

Input: shortest_to_char("aabbaabb", "a") => Output: [0, 0, 1, 1, 0, 0, 1, 2]

Input: shortest_to_char("aaaabbbb", "b") => Output: [4, 3, 2, 1, 0, 0, 0, 0]

Input: shortest_to_char("aaaaa", "b") => Output: []

Input: shortest_to_char("lovecoding", "") => Output: []

Input: shortest_to_char("", "") => Output: []
```

**_NOTES:_**

- All letters will be lowercase.
- If the string is empty, return an empty array.
- If the character is not present, return an empty array.

#

<br />

# Challenge 118 Missing Alphabet

My solution -> *[118_missing_alphabet](118_missing_alphabet.py)*

## **_Task condition:_**

You have to create a function, named `insert_missing_letters(st)`, that takes in a string `st` and outputs the same string processed in a particular way.

The function should insert only after the first occurrence of each character of the input string, all the alphabet letters that:

- are NOT in the original string
- come after the letter of the string you are processing

Each added letter should be in `uppercase`, the letters of the original string will always be in `lowercase`.

```
input: "holly"

missing letters: "a,b,c,d,e,f,g,i,j,k,m,n,p,q,r,s,t,u,v,w,x,z"

output: "hIJKMNPQRSTUVWXZoPQRSTUVWXZlMNPQRSTUVWXZlyZ"
```

You don't need to validate input, the input string will always contain a certain amount of lowercase letters (min 1 / max 50).

### **_Examples_**

```
Input: insert_missing_letters("hello") => Output: "hIJKMNPQRSTUVWXYZeFGIJKMNPQRSTUVWXYZlMNPQRSTUVWXYZloPQRSTUVWXYZ"

Input: insert_missing_letters("abcdefghijklmnopqrstuvwxyz") => Output: "abcdefghijklmnopqrstuvwxyz"

Input: insert_missing_letters("hellllllllllllooooo") => Output: "hIJKMNPQRSTUVWXYZeFGIJKMNPQRSTUVWXYZlMNPQRSTUVWXYZllllllllllloPQRSTUVWXYZoooo"

Input: insert_missing_letters("pixxa") => Output: "pQRSTUVWYZiJKLMNOQRSTUVWYZxYZxaBCDEFGHJKLMNOQRSTUVWYZ"

Input: insert_missing_letters("xpixax") => Output: "xYZpQRSTUVWYZiJKLMNOQRSTUVWYZxaBCDEFGHJKLMNOQRSTUVWYZx"

Input: insert_missing_letters("z") => Output: "z"
```

#

<br />

# Challenge 119 Word Challenges at School

My solution -> *[119_word_challenges_at_school](119_word_challenges_at_school.py)*

## **_Task condition:_**

The principal of a school likes to put challenges to the students related with finding words of certain features. One day she said: `"Dear students, the challenge for today is to find a word that has only one vowel and seven consonants but cannot have the letters "y" and "m". I'll give a special award for the first student that finds it."` One of the students used his dictionary and spent all the night without sleeping, trying in vain to find the word. The next day, the word had not been found yet. This student observed that the principal has a pattern in the features for the wanted words:

- The word should have `n` vowels, may be repeated, for example: in `"engineering", n = 5`.
- The word should have `m` consonants, may be repeated also: in `"engineering", m = 6`.
- The word should not have some forbidden letters (in an array), `forbid_letters`.
- Vowels are `a`, `e`, `i`, `o`, and `u`.

You will be provided with a list of words, `WORD_LIST`, and you have to create the function, `wanted_words()`, that receives the three arguments in the order given above, `wanted_words(n, m, forbid_list)` and output an array with the word or an array, having the words in the order given in the pre-loaded list, in the case of two or more words were found.

```
wanted_words(1, 7, ["m", "y"]) == ["strength"]
wanted_words(3, 7, ["m", "y"]) == ['afterwards', 'background', 'photograph', 'successful', 'understand']
```

For cases where no words are found the function will output an empty array.

```
wanted_words(3, 7, ["a", "s" , "m", "y"]) == []
```

Help our student to win this and the next challenges of the school. He needs to sure about a suspect that he has. That many times there are no solutions for what the principal is asking for. `All words have its letters in lowercase format`. Enjoy it!

### **_Examples_**

```
Input: wanted_words(1, 7, ["m", "y"]) => Output: ["strength"]

Input: wanted_words(3, 7, ["m", "y"]) => Output: ["afterwards", "background", "photograph", "successful", "understand"]

Input: wanted_words(3, 7, ["a", "s" , "m", "y"]) => Output: []
```

#

<br />

# Challenge 120 One down

My solution -> *[120_one_down](120_one_down.py)*

## **_Task condition:_**

A very passive-aggressive co-worker of yours was just fired. While he was gathering his things, he quickly inserted a bug into your system which renamed everything to what looks like jibberish. He left two notes on his desk, one reads: `"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"` while the other reads: `"Uif usjdl up uijt lbub jt tjnqmf kvtu sfqmbdf fwfsz mfuufs xjui uif mfuufs uibu dpnft cfgpsf ju"`.

Rather than spending hours trying to find the bug itself, you decide to try and decode it.

In case the input is not a string, your function must return `"Input is not a string"`. Your function must be able to handle capital and lower case letters. You will not need to worry about punctuation.

### **_Examples_**

```
Input: one_down("Ifmmp") => Output: "Hello"

Input: one_down("Uif usjdl up uijt lbub jt tjnqmf") => Output: "The trick to this kata is simple"

Input: one_down(45) => Output: "Input is not a string"

Input: one_down("XiBu BcPvU dSbAz UfYu") => Output: "WhAt AbOuT cRaZy TeXt"

Input: one_down(["Hello there", "World"]) => Output: "Input is not a string"

Input: one_down("BMM DBQT NBZCF") => Output: "ALL CAPS MAYBE"

Input: one_down("qVAamFt BsF gVo") => Output: "pUZzlEs ArE fUn"

Input: one_down("CodeWars RockZ") => Output: "BncdVzqr QnbjY"

Input: one_down("") => Output: ""

Input: one_down("J ipqf zpv bsf ibwjoh b ojdf ebz") => Output: "I hope you are having a nice day"
```

#

<br />

# Challenge 121 Framed Reflection

My solution -> *[121_framed_reflection](121_framed_reflection.py)*

## **_Task condition:_**

You are given a message (`text`) that you choose to read in a mirror (`weirdo`). Return what you would see, complete with the mirror frame. Example:

`"Hello World"`

would give:

```
*********
* olleH *
* dlroW *
*********
```

Words in your solution should be left-aligned.

### **_Examples_**

```
Input: mirror("Hello World") => Output: "*********\n* olleH *\n* dlroW *\n*********"

Input: mirror("Codewars") => Output: "************\n* srawedoC *\n************"

Input: mirror("emosewA !ataK") => Output: "***********\n* Awesome *\n* Kata!   *\n***********"
```

#

<br />

# Challenge 122 Custom Christmas Tree

My solution -> *[122_custom_christmas_tree](122_custom_christmas_tree.py)*

## **_Task condition:_**

Christmas is coming, and your task is to build a custom Christmas tree with the specified characters and the specified height.

#### Inputs:

- `chars`: the specified characters.
- `n`: the specified height. A positive integer greater than `2`.

#### Output:

- A multiline string. Each line is separated by `\n`. A tree contains two parts: leaves and trunks.

The leaves should be `n` rows. The first row fill in `1 char`, the second row fill in `3 chars`, and so on. A `single space` will be added between two adjust chars, and some of the `necessary spaces` will be added to the `left side`, to keep the shape of the tree. No space need to be added to the right side.

The trunk should be at least `1` unit height, it depends on the value of the `n`. The minimum value of `n` is `3`, and the height of the tree trunk is `1` unit height. If `n` increased by `3`, and the tree trunk increased by `1` unit. For example, when `n is 3,4 or 5`, trunk should be `1` row; when `n is 6,7 or 8`, trunk should be `2` row; and so on.

Still not understand the task? Look at the following example ;-)

For `chars = "*@o" and n = 3`, the output should be:

```
  *
 @ o
* @ o
  |
```

For `chars = "*@o" and n = 6`, the output should be:

```
     *
    @ o
   * @ o
  * @ o *
 @ o * @ o
* @ o * @ o
     |
     |
```

For `chars = "1234" and n = 6`, the output should be:

```
     1
    2 3
   4 1 2
  3 4 1 2
 3 4 1 2 3
4 1 2 3 4 1
     |
     |
```

For `chars = "123456789" and n = 3`, the output should be:

```
  1
 2 3
4 5 6
  |
```

### **_Examples_**

```
Input: custom_christmas_tree("*@o",3)
Output: 
"""  *
 @ o
* @ o
  |"""

Input: custom_christmas_tree("*@o",6)
Output:
"""     *
    @ o
   * @ o
  * @ o *
 @ o * @ o
* @ o * @ o
     |
     |"""

Input: custom_christmas_tree("1234",6)
Output:
"""     1
    2 3
   4 1 2
  3 4 1 2
 3 4 1 2 3
4 1 2 3 4 1
     |
     |"""

Input: custom_christmas_tree("123456789",3)
Output:
"""  1
 2 3
4 5 6
  |"""
```

#

<br />

# Challenge 123 Grill it!

My solution -> *[123_grill_it](123_grill_it.py)*

## **_Task condition:_**

A grille cipher was a technique for encrypting a plaintext by writing it onto a sheet of paper through a pierced sheet (of paper or cardboard or similar). The earliest known description is due to the polymath Girolamo Cardano in 1550. His proposal was for a rectangular stencil allowing single letters, syllables, or words to be written, then later read, through its various apertures. The written fragments of the plaintext could be further disguised by filling the gaps between the fragments with anodyne words or letters. This variant is also an example of steganography, as are many of the grille ciphers. [Wikipedia Link](https://en.wikipedia.org/wiki/Grille_(cryptography))

|   |   |   |   |   |   |
|---|---|---|---|---|---|
| B | 1 | H | J | T | K |
| D | P | A | Q | U | 2 |
| N | 3 | U | N | 9 | G |
| F | E | O | I | I | 8 |
| V | E | A | O | 7 | T |
| O | M | R | 6 | S | L |

|   |   |   |   |   |   |
|---|---|---|---|---|---|
|   |   |   |   | T |   |
|   |   | A |   |   |   |
| N |   |   |   |   | G |
|   |   |   | I |   |   |
|   | E |   |   |   |   |
|   |   | R |   | S |   |

Write a function that accepts two inputs: `message` and `code` and returns hidden message decrypted from `message` using the `code`.
The `code` is a nonnegative integer and it decrypts in binary the `message`.

```
message : abcdef
code    : 000101
----------------
result  : df
```

### **_Examples_**

```
Input: grille("abcdef", 5) => Output: "df"

Input: grille("", 5) => Output: ""

Input: grille("abcd", 1) => Output: "d"

Input: grille("0abc", 2) => Output: "b"

Input: grille("ab", 255) => Output: "ab"

Input: grille("ab", 256) => Output: ""

Input: grille("abcde", 32) => Output: ""

Input: grille("tcddoadepwweasresd", 77098) => Output: "codewars"
```

#

<br />

# Challenge 124 Keyword Cipher

My solution -> *[124_keyword_cipher](124_keyword_cipher.py)*

## **_Task condition:_**

Third day at your new cryptoanalyst job and you come across your toughest assignment yet. Your job is to implement a simple keyword cipher. A keyword cipher is a type of monoalphabetic substitution where two parameters are provided as such (string, keyword). The string is encrypted by taking the keyword, dropping any letters that appear more than once. The rest of the letters of the alphabet that aren't used are then appended to the end of the keyword.

For example, if your string was `"hello"` and your keyword was `"wednesday"`, your encryption key would be `"wednsaybcfghijklmopqrtuvxz"`.

To encrypt `"hello"` you'd substitute as follows:

```
              abcdefghijklmnopqrstuvwxyz
  hello ==>   |||||||||||||||||||||||||| ==> bshhk
              wednsaybcfghijklmopqrtuvxz
```

`"hello"` encrypts into `"bshhk"` with the keyword `"wednesday"`.

- If there are uppercase letters in the `string`, convert them to lowercase before encrypting them.
- If there are non-alphabetic characters in the `string`, leave them as-is in the result.
- The `keyword` will entirely consist of lowercase letters.

### **_Examples_**

```
Input: keyword_cipher("Welcome home", "secret") => Output: "wticljt dljt"

Input: keyword_cipher("hello", "wednesday") => Output: "bshhk"

Input: keyword_cipher("HELLO", "wednesday") => Output: "bshhk"

Input: keyword_cipher("HeLlO", "wednesday") => Output: "bshhk"

Input: keyword_cipher("WELCOME HOME", "gridlocked") => Output: "wlfimhl kmhl"

Input: keyword_cipher("alpha bravo charlie", "delta") => Output: "djofd eqdvn lfdqjga"

Input: keyword_cipher("Home Base", "seven") => Output: "dlja esqa"

Input: keyword_cipher("basecamp", "covert") => Output: "ocprvcil"

Input: keyword_cipher("one two three", "rails") => Output: "mks twm tdpss"

Input: keyword_cipher("Test", "unbuntu") => Output: "raqr"
```

#

<br />

# Challenge 125 ASCII hex converter

My solution -> *[125_ascii_hex_converter](125_ascii_hex_converter.py)*

## **_Task condition:_**

Write a pair of functions that convert from `ASCII` to `hexadecimal` and the other way around.

To make the conversion well defined, each ASCII character is represented by exactly two hex digits, left-padding with a 0 if needed.

The conversion from ascii to hex should produce lowercase strings (i.e. `f6` instead of `F6`).

```
ascii to hex: "Look mom, no hands" => "4c6f6f6b206d6f6d2c206e6f2068616e6473"

hex to ascii: "4c6f6f6b206d6f6d2c206e6f2068616e6473" => "Look mom, no hands"
```

### **_Examples_**

```
Input: Converter.to_hex("Look mom, no hands") => Output: "4c6f6f6b206d6f6d2c206e6f2068616e6473"

Input: Converter.to_ascii("4c6f6f6b206d6f6d2c206e6f2068616e6473") => Output: "Look mom, no hands"

Input: Converter.to_hex(Converter.to_ascii("4c6f6f6b206d6f6d2c206e6f2068616e6473")) => Output: "4c6f6f6b206d6f6d2c206e6f2068616e6473"

Input: Converter.to_ascii(Converter.to_hex("Look mom, no hands")) => Output: "Look mom, no hands"
```

#

<br />

# Challenge 126 Pine's Deaf Grandma

My solution -> *[126_pines_deaf_grandma](126_pines_deaf_grandma.py)*

## **_Task condition:_**

Pine's grandma is hearing impaired: whatever you say to her, she responds with `"HUH?! SPEAK UP, SONNY!"`, unless you shout it (type in all capitals).

If you shout, she can hear you (or at least she thinks so) and yells back, `"NO, NOT SINCE 1938!"` You can't stop talking to grandma until you shout `"BYE"`.

When you shout `"BYE"`, grandma shouts back `"OK, BYE!"` and end the conversation.

- Your input is an array with a list of strings with all the words/sentences you say in order
- You can expect there is aways a `"BYE"`, although it is not necessarily the last word in the list
- Your output is an array with a list of strings and every sentence Pine's grandma replies
- Words/sentences are always a string

```
["hi grandma", "WHAT", "bye", "BYE"]  -->
["HUH?! SPEAK UP, SONNY!", "NO, NOT SINCE 1938!", "HUH?! SPEAK UP, SONNY!", "OK, BYE!"]
```

### **_Examples_**

```
Input: deaf_grandma(["hi grandma", "WHAT", "bye", "BYE"]) => Output: ["HUH?! SPEAK UP, SONNY!", "NO, NOT SINCE 1938!", "HUH?! SPEAK UP, SONNY!", "OK, BYE!"]

Input: deaf_grandma(["BYE"]) => Output: ["OK, BYE!"]

Input: deaf_grandma(["HELLO", "OK, BYE", "BYE"]) => Output: ["NO, NOT SINCE 1938!", "NO, NOT SINCE 1938!", "OK, BYE!"]

Input: deaf_grandma(["good morning", "NICE TO SEE YOU", "BYE", "oh, I forgot", "nevermind", "see you"]) => Output: ["HUH?! SPEAK UP, SONNY!", "NO, NOT SINCE 1938!", "OK, BYE!"]

Input: deaf_grandma(["Bye?", "BYE!", "BYE.", "BYE"]) => Output: ["HUH?! SPEAK UP, SONNY!", "NO, NOT SINCE 1938!", "NO, NOT SINCE 1938!", "OK, BYE!"]

Input: deaf_grandma(["BYE8", "1 Ok, Bye!", "BYE"]) => Output: ["NO, NOT SINCE 1938!", "HUH?! SPEAK UP, SONNY!", "OK, BYE!"]
```

#

<br />

# Challenge 127 Rectangle letter juggling

My solution -> *[127_rectangle_letter_juggling](127_rectangle_letter_juggling.py)*

## **_Task condition:_**

Given a string, output the encoded version of that string.

#### Input:

```
'When nobody is around, the trees gossip about the people who have walked under them.'
```

First, the input is normalized; Any character other than alphabetic characters should be removed from the text and the message is converted into lowercase. No digits will be passed as input. Only ASCII English letters (upper and lower case) and ASCII symbols will be in the string:

```
!"#$%&'()*+, -./:;<=>?@[\]^_`{|}~
```

#### The input is normalized into:

```
'whennobodyisaroundthetreesgossipaboutthepeoplewhohavewalkedunderthem'
```

The text is then organized into a rectangle of size `(a * b)` such that `b >= a` and `b - a <= 1`. The last row, if incomplete, should be padded with spaces. Since the length of the normalized text is `68`, we use an `8 * 9` rectangle giving:

```
'whennobod'
'yisaround'
'thetreesg'
'ossipabou'
'tthepeopl'
'ewhohavew'
'alkedunde'
'rthem    '
```

The final message is obtained by reading the rectangle down each column from left to right, and separated into `b` chunks of length `a`, separated by spaces. _No characters other than lowercase English alphabets and spaces are to be used in the output_.

#### Output:

```
'wytotear hihstwlt eseshhkh natieoee nrrpphdm ooeaeau  buebovn  onsoped  ddgulwe ' 
```

### **_Examples_**

```
Input: cipher_text("When nobody is around, the trees gossip about the people who have walked under them.") => Output: "wytotear hihstwlt eseshhkh natieoee nrrpphdm ooeaeau  buebovn  onsoped  ddgulwe "

Input: cipher_text("I want a giraffe, but I\"m a turtle eating waffles.") => Output: "iiuril wrttne aailgs nfmew  tfaea  aetaf  gbutf "

Input: cipher_text("Dolores wouldn\"t have eaten the meal if she had known what it actually was.") => Output: "dovhsoty oueehwaw llemenca odaehwts rntaahu  eteldaa  shniktl  watfnil "

Input: cipher_text("She says she has the ability to hear the soundtrack of your life.") => Output: "shaoscl hebhoki ehieuof salanfe asirdy  ytttto  shyhru  setear "

Input: cipher_text("I\"ve always wanted to go to Tajikistan, but my cat would miss me.") => Output: "isoiuom vwgktue eaoiml  antsyd  ltotcm  wetaai  adants  ytjbws "

Input: cipher_text("###") => Output: ""
```

#

<br />

# Challenge 128 Parity bit - Error detecting code

My solution -> *[128_parity_bit_error_detecting_code](128_parity_bit_error_detecting_code.py)*

## **_Task condition:_**

In telecomunications we use information coding to detect and prevent errors while sending data.

A parity bit is a bit added to a string of binary code that indicates whether the number of 1-bits in the string is even or odd. Parity bits are used as the simplest form of error detecting code, and can detect a 1 bit error.

In this case we are using even parity: the parity bit is set to `0` if the number of `1`-bits is even, and is set to `1` if odd.

We are using them for the transfer of ASCII characters in binary (7-bit strings): the parity is added to the right end of the 7-bit string, forming the 8th bit (least-significant bit).

You are to test for 1-bit errors and return a new string consisting of all of the correct ASCII caracters in 7 bit format (removing the parity bit), or `"error"` in place of ASCII characters in which errors were detected.

For more information on parity bits: [Wikipedia](https://en.wikipedia.org/wiki/Parity_bit)

Correct 7 bit string with an even parity bit as the 8th bit:

```
"01011001" <-- The "1" on the right is the parity bit.
```

In this example, there are three 1-bits. Three is an odd number, and the parity bit is set to `1`. No errors are detected, so return `"0101100"` (7 bits).

Example of a string of ASCII characters:

```
"01011001 01101110 01100000 01010110 10001111 01100011"
```

This should return:

```
"0101100 error 0110000 0101011 error 0110001"
```

### **_Examples_**

```
Input: parity_bit("01011001") => Output: "0101100"

Input: parity_bit("01101110 01100000") => Output: "error 0110000"

Input: parity_bit("10100011 00111001 11001100") => Output: "1010001 0011100 1100110"
```

#

<br />

# Challenge 129 Count words

My solution -> *[129_count_words](129_count_words.py)*

## **_Task condition:_**

Kate likes to count words in text blocks. By words she means continuous sequences of English alphabetic characters (from `a to z`). Here are examples:

```
Hello there, little user5453 374 ())$. I'd been using my sphere as a stool. Slow-moving target 839342 was hit by OMGd-63 or K4mp. 
```

contains "words" 

```
['Hello', 'there', 'little', 'user', 'I', 'd', 'been', 'using', 'my','sphere', 'as', 'a', 'stool', 'Slow', 'moving', 'target', 'was', 'hit', 'by', 'OMGd', 'or', 'K', 'mp']
```

Kate doesn't like some of words and doesn't count them. Words to be excluded are `"a", "the", "on", "at", "of", "upon", "in" and "as"`, case-insensitive.

Today Kate's too lazy and have decided to teach her computer to count "words" for her.

```
Input: "Hello there, little user5453 374 ())$." => Output: 4
```

### **_Examples_**

```
Input: word_count("hello there") => Output: 2

Input: word_count("hello there and a hi") => Output: 4

Input: word_count("I'd like to say goodbye") => Output: 6

Input: word_count("Slow-moving user6463 has been here") => Output: 6

Input: word_count("%^&abc!@# wer45tre") => Output: 3

Input: word_count("abc123abc123abc") => Output: 3

Input: word_count("Really2374239847 long ^&#$&(*@# sequence") => Output: 3

long_text = "I'd been using my sphere as a stool. I traced counterclockwise circles on it with my fingertips and it shrank until I could palm it. My bolt had shifted while I'd been sitting. I pulled it up and yanked the pleats straight as I careered around tables, chairs, globes, and slow-moving fraas. I passed under a stone arch into the Scriptorium. The place smelled richly of ink. Maybe it was because an ancient fraa and his two fids were copying out books there. But I wondered how long it would take to stop smelling that way if no one ever used it at all; a lot of ink had been spent there, and the wet smell of it must be deep into everything."

Input: word_count(long_text) => Output: 112
```

#

<br />

# Challenge 130 Sum of many ints

My solution -> *[130_sum_of_many_ints](130_sum_of_many_ints.py)*

## **_Task condition:_**

Write this function:

$$f(n, m) = \sum_{i=1}^{n} i \% m$$

`for i from 1 to n, do i % m and return the sum`

```
f(n = 10, m = 5) // returns 20 (1 + 2 + 3 + 4 + 0 + 1 + 2 + 3 + 4 + 0)
```

**You'll need to get a little clever with performance, since `n` can be a very large number**

### **_Examples_**

```
Input: f(10, 5) => Output: 20

Input: f(20, 20) => Output: 190

Input: f(15, 10) => Output: 60
```

#

<br />

# Challenge 131 How Broke Are You?

My solution -> *[131_how_broke_are_you](131_how_broke_are_you.py)*

## **_Task condition:_**

You are tracking your `"broke level"` based on daily expenditures.

A broke event is counted under the following conditions:

1. If a `single day's` expenditure is less than or equal to `3` dollars.
2. If daily expenditure is less than or equal to `7` dollars for `3` consecutive days.
3. If daily expenditure is less than or equal to `10` dollars for `7` consecutive days.

**Important:**

- A broke event can either be a `day long`, `3 days` or `7 days` long. Otherwise a new broke event is started.
- If a smaller threshold event occurs inside a larger qualifying streak, it does NOT count separately.
- Overlapping streaks count as a single broke event. eg, `[7, 3, 7]` would only be `one` broke event.

```
[5, 6, 7, 20, 3] returns 2, ie [5, 6, 7] and [3]
```

**Given a list of daily expenditures, return the total number of broke events.**

### **_Examples_**

```
Input: broke_count([2]) => Output: 1

Input: broke_count([5]) => Output: 0

Input: broke_count([5, 6, 7]) => Output: 1

Input: broke_count([5, 6, 8]) => Output: 0

Input: broke_count([9, 8, 10, 9, 7, 6, 5]) => Output: 1

Input: broke_count([9, 8, 10, 12, 7, 6, 5]) => Output: 1

Input: broke_count([2, 5, 6, 9, 8, 7, 6]) => Output: 1

Input: broke_count([2, 20, 2]) => Output: 2

Input: broke_count([5, 6, 7, 20, 5, 6, 7]) => Output: 2

Input: broke_count([]) => Output: 0
```

#

<br />

# Challenge 132 Common array elements

My solution -> *[132_common_array_elements](132_common_array_elements.py)*

## **_Task condition:_**

Given three arrays of integers, return the sum of elements that are common in all three arrays.

```
common([1, 2, 3], [5, 3, 2], [7, 3, 2]) = 5 because 2 & 3 are common in all 3 arrays
common([1, 2, 2, 3], [5, 3, 2, 2], [7, 3, 2, 2]) = 7 because 2, 2 & 3 are common in the 3 arrays
```

### **_Examples_**

```
Input: common([1, 2, 3], [5, 3, 2], [7, 3, 2]) => Output: 5

Input: common([1, 2, 2, 3], [5, 3, 2, 2], [7, 3, 2, 2]) => Output: 7

Input: common([1], [1], [1]) => Output: 1

Input: common([1], [1], [2]) => Output: 0
```

#

<br />

# Challenge 133 2 Arrays 1 Sort

My solution -> *[133_2_arrays_1_sort](133_2_arrays_1_sort.py)*

## **_Task condition:_**

Imagine two lists where elements are linked by their positions in the list. For example:

```
HowMany = [1, 6, 5, 0]
Type = ["house", "car", "pen", "jeans"]
```

Means I have `1 house`, `6 cars`, `5 pens` and `0 jeans`.

Now if we sort one list we lose the connectivity. The goal is to create a sorting function that keeps the position link `linkedSort(arrayToSort, linkedArray, compareFunction)`. So for every element that moves in `arrayToSort`(`HowMany` in the example), the corresponding element in `linkedArray`(`Type` in the example) needs to move similarly.

```
Input:
HowMany = [1, 6, 5, 0 ]
Type = ["house", "car", "pen", "jeans"]

Sort
res = linkedSort(HowMany, Type, key=lambda x: x)

Output:
HowMany == res == [0, 1, 5, 6]
Type == ["jeans", "house", "pen", "car"]
```

`linkedSort(...)` return the `"arrayToSort"` sorted only.

If no compare function is provided you should handle like an alphabetical sorting would do, e.g:

```
yoursortingfunction([-71, -6, 35, 0]) == [-6, -71, 0, 35] != [-71, -6, 0, 35]
```

### **_Examples_**

```
Input: linked_sort([1, 6, 5, 0], ['house', 'car', 'pen', 'jeans']) => Output: [0, 1, 5, 6]

Input: linked_sort([-71, -6, 35, 0], [0, "Hello", 32, True]) => Output: [-6, -71, 0, 35]
```

#

<br />

# Challenge 134 Tick Toward

My solution -> *[134_tick_toward](134_tick_toward.py)*

## **_Task condition:_**

Define a function that generates medial values between two coordinates and returns them in an array from start to target. For example, if the starting point is `(1, 1)` and the target point is `(3, 2)` then the shortest route from start to target would be `[(1, 1), (2, 2), (3, 2)]`. The route should go only through integral coordinates.

### **_Examples_**

```
Input: tick_toward((5, 5), (5, 7)) => Output: [(5,5), (5,6), (5,7)]

Input: tick_toward((3, 2), (4, 5)) => Output: [(3,2), (4,3), (4,4), (4,5)]

Input: tick_toward((5, 1), (5, -2)) => Output: [(5,1), (5,0), (5,-1), (5,-2)]
```

**_NOTES:_**

- You should move diagonally until the path from your current position to the target can be represented as a fully horizontal/vertical line.
- Tuples will be used for representing coordinates.

#

<br />

# Challenge 135 Arrays and hex color codes

My solution -> *[135_arrays_and_hex_color_codes](135_arrays_and_hex_color_codes.py)*

## **_Task condition:_**

Given an array with `3` subarrays, each containing hexadecimal color codes loosely defining red, green and blue colors based on their predominant byte value, return a string description of which of the three colors each array contains.

Input is an array which contains `3` subarrays. These subarrays contain strings representing colors in RGB format, each string will contain one predominant color channel that is more saturated than the other two. Among all the strings in an subarray only `2` color channels will come up as predominant - the one that appears more often is `"major"` and the one that appears less often is `"minor"`. Your task is to determine the `major` and `minor` colors inside each subarray and return them in the following format: `{Major1}+{Minor1},{Major2}+{Minor2},{Major3}+{Minor3}`.

```
input = [
  ["FFA07A", "FA8072", "8DC4DE"],
  ["7FFF00", "ADFF2F", "FF0000", "00FF7F", "00FF7F"],
  ["ADD8E6", "6B8E23", "9ACD32", "32CD32", "00FF00"]
]

result = "Red+Blue,Green+Red,Green+Blue"
```

Explanation:

- first subarray's predominant colors: `Red, Red, Blue` (`Red` is major, `Blue` is minor)
- second subarray's predominant colors: `Green, Green, Red, Green, Green` (`Green` is major, `Red` is minor)
- third subarray's predominant colors: `Blue, Green, Green, Green, Green` (`Green` is major, `Blue` is minor)

### **_Examples_**

```
col_arr = [["6B8E23", "9ACD32", "2E8B57", "00008B", "00FF00", "6B8E23", "00FA9A"],
           ["CD5C5C", "8B0000", "FF0000", "F08080", "98FB98", "DC143C"],
           ["00BFFF", "00008B", "B22222", "000080", "87CEEB", "4169E1"]]

Input: get_colors(col_arr) => Output: "Green+Blue,Red+Green,Blue+Red"

col_arr = [["FF0000", "191970", "FF0000"],
           ["556B2F", "98FB98", "2E8B57", "00FF7F", "556B2F", "FFA07A"],
           ["00BFFF", "00BFFF", "4169E1", "1E90FF", "F08080", "191970"]]

Input: get_colors(col_arr) => Output: "Red+Blue,Green+Red,Blue+Red"

col_arr = [["FF0000", "8DC4DE", "87CEFA", "4169E1", "0000FF"],
           ["FF0000", "191970", "00008B"],
           ["CD5C5C", "F08080", "0000FF"]]

Input: get_colors(col_arr) => Output: "Blue+Red,Blue+Red,Red+Blue"
```

#

<br />

# Challenge 136 Separate The Wheat From The Chaff

My solution -> *[136_separate_the_wheat_from_the_chaff](136_separate_the_wheat_from_the_chaff.py)*

## **_Task condition:_**

With Cereal crops like wheat or rice, before we can eat the grain kernel, we need to remove that inedible hull, or to separate the wheat from the chaff.

Given a sequence of n integers , separate the negative numbers (chaff) from positive ones (wheat).

```
wheatFromChaff([7, -8, 1, -2]) ==> return [-2, -8, 1, 7] 
```

*Explanation:*

- Since `7` is a positive number, it should not be located at the beginnig so it needs to be swapped with the last negative number `-2`.

```
wheatFromChaff([-31, -5, 11, -42, -22, -46, -4, -28]) ==> return [-31, -5, - 28, -42, -22, -46, -4, 11]
```

*Explanation:*

- Since, `[-31, -5]` are negative numbers found at the head (begining) of the sequence, so we keep them in place.
- Since `11` is a positive number, it's replaced by the last negative which is `-28`, and so on till sepration is complete.

```
wheatFromChaff([-25, -48, -29, -25, 1, 49, -32, -19, -46, 1]) ==> return [-25, -48, -29, -25, -46, -19, -32, 49, 1, 1]
```

*Explanation:*

- Since `[-25, -48, -29, -25]` are negative numbers found at the head (begining) of the input, so we keep them in place.
- Since `1` is a positive number, it's replaced by the last negative which is `-46`, and so on till sepration is complete.
- Remeber, duplications are included when separating, that's why the number `1` appeared twice at the end of the output.

**Tune Your Code! There are 250 Assertions, 100.000 Elements For Each. Only O(N) Complexity Solutions Will Pass.**

### **_Examples_**

```
Input: wheat_from_chaff([2, -4, 6, -6]) => Output: [-6,-4,6,2]

Input: wheat_from_chaff([7, -3, -10]) => Output: [-10,-3,7]

Input: wheat_from_chaff([7, -8, 1, -2]) => Output: [-2,-8,1,7]

Input: wheat_from_chaff([8, 10, -6, -7, 9]) => Output: [-7,-6,10,8,9]

Input: wheat_from_chaff([-3, 4, -10, 2, -6]) => Output: [-3,-6,-10,2,4]

Input: wheat_from_chaff([2, -6, -4, 1, -8, -2]) => Output: [-2,-6,-4,-8,1,2]

Input: wheat_from_chaff([16, 25, -48, -47, -37, 41, -2]) => Output: [-2,-37,-48,-47,25,41,16]

Input: wheat_from_chaff([-30, -11, 36, 38, 34, -5, -50]) => Output: [-30,-11,-50,-5,34,38,36]

Input: wheat_from_chaff([-31, -5, 11, -42, -22, -46, -4, -28]) => Output: [-31,-5,-28,-42,-22,-46,-4,11]

Input: wheat_from_chaff([46, 39, -45, -2, -5, -6, -17, -32, 17]) => Output: [-32,-17,-45,-2,-5,-6,39,46,17]

Input: wheat_from_chaff([-9, -8, -6, -46, 1, -19, 44]) => Output: [-9,-8,-6,-46,-19,1,44]

Input: wheat_from_chaff([-37, -10, -42, 19, -31, -40, -45, 33]) => Output: [-37,-10,-42,-45,-31,-40,19,33]

Input: wheat_from_chaff([-25, -48, -29, -25, 1, 49, -32, -19, -46, 1]) => Output: [-25,-48,-29,-25,-46,-19,-32,49,1,1]

Input: wheat_from_chaff([-7, -35, -46, -22, 46, 43, -44, -14, 34, -5, -26]) => Output: [-7,-35,-46,-22,-26,-5,-44,-14,34,43,46]

Input: wheat_from_chaff([-46, -50, -28, -45, -27, -40, 10, 35, 34, 47, -46, -24]) => Output: [-46,-50,-28,-45,-27,-40,-24,-46,34,47,35,10]

Input: wheat_from_chaff([-33, -14, 16, 31, 4, 41, -10, -3, -21, -12, -45, 41, -19]) => Output: [-33,-14,-19,-45,-12,-21,-10,-3,41,4,31,41,16]

Input: wheat_from_chaff([-17, 7, -12, 10, 4, -8, -19, -24, 40, 31, -29, 21, -45, 1]) => Output: [-17,-45,-12,-29,-24,-8,-19,4,40,31,10,21,7,1]

Input: wheat_from_chaff([-16, 44, -7, -31, 9, -43, -44, -18, 50, 39, -46, -24, 3, -34, -27]) => Output: [-16,-27,-7,-31,-34,-43,-44,-18,-24,-46,39,50,3,9,44]
```

**_NOTES:_**

- Sequence size is at least `3`.
- Return a new sequence, such that negative numbers (chaff) come first, then positive ones (wheat).
- You're not allowed to modify the input list.
- Have no fear, it is guaranteed that there will be no zeroes.
- Repetition of numbers in the input sequence could occur, so duplications are included when separating.
- If a misplaced positive number is found in the front part of the sequence, replace it with the last misplaced negative number (the one found near the end of the input). The second misplaced positive number should be swapped with the second last misplaced negative number. Negative numbers found at the head (begining) of the sequence, should be kept in place.

#

<br />

# Challenge 137 Get Password from grid

My solution -> *[137_get_password_from_grid](137_get_password_from_grid.py)*

## **_Task condition:_**

You are expected to recover a scattered password in a (`m x n`) grid (you'll be given directions of all password pieces in the array).

The array will contain pieces of the password to be recovered, you'll get directions on how to get all the the pieces, your initial position in the array will be the character `"x"`.

Heres what the array looks like:

```
[
  ["p", "x", "m"],
  ["a", "$", "$"],
  ["k", "i", "t"]
]
```

The given directions would consist of `[left, right, up, down]` and `[leftT, rightT, upT, downT]`, the former would be used to move around the grid while the latter would be used when you have a password to that direction of you. (E.g if you are in a position and the move to make is leftT it means theres a password to the left of you, so take the value and move there).

So in the `2d` array example above, you will be given the directions `["lefT", "downT", "rightT", "rightT"]`, making for the word `"pa$$"`.

Remember you initial position is the character `"x"`.

So you write the function get_password(grid, directions) that uses the directions to get a password in the grid.

```
grid = [
  ["a", "x", "c"],
  ["g", "l", "t"],
  ["o", "v", "e"]
];

directions = ["downT", "down", "leftT", "rightT", "rightT", "upT"]

getPassword(grid, directions) // => "lovet"
```

Once again, Your initial position is the character `"x"`, so from the position of `"x"` you follow the directions given and get all pieces in the grid.

### **_Examples_**

```
grid = [
    ["x", "l", "m"],
    ["o", "f", "c"],
    ["k", "i", "t"]
]

directions = ["rightT", "down", "leftT", "right", "rightT", "down", "left", "leftT"]

Input: get_password(grid, directions) => Output: "lock"
```

#

<br />

# Challenge 138 Alphabet war

My solution -> *[138_alphabet_war](138_alphabet_war.py)*

## **_Task condition:_**

There is a war and nobody knows - the alphabet war!

There are two groups of hostile letters. The tension between left side letters and right side letters was too high and the war began.

Write a function that accepts `fight` string consists of only small letters and return who wins the fight. When the left side wins return `Left side wins!`, when the right side wins return `Right side wins!`, in other case return `Let's fight again!`.

The left side letters and their power:

```
 w - 4
 p - 3
 b - 2
 s - 1
```

The right side letters and their power:

```
 m - 4
 q - 3
 d - 2
 z - 1
```

The other letters don't have power and are only victims. Sum up each side's letters' power values to determine which side wins.

```
alphabet_war("z")        //=> Right side wins!
alphabet_war("zdqmwpbs") //=> Let's fight again!
alphabet_war("zzzzs")    //=> Right side wins!
alphabet_war("wwwwwwz")  //=> Left side wins!
```

### **_Examples_**

```
Input: alphabet_war("z") => Output: "Right side wins!"

Input: alphabet_war("zdqmwpbs") => Output: "Let's fight again!"

Input: alphabet_war("wq") => Output: "Left side wins!"

Input: alphabet_war("zzzzs") => Output: "Right side wins!"

Input: alphabet_war("wwwwww") => Output: "Left side wins!"
```

#

<br />

# Challenge 139 I need more speed!

My solution -> *[139_i_need_more_speed](139_i_need_more_speed.py)*

## **_Task condition:_**

Write a function that will take in any array and reverse it.

Sounds simple doesn't it?

### **_Examples_**

```
Input: reverse([1, 2, 3, 4, 5]) => Output: [5, 4, 3, 2, 1]

Input: reverse(['?', 'you', 'are', 'how', 'world', 'hello']) => Output: ['hello', 'world', 'how', 'are', 'you', '?']

Input: reverse([{'b': 2}, {'a': 1}]) => Output: [{'a': 1}, {'b': 2}]
```

**_NOTES:_**

- Array should be reversed in place! (no need to return it)
- Usual builtins have been deactivated. Don't count on them.
- You'll have to do it fast enough, so think about performances

#

<br />

# Challenge 140 SMS Shortener

My solution -> *[140_sms_shortener](140_sms_shortener.py)*

## **_Task condition:_**

SMS messages are limited to `160` characters. It tends to be irritating, especially when freshly written message is `164` characters long.

Your task is to shorten the message to `160` characters, starting from end, by replacing spaces with `camelCase`, as much as necessary.

If all the spaces are replaced but the resulting message is still longer than `160` characters, just return that resulting message.

**_Example 1:_**

Original message (`169` chars):

```
No one expects the Spanish Inquisition! Our chief weapon is surprise, fear and surprise; two chief weapons, fear, surprise, and ruthless efficiency! And that will be it.
```

Shortened message (`160` chars):

```
No one expects the Spanish Inquisition! Our chief weapon is surprise, fear and surprise; two chief weapons, fear,Surprise,AndRuthlessEfficiency!AndThatWillBeIt.
```

**_Example 2:_**

Original message (`269` chars):

```
SMS messages are limited to 160 characters. It tends to be irritating, especially when freshly written message is 164 characters long. SMS messages are limited to 160 characters. It tends to be irritating, especially when freshly written message is 164 characters long.
```

Shortened message (`228` chars):

```
SMSMessagesAreLimitedTo160Characters.ItTendsToBeIrritating,EspeciallyWhenFreshlyWrittenMessageIs164CharactersLong.SMSMessagesAreLimitedTo160Characters.ItTendsToBeIrritating,EspeciallyWhenFreshlyWrittenMessageIs164CharactersLong.
```

### **_Examples_**

```
tc1 = ('No one expects the Spanish Inquisition! Our chief weapon is surprise, '
       'fear and surprise; two chief weapons, fear, surprise, and ruthless efficiency! '
       'And that will be it.')
tc1x = ('No one expects the Spanish Inquisition! Our chief weapon is surprise, '
        'fear and surprise; two chief weapons, fear,Surprise,AndRuthlessEfficiency!'
        'AndThatWillBeIt.')

Input: shortener(tc1) => Output: tc1x

tc2 = "This message is already short enough!"

Input: shortener(tc2) => Output: tc2

tc3 = ('ThereIsNoSpoonThereIsNoSpoonThereIsNoSpoonThereIsNoSpoonThereIsNoSpoon'
       'ThereIsNoSpoonThereIsNoSpoonThereIsNoSpoonThereIsNoSpoonThereIsNoSpoon'
       'ThereIsNoSpoonThereIsNoSpoonThereIsNoSpoon')

Input: shortener(tc3) => Output: tc3

tc4 = ('SMS messages are limited to 160 characters. It tends to be irritating, '
       'especially when freshly written message is 164 characters long. '
       'SMS messages are limited to 160 characters. It tends to be irritating, '
       'especially when freshly written message is 164 characters long.')
tc4x = ('SMSMessagesAreLimitedTo160Characters.ItTendsToBeIrritating,Especially'
        'WhenFreshlyWrittenMessageIs164CharactersLong.SMSMessagesAreLimitedTo160'
        'Characters.ItTendsToBeIrritating,EspeciallyWhenFreshlyWrittenMessageIs'
        '164CharactersLong.')

Input: shortener(tc4) => Output: tc4x
```

#

<br />

# Challenge 141 Word to initial number

My solution -> *[141_word_to_initial_number](141_word_to_initial_number.py)*

## **_Task condition:_**

Your task is to write the word to number converter. Digits in the number should match letters in the word. Plus generated number should be the smallest possible number you can get.

- Words will contain of maximum `10` distinct letters, but word can be any length, even longer than `10` characters long.
- Number can NOT start with `0`.
- Same letters share the same digit regardless of case.
- For empty string return `0`.

```
"A" -> 1 - OK
"ABA" -> 353 - WRONG (number is OK, but it's not the smallest number)
"ABA" -> 333 - WRONG (different letters map to same digits)
"ABA" -> 357 - WRONG (same letters map to different digits)
```

### **_Examples_**

```
Input: convert("CodeWars") => Output: 10234567

Input: convert("KATA") => Output: 1020

Input: convert("KaTA") => Output: 1020
```

#

<br />

# Challenge 142 VIN Checker

My solution -> *[142_vin_checker](142_vin_checker.py)*

## **_Task condition:_**

You should write a function to validate `VINs`, `Vehicle Identification Numbers`. Valid VINs are exactly `17` characters long, its composed of capital letters (except `"I"`, `"O"` and `"Q"`) and digits. The `9th` character is a `MODULUS 11` check digit. Here is how it works:

**1. Letters are converted to numbers**

Following the table bellow, letters are converted to numbers. `"I"`, `"O"` and `"Q"` are invalid characters.

```
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
1 2 3 4 5 6 7 8   1 2 3 4 5   7   9 2 3 4 5 6 7 8 9
```

Ex.: VIN `5YJ3E1EA7HF000337` becomes `58135151786000337`.

**2. Each number is multiplied by a weight**

The weights are the following: `[8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2]`.

```
Ex.:
VIN:     5   Y   J   3   E   1   E   A   7   H   F   0   0   0   3   3   7
DECODED: 5   8   1   3   5   1   5   1   7   8   6   0   0   0   3   3   7
WEIGHTS: 8   7   6   5   4   3   2   10  0   9   8   7   6   5   4   3   2
PRODUCT: 40  56  6   15  20  3   10  10  0   72  48  0   0   0   12  9   14
```

**3. All products are summed up**

```
Ex.:
40 + 56 + 6 + 15 + 20 + 3 + 10 + 10 + 0 + 72 + 48 + 0 + 0 + 0 + 12 + 9 + 14 = 315
```

**4. The modulus 11 of the sum is taken**

```
Ex.:
315 mod 11 = 7
```

**5. Check 9th character**

If the `9th` character matches the `modulus 11`, the VIN is valid.

```
Ex.:
5YJ3E1EA7HF000337 is a valid VIN, 9th character is 7
```

**Note**

If the `modulus 11` of the sum is equal to `10`, then the digit is `"X"`.

```
Ex.: 
5YJ3E1EAXHF000347 is a valid VIN.
```

**Input Validation**

Input validation is part of the Kata, VINs with lenghts different than `17` characters or containing invalid characters should return `False` as well.

**Online VIN Checker**

Click *[here](https://vpic.nhtsa.dot.gov/decoder/)* to open an online VIN Checker if you want to better understand how it works.

### **_Examples_**

```
Input: check_vin("5YJ3E1EA7HF000337") => Output: True

Input: check_vin("5YJ3E1EAXHF000347") => Output: True

Input: check_vin("5VGYMVUX7JV764512") => Output: True

Input: check_vin("7WDMMTDV9TG739741") => Output: False

Input: check_vin("7JTRH08L5EJ234829") => Output: False
```

#

<br />

# Challenge 143 PhoneWords

My solution -> *[143_phone_words](143_phone_words.py)*

## **_Task condition:_**

Given a string of numbers, you must perform a function in which you will translate this string into text, based on the below image:

```
 -------- -------- --------
| 1 ➿   | 2 abc  | 3 def  |
 -------- -------- --------
| 4 ghi  | 5 jkl  | 6 mno  |
 -------- -------- --------
| 7 pqrs | 8 tuv  | 9 wxyz |
 -------- -------- --------
| * +    | 0 ⎵    | ⇑ #    |
 -------- -------- --------
```

For example if you get `"22"` return `"b"`, if you get `"222"` you will return `"c"`. If you get `"2222"` return `"ca"`.

Further details:

- `0` is a space in the string.
- `1` is used to separate letters with the same number.
- Always transform the number to the letter with the maximum value, as long as it does not have a 1 in the middle. So, `"777777"` -->  `"sq"` and `"7717777"` --> `"qs"`.
- You cannot return digits.
- Given a empty string, return empty string.
- Return a lowercase string.

```
"443355555566604466690277733099966688"  -->  "hello how are you"
"55282"                 -->  "kata"
"22266631339277717777"  -->  "codewars"
"66885551555"           -->  "null"
"833998"                -->  "text"
"000"                   -->  "   "
```

### **_Examples_**

```
Input: phone_words("443355555566604466690277733099966688") => Output: "hello how are you"

Input: phone_words("55282") => Output: "kata"

Input: phone_words("44460208337777833777") => Output: "im a tester"

Input: phone_words("22266631339277717777") => Output: "codewars"

Input: phone_words("66885551555") => Output: "null"

Input: phone_words("833998") => Output: "text"

Input: phone_words("000") => Output: "   "

Input: phone_words("7999844666166") => Output: "python"

Input: phone_words("55886444833") => Output: "kumite"

Input: phone_words("271755533") => Output: "apple"

Input: phone_words("") => Output: ""

Input: phone_words("111") => Output: ""
```

#

<br />

# Challenge 144 Alpha to Numeric and Numeric to Alpha

My solution -> *[144_alpha_to_numeric_and_numeric_to_alpha](144_alpha_to_numeric_and_numeric_to_alpha.py)*

## **_Task condition:_**

You will create a function that converts a string with letters and numbers to the inverse of that string (with regards to Alpha and Numeric characters). So, e.g. the letter `a` will become `1` and number `1` will become `a`; `z` will become `26` and `26` will become `z`.

Example: `"a25bz"` would become `"1y226"`

Numbers representing letters (`n <= 26`) will always be separated by letters, for all test cases:
- `"a26b"` may be tested, but not `"a262b"`
- `"cjw9k"` may be tested, but not `"cjw99k"`

A list named alphabet is preloaded for you: `['a', 'b', 'c', ...]`

A dictionary of letters and their number equivalent is also preloaded for you called alphabetnums = `{'a': '1', 'b': '2', 'c': '3', ...}`

### **_Examples_**

```
Input: AlphaNum_NumAlpha("25abcd26") => Output: "y1234z"

Input: AlphaNum_NumAlpha("18zyz14") => Output: "r262526n"

Input: AlphaNum_NumAlpha("a1b2c3d4") => Output: "1a2b3c4d"

Input: AlphaNum_NumAlpha("5a8p17") => Output: "e1h16q"
```

#

<br />

# Challenge 145 Reverse Vowels In A String

My solution -> *[145_reverse_vowels_in_a_string](145_reverse_vowels_in_a_string.py)*

## **_Task condition:_**

Your goal is to write a function which will reverse the vowels in a string. Any characters which are not vowels should remain in their original position.

Here are some examples:

```
"Hello!" => "Holle!"
"Tomatoes" => "Temotaos"
"Reverse Vowels In A String" => "RivArsI Vewols en e Streng"
```

For simplicity, you can treat the letter `y` as a consonant, not a vowel.

### **_Examples_**

```
Input: reverse_vowels("Hello!") => Output: "Holle!"

Input: reverse_vowels("Tomatoes") => Output: "Temotaos"

Input: reverse_vowels("Reverse Vowels In A String") => Output: "RivArsI Vewols en e Streng"
```

#

<br />

# Challenge 146 The observed PIN

My solution -> *[146_the_observed_pin](146_the_observed_pin.py)*

## **_Task condition:_**

Alright, detective, one of our colleagues successfully observed our target person, Robby the robber. We followed him to a secret warehouse, where we assume to find all the stolen stuff. The door to this warehouse is secured by an electronic combination lock. Unfortunately our spy isn't sure about the PIN he saw, when Robby entered it.

The keypad has the following layout:

```
┌───┬───┬───┐
│ 1 │ 2 │ 3 │
├───┼───┼───┤
│ 4 │ 5 │ 6 │
├───┼───┼───┤
│ 7 │ 8 │ 9 │
└───┼───┼───┘
    │ 0 │
    └───┘
```

He noted the PIN `1357`, but he also said, it is possible that each of the digits he saw could actually be another adjacent digit (horizontally or vertically, but not diagonally). E.g. instead of the 1 it could also be the `2` or `4`. And instead of the 5 it could also be the `2`, `4`, `6` or `8`.

He also mentioned, he knows this kind of locks. You can enter an unlimited amount of wrong PINs, they never finally lock the system or sound the alarm. That's why we can try out all possible (*) variations.

`*` _possible in sense of: the observed PIN itself and all variations considering the adjacent digits_

Can you help us to find all those variations? It would be nice to have a function, that returns a list of all variations for an observed PIN with a length of `1` to `8` digits. We could name the function `get_pins()`. But please note that all PINs, the observed one and also the results, must be strings, because of potentially leading `'0's`. We already prepared some test cases for you.

Detective, we are counting on you!

### **_Examples_**

```
Input: get_pins("8") => Output: ["5", "7", "8", "9", "0"]

Input: get_pins("11") => Output: ["11", "22", "44", "12", "21", "14", "41", "24", "42"]

Input: get_pins("369") => Output: ["339", "366", "399", "658", "636", "258", "268", "669", "668", "266", "369", "398","256", "296", "259", "368", "638", "396", "238", "356", "659", "639", "666", "359","336", "299", "338", "696", "269", "358", "656", "698", "699", "298", "236", "239"]
```

#

<br />

# Challenge 147 Format the playlist

My solution -> *[147_format_the_playlist](147_format_the_playlist.py)*

## **_Task condition:_**

Your task is to write a function, called `format_playlist()`, that takes a list of songs as input.

Each song is a tuple, of the form `(song_name, duration, artist)`. Your task is to create a string representation of these songs.

Your playlist should be sorted first by the artist, then by the name of the song.

Note:
- All input will be valid.
- The length of the song will be at least 1 minute long, but never 10 minutes or longer. It will be of the form m:ss.
- There will never be empty fields (each song will have a name, duration and artist).

For example, if your function was passed the following `songs`.

```
songs = [
    ('In Da Club', '3:13', '50 Cent'),
    ('Candy Shop', '3:45', '50 Cent'),
    ('One', '4:36', 'U2'),
    ('Wicked', '2:53', 'Future'),
    ('Cellular', '2:58', 'King Krule'),
    ('The Birthday Party', '4:45', 'The 1975'),
    ('In The Night Of Wilderness', '5:26', 'Blackmill'),
    ('Pull Up', '3:35', 'Playboi Carti'),
    ('Cudi Montage', '3:16', 'KIDS SEE GHOSTS'),
    ('What Up Gangsta', '2:58', '50 Cent')
]
```

Then your function would return the following:

```
+----------------------------+------+-----------------+
| Name                       | Time | Artist          |
+----------------------------+------+-----------------+
| Candy Shop                 | 3:45 | 50 Cent         |
| In Da Club                 | 3:13 | 50 Cent         |
| What Up Gangsta            | 2:58 | 50 Cent         |
| In The Night Of Wilderness | 5:26 | Blackmill       |
| Wicked                     | 2:53 | Future          |
| Cudi Montage               | 3:16 | KIDS SEE GHOSTS |
| Cellular                   | 2:58 | King Krule      |
| Pull Up                    | 3:35 | Playboi Carti   |
| The Birthday Party         | 4:45 | The 1975        |
| One                        | 4:36 | U2              |
+----------------------------+------+-----------------+
```

### **_Examples_**

```
Input: format_playlist([])

Output: 
"+------+------+--------+\n" \
"| Name | Time | Artist |\n" \
"+------+------+--------+"


Input: format_playlist([('MILK', '4:55', 'BROCKHAMPTON')])

Output:
"+------+------+--------------+\n" \
"| Name | Time | Artist       |\n" \
"+------+------+--------------+\n" \
"| MILK | 4:55 | BROCKHAMPTON |\n" \
"+------+------+--------------+"


Input: format_playlist([
    ('Stoned Again', '3:25', 'King Krule'),
    ('Serenade', '3:00', 'Travis Scott'),
    ('I Always Wanna Die (Sometimes)', '5:15', 'The 1975'),
    ('Stick Talk', '2:54', 'Future'),
    ('Nightcrawler', '5:22', 'Travis Scott')])

Output:
"+--------------------------------+------+--------------+\n" \
"| Name                           | Time | Artist       |\n" \
"+--------------------------------+------+--------------+\n" \
"| Stick Talk                     | 2:54 | Future       |\n" \
"| Stoned Again                   | 3:25 | King Krule   |\n" \
"| I Always Wanna Die (Sometimes) | 5:15 | The 1975     |\n" \
"| Nightcrawler                   | 5:22 | Travis Scott |\n" \
"| Serenade                       | 3:00 | Travis Scott |\n" \
"+--------------------------------+------+--------------+"


Input: format_playlist([
    ('In Da Club', '3:13', '50 Cent'),
    ('Candy Shop', '3:45', '50 Cent'),
    ('One', '4:36', 'U2'),
    ('Wicked', '2:53', 'Future'),
    ('Cellular', '2:58', 'King Krule'),
    ('The Birthday Party', '4:45', 'The 1975'),
    ('In The Night Of Wilderness', '5:26', 'Blackmill'),
    ('Pull Up', '3:35', 'Playboi Carti'),
    ('Cudi Montage', '3:16', 'KIDS SEE GHOSTS'),
    ('What Up Gangsta', '2:58', '50 Cent')])

Output:
"+----------------------------+------+-----------------+\n" \
"| Name                       | Time | Artist          |\n" \
"+----------------------------+------+-----------------+\n" \
"| Candy Shop                 | 3:45 | 50 Cent         |\n" \
"| In Da Club                 | 3:13 | 50 Cent         |\n" \
"| What Up Gangsta            | 2:58 | 50 Cent         |\n" \
"| In The Night Of Wilderness | 5:26 | Blackmill       |\n" \
"| Wicked                     | 2:53 | Future          |\n" \
"| Cudi Montage               | 3:16 | KIDS SEE GHOSTS |\n" \
"| Cellular                   | 2:58 | King Krule      |\n" \
"| Pull Up                    | 3:35 | Playboi Carti   |\n" \
"| The Birthday Party         | 4:45 | The 1975        |\n" \
"| One                        | 4:36 | U2              |\n" \
"+----------------------------+------+-----------------+"
```

#

<br />

# Challenge 148 Adjacent repeated words in a string

My solution -> *[148_adjacent_repeated_words_in_a_string](148_adjacent_repeated_words_in_a_string.py)*

## **_Task condition:_**

You know how sometimes you write the the same word twice in a sentence, but then don't notice that it happened? For example, you've been distracted for a second. Did you notice that `"the"` is doubled in the first sentence of this description?

As as aS you can see, it's not easy to spot those errors, especially if words differ in case, like `"as"` at the beginning of this sentence.

Write a function that counts the number of sections repeating the same word (case insensitive). The occurence of two or more equal words next after each other counts as one.

```
"dog cat"                  -->  0
"dog DOG cat"              -->  1
"apple dog cat"            -->  0
"pineapple apple dog cat"  -->  0
"apple apple dog cat"      -->  1
"apple dog apple dog cat"  -->  0
"dog dog DOG dog dog dog"  -->  1
"dog dog dog dog cat cat"  -->  2
"cat cat dog dog cat cat"  -->  3
```

### **_Examples_**

```
Input: count_adjacent_pairs("") => Output: 0

Input: count_adjacent_pairs("orange Orange kiwi pineapple apple") => Output: 1

Input: count_adjacent_pairs("banana banana banana") => Output: 1

Input: count_adjacent_pairs("banana banana banana terracotta banana terracotta terracotta pie!") => Output: 2

Input: count_adjacent_pairs("pineapple apple") => Output: 0
```

#

<br />

# Challenge 149 Pairs of Bears

My solution -> *[149_pairs_of_bears](149_pairs_of_bears.py)*

## **_Task condition:_**

In order to prove it's success and gain funding, the wilderness zoo needs to prove to environmentalists that it has x number of mating pairs of bears.

You must check within a string (`s`) to find all of the mating pairs, returning a list of the string containing valid mating pairs and a boolean indicating whether the total number of bears is greater than or equal to `x`.

#### Rules for a 'valid' mating pair:

- Bears are either `'B'` (male) or `'8'` (female),
- Bears must be together in male/female pairs `'B8'` or `'8B'`,
- Mating pairs must involve two distinct bears each (`'B8B'` may look fun, but does not count as two pairs).

Return an array containing a string of the valid mating pairs available (empty string if there are no pairs), and a boolean indicating whether the total number of bears is greater than or equal to `x`. , e.g:

```
(6, "EvHB8KN8ik8BiyxfeyKBmiCMj") ---> ["B88B", False]; in this example, the number of bears(=4) is lesser than the given value of x(=6)
```

### **_Examples_**

```
Input: bears(7, "8j8mBliB8gimjB8B8jlB") => Output: ["B8B8B8", False]

Input: bears(3, "88Bifk8hB8BB8BBBB888chl8BhBfd") => Output: ["8BB8B8B88B", True]

Input: bears(8, "8") => Output: ["", False]

Input: bears(1, "j8BmB88B88gkBBlf8hg8888lbe88") => Output: ["8BB88B", True]

Input: bears(0, "8j888aam") => Output: ["", True]
```

#

<br />

# Challenge 150 Monkey Talk

My solution -> *[150_monkey_talk](150_monkey_talk.py)*

## **_Task condition:_**

Lets talk like a monkey. Find out how! Look at the test cases an engineer code to pass them.

### **_Examples_**

```
Input: monkey_talk("Hello") => Output: "Ook."

Input: monkey_talk("Everyone") => Output: "Eek."

Input: monkey_talk("Hello Everyone") => Output: "Ook eek."

Input: monkey_talk("Everyone Hello") => Output: "Eek ook."
```

#

<br />

# Challenge 151 Prime Happy

My solution -> *[151_prime_happy](151_prime_happy.py)*

## **_Task condition:_**

A number `n` is called `prime happy` if there is at least one prime less than `n` and the `sum of all primes less than n` is evenly divisible by `n`. Write `is_prime_happy(n)` which returns `True` if `n` is `prime happy` else `False`.

### **_Examples_**

```
Input: is_prime_happy(5) => Output: True

Input: is_prime_happy(8) => Output: False

Input: is_prime_happy(25) => Output: True

Input: is_prime_happy(32) => Output: True

Input: is_prime_happy(2) => Output: False

Input: is_prime_happy(0) => Output: False
```

#

<br />

# Challenge 152 Roof Replacement

My solution -> *[152_roof_replacement](152_roof_replacement.py)*

## **_Task condition:_**

The sports centre needs repair. Vandals have been kicking balls so hard into the roof that some of the tiles have started sticking up. The roof is represented by `r`.

As a quick fix, the committee have decided to place another old roof over the top, if they can find one that fits. This is your job.

A 'new' roof (`f`) will fit if it currently has a hole in it at the location where the old roof has a tile sticking up.

Sticking up tiles are represented by either `'\'` or `'/'`. Holes in the 'new' roof are represented by spaces (`' '`). Any other character can not go over a sticking up tile.

Return true if the new roof fits, false if it does not. 

### **_Examples_**

```
Input: roof_fix("  l   f l k djmi k", "___\_____//_____/_") => Output: False

Input: roof_fix("    ikm il  h  llmmc   a i", "__\_______________________") => Output: True

Input: roof_fix("   h c ", "__/____") => Output: True

Input: roof_fix("q h", "_/_") => Output: True

Input: roof_fix(" cg dg   em  lfh cdam", "_______/____\_____/_/") => Output: False
```

#

<br />

# Challenge 153 [ Code Golf ] Remove duplicated nodes

My solution -> *[153_code_golf_remove_duplicated_nodes](153_code_golf_remove_duplicated_nodes.py)*

## **_Task condition:_**

You get a list of nodes. Return the sorted list of nodes without any duplicates.

See example test cases for expected inputs and outputs.

#### Restriction

`Your code length should not be longer than 85 characters.`

### **_Examples_**

```
Nodes = [
    {'data': {'id': 'A'}},
    {'data': {'id': 'A'}},
    {'data': {'id': 'A'}},
    {'data': {'id': 'A'}},
    {'data': {'id': 'B'}},
    {'data': {'id': 'B'}},
    {'data': {'id': 'D'}},
    {'data': {'id': 'D'}},
    {'data': {'id': 'B'}},
    {'data': {'id': 'B'}},
    {'data': {'id': 'B'}},
    {'data': {'id': 'B'}},
    {'data': {'id': 'E'}},
    {'data': {'id': 'E'}}]

Input: remove_duplicate(Nodes)
Output: [
    {'data': {'id': 'A'}},
    {'data': {'id': 'B'}},
    {'data': {'id': 'D'}},
    {'data': {'id': 'E'}}]
```

#

<br />

# Challenge 154 Diamonds and Toads

My solution -> *[154_diamonds_and_toads](154_diamonds_and_toads.py)*

## **_Task condition:_**

Base on the fairy tale *[Diamonds and Toads](https://en.wikipedia.org/wiki/Diamonds_and_Toads)* from Charles Perrault. You will have to complete a function that take 2 arguments:
- A string, that correspond to what the daugther says (`sentence`).
- A string, that tell you wich `fairy` the girl have met, this one can be `good` or `evil`.

The function should return the following count as a hash:
- If the girl have met the `good` fairy:
   - count `1 ruby` every time you see a `r` and `2` every time you see a `R`
   - count `1 crystal` every time you see a `c` and `2` every time you see a `C`
- If the girl have met the `evil` fairy:
   - count `1 python` every time you see a `p` and `2` every time you see a `P`
   - count `1 squirrel` every time you see a `s` and `2` every time you see a `S`

### **_Examples_**

```
Input: diamonds_and_toads("Ruby and Crystal", "good") => Output: {"ruby": 3, "crystal": 2}

Input: diamonds_and_toads("This string contain some Ruby and some Crystal in it", "good") => Output: {"ruby": 4, "crystal": 3}

Input: diamonds_and_toads("Python and Squirrel", "evil") => Output: {"python": 2, "squirrel": 2}

Input: diamonds_and_toads("This string contain some Python and some Squirrel in it", "evil") => Output: {"python": 2, "squirrel": 6}
```

**_NOTES:_**

- Normal `Diamonds` and `Toads` are replaced by some programming languages.
- `Squirrel` like `Python` is a programming language.

#

<br />

# Challenge 155 telephone words

My solution -> *[155_telephone_words](155_telephone_words.py)*

## **_Task condition:_**

Businesses use keypad letters in creative ways to spell out a phone number and make it more memorable.

```
 -------- -------- --------
| 1 ➿   | 2 abc  | 3 def  |
 -------- -------- --------
| 4 ghi  | 5 jkl  | 6 mno  |
 -------- -------- --------
| 7 pqrs | 8 tuv  | 9 wxyz |
 -------- -------- --------
| * +    | 0 ⎵    | ⇑ #    |
 -------- -------- --------
```

Create a mapping for your dialer as given in the above example. Constraints:
1. Letters are all uppercase.
2. Digits `0`, `1` are mapped to `0`, `1` respectively.

Write a function that takes four digits of a phone number, and returns a list of all of the words that can be written with that number. (`You should return all permutations, not only English words.`)

### **_Examples_**

```
Input: telephone_words("0002") => Output: ["000A", "000B", "000C"]

Input: telephone_words("1123") => Output: ["11AD", "11AE", "11AF", "11BD", "11BE", "11BF", "11CD", "11CE", "11CF"]

Input: telephone_words("1234") => Output: ["1ADG", "1ADH", "1ADI", "1AEG", "1AEH", "1AEI", "1AFG", "1AFH", "1AFI", "1BDG", "1BDH", "1BDI", "1BEG", "1BEH", "1BEI", "1BFG", "1BFH", "1BFI", "1CDG", "1CDH", "1CDI", "1CEG", "1CEH", "1CEI", "1CFG", "1CFH", "1CFI"]
```

#

<br />

# Challenge 156 Replace letters

My solution -> *[156_replace_letters](156_replace_letters.py)*

## **_Task condition:_**

In input string word(`1 word`):
- replace the vowel with the nearest left consonant.
- replace the consonant with the nearest right vowel.

**P.S.** To complete this task imagine the alphabet is a circle (connect the first and last element of the array in the mind). For example, 'a' replace with 'z', 'y' with 'a', etc.(see below)

For example:

```
'codewars' => 'enedazuu'
'cat' => 'ezu'
'abcdtuvwxyz' => 'zeeeutaaaaa'
```

It is preloaded:

```
const alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
const consonants = ['b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z']
const vowels = ['a','e','i','o','u']
```

**P.S.** You work with lowercase letters only.

### **_Examples_**

```
Input: replace_letters("cat") => Output: "ezu"

Input: replace_letters("codewars") => Output: "enedazuu"

Input: replace_letters("abcdtuvwxyz") => Output: "zeeeutaaaaa"
```

#

<br />

# Challenge 157 Vowels Back

My solution -> *[157_vowels_back](157_vowels_back.py)*

## **_Task condition:_**

You need to play around with the provided string (`st`).

Move `consonants` forward `9` places through the alphabet. If they pass `'z'`, start again at `'a'`.

Move `vowels` back `5` places through the alphabet. If they pass `'a'`, start again at `'z'`. For our Polish friends this kata does not count `'y'` as a vowel.

**Exceptions:**

- If the character is `'c'` or `'o'`, move it back `1` place. For `'d'` move it back `3`, and for `'e'`, move it back `4`.
- If a moved letter becomes `'c'`, `'o'`, `'d'` or `'e'`, revert it back to it's original value.

Provided string will always be lower case, won't be empty and will have no special characters.

### **_Examples_**

```
Input: vowel_back("testcase") => Output: "tabtbvba"

Input: vowel_back("codewars") => Output: "bnaafvab"

Input: vowel_back("exampletesthere") => Output: "agvvyuatabtqaaa"
```

#

<br />

# Challenge 158 Arabian String

My solution -> *[158_arabian_string](158_arabian_string.py)*

## **_Task condition:_**

You must create a method that can convert a string from any format into PascalCase. This must support symbols too.

_Don't presume the separators too much or you could be surprised._

```
"example name" --> "ExampleName"
"your-NaMe-here" --> "YourNameHere"
"testing ABC" --> "TestingAbc"
```

### **_Examples_**

```
Input: camelize("java script") => Output: "JavaScript"

Input: camelize("cODE warS") => Output: "CodeWars"
```

#

<br />

# Challenge 159 Compare Versions

My solution -> *[159_compare_versions](159_compare_versions.py)*

## **_Task condition:_**

Karan's company makes software that provides different features based on the version of operating system of the user.

To compare versions, Karan currently parses both version numbers as floats.

While this worked for OS versions `10.6`, `10.7`, `10.8` and `10.9`, the operating system company just released OS version `10.10`. This causes his method to fail, as `10.9` is greater than `10.10` when interpreting both as numbers, despite being a lesser version.

Help Karan by writing him a function which compares two versions, and returns whether or not the first one is greater than or equal to the second.

Specification notes:

- Versions are provided as strings of one or more integers separated by `.`.
- The version strings will never be empty.
- The two versions are not guaranteed to have an equal amount of sub-versions, when this happens assume that all missing sub-versions are zero.
- Two versions which differ only by trailing zero sub-versions will never be given.

### **_Examples_**

```
Input: compare_versions("11", "10") => Output: True

Input: compare_versions("11", "11") => Output: True

Input: compare_versions("10.4.6", "10.4") => Output: True

Input: compare_versions("10.4", "10.4.8") => Output: False

Input: compare_versions("10.4", "11") => Output: False

Input: compare_versions("10.4", "10.10") => Output: False

Input: compare_versions("10.4.9", "10.5") => Output: False
```

#

<br />

# Challenge 160 Simple decrypt algo

My solution -> *[160_simple_decrypt_algo](160_simple_decrypt_algo.py)*

## **_Task condition:_**

You'll be given a string of random characters (numbers, letters, and symbols). To decode this string into the key we're searching for:

(1) count the number occurences of each ascii lowercase letter, and

(2) return an ordered string, `26` places long, corresponding to the number of occurences for each corresponding letter in the alphabet.

```
'$aaaa#bbb*cc^fff!z' gives '43200300000000000000000001'
   ^    ^   ^  ^  ^         ^^^  ^                   ^
  [4]  [3] [2][3][1]        abc  f                   z
  
'z$aaa#ccc%eee1234567890' gives '30303000000000000000000001'
 ^  ^   ^   ^                    ^ ^ ^                    ^
[1][3] [3] [3]                   a c e                    z
```

Remember, the string returned should always be `26` characters long, and only count lowercase letters.

### **_Examples_**

```
Input: decrypt("$aaaa#bbb*ccfff!z") => Output: "43200300000000000000000001"

Input: decrypt("z$aaa#ccc%eee1234567890") => Output: "30303000000000000000000001"
```

**_NOTES:_**

- You can assume that each lowercase letter will appears a maximum of `9` times in the input string.

#

<br />

# Challenge 161 Alphabet Slices

My solution -> *[161_alphabet_slices](161_alphabet_slices.py)*

## **_Task condition:_**

Given a string of lowercase letters, find substrings that consist of consecutive letters of the lowercase English alphabet and return a similar string, but with these substrings in reversed alphabetical order.

```
("xabc") => "xcba"

"xa" is not found in the alphabet, but "abc" is found, so it is reversed.

("pqrsxdef") => "srqpxfed"

("jklxyz") => "lkjzyx"

("vwxcdefg") => "xwvgfedc"

("vvmnozzstubb") => "vvonmzzutsbb"
```

### **_Examples_**

```
Input: solution("xabc") => Output: "xcba"

Input: solution("abcxdef") => Output: "cbaxfed"

Input: solution("abcxyz") => Output: "cbazyx"

Input: solution("zahimzmstaz") => Output: "zaihmzmtsaz"

Input: solution("jjjjjjjjklmnopqrstuv") => Output: "jjjjjjjvutsrqponmlkj"

Input: solution("zyx") => Output: "zyx"

Input: solution("ppqqrr") => Output: "pqprqr"

Input: solution("gjaababbboo") => Output: "gjabababboo"
```

**_NOTES:_**

- If there are no alphabet substrings in the input string, return the input string as is.
- All inputs will consist of one or more lowercase letters. This task uses only lowercase strings.

#

<br />

# Challenge 162 Number, number... wait LETTER!

My solution -> *[162_number_number_wait_letter](162_number_number_wait_letter.py)*

## **_Task condition:_**

Your task is to write a function that receives as its single argument a string that contains numbers delimited by single spaces. Each number has a single alphabet letter somewhere within it.

```
Example: "24z6 1x23 y369 89a 900b"
```

As shown above, this alphabet letter can appear anywhere within the number. You have to extract the letters and sort the numbers according to their corresponding letters.

```
Example: "24z6 1x23 y369 89a 900b" will become 89 900 123 369 246 (ordered according to the alphabet letter)
```

Here comes the difficult part, now you have to do a series of computations on the numbers you have extracted.

- The sequence of computations are `+ - * /`. Basic math rules do **NOT** apply, you have to do each computation in exactly this order.
- This has to work for any size of numbers sent in (after division, go back to addition, etc).
- In the case of duplicate alphabet letters, you have to arrange them according to the number that appeared first in the input string.
- Remember to also round the final answer to the nearest integer.

```
"24z6 1x23 y369 89a 900b" = 89 + 900 - 123 * 369 / 246 = 1299
"24z6 1z23 y369 89z 900b" = 900 + 369 - 246 * 123 / 89 = 1414
"10a 90x 14b 78u 45a 7b 34y" = 10 + 45 - 14 * 7 / 78 + 90 - 34 = 60
```

### **_Examples_**

```
Input: do_math("24z6 1z23 y369 89z 900b") => Output: 1414

Input: do_math("24z6 1x23 y369 89a 900b") => Output: 1299

Input: do_math("10a 90x 14b 78u 45a 7b 34y") => Output: 60

Input: do_math("111a 222c 444y 777u 999a 888p") => Output: 1459

Input: do_math("1z 2t 3q 5x 6u 8a 7b") => Output: 8
```

#

<br />

# Challenge 163 Checkered Board

My solution -> *[163_checkered_board](163_checkered_board.py)*

## **_Task condition:_**

Write a function which takes one parameter representing the dimensions of a checkered board. The board will always be square, so `5` means you will need a `5x5` board.

The dark squares will be represented by a unicode white square, while the light squares will be represented by a unicode black square (the opposite colours ensure the board doesn't look reversed on code wars' dark background). It should return a string of the board with a space in between each square and taking into account new lines.

An even number should return a board that begins with a dark square. An odd number should return a board that begins with a light square.

```
Input: 5

Output:
■ □ ■ □ ■
□ ■ □ ■ □
■ □ ■ □ ■
□ ■ □ ■ □
■ □ ■ □ ■
```

There should be no trailing white space at the end of each line, or new line characters at the end of the string.

### **_Examples_**

```
Input: checkered_board(2) => Output: "□ ■\n■ □"

Input: checkered_board(10) => Output: "□ ■ □ ■ □ ■ □ ■ □ ■\n■ □ ■ □ ■ □ ■ □ ■ □\n□ ■ □ ■ □ ■ □ ■ □ ■\n■ □ ■ □ ■ □ ■ □ ■ □\n□ ■ □ ■ □ ■ □ ■ □ ■\n■ □ ■ □ ■ □ ■ □ ■ □\n□ ■ □ ■ □ ■ □ ■ □ ■\n■ □ ■ □ ■ □ ■ □ ■ □\n□ ■ □ ■ □ ■ □ ■ □ ■\n■ □ ■ □ ■ □ ■ □ ■ □"

Input: checkered_board(3) => Output: "■ □ ■\n□ ■ □\n■ □ ■"

Input: checkered_board(7) => Output: "■ □ ■ □ ■ □ ■\n□ ■ □ ■ □ ■ □\n■ □ ■ □ ■ □ ■\n□ ■ □ ■ □ ■ □\n■ □ ■ □ ■ □ ■\n□ ■ □ ■ □ ■ □\n■ □ ■ □ ■ □ ■"
```

**_NOTES:_**

- The squares are characters `■` and `□` with codes `\u25A0` and `\u25A1`.
- Do not use `HTML` entities for the squares (e.g. `□` for white square) as the code doesn't consider it a valid square. A good way to check is if your solution prints a correct checker board on your local terminal.

#

<br />

# Challenge 164 Parse bank account number

My solution -> *[164_parse_bank_account_number](164_parse_bank_account_number.py)*

## **_Task condition:_**

Returns the bank account number parsed from specified string.

You work for a bank, which has recently purchased an ingenious machine to assist in reading letters and faxes sent in by branch offices. The machine scans the paper documents, and produces a string with a bank account that looks like this:

```
 _     _  _     _  _  _  _  _
| |  | _| _||_||_ |_   ||_||_|
|_|  ||_  _|  | _||_|  ||_| _|
```

Each string contains an account number written using pipes and underscores. Each account number should have at least one digit, all of which should be in the range `0-9`.

Your task is to write a function that can take bank account string and parse it into actual account numbers.

```
 param: bank_account (string)
 return: number
```

```
   '    _  _     _  _  _  _  _ \n'+
   '  | _| _||_||_ |_   ||_||_|\n'+     => 123456789
   '  ||_  _|  | _||_|  ||_| _|\n'

   ' _  _  _  _  _  _  _  _  _ \n'+
   '| | _| _|| ||_ |_   ||_||_|\n'+     => 23056789
   '|_||_  _||_| _||_|  ||_| _|\n',

   ' _  _  _  _  _  _  _  _  _ \n'+
   '|_| _| _||_||_ |_ |_||_||_|\n'+     => 823856989
   '|_||_  _||_| _||_| _||_| _|\n',
```

### **_Examples_**

```
bank_account = "    _  _     _  _  _  _  _ \n  | _| _||_||_ |_   ||_||_|\n  ||_  _|  | _||_|  ||_| _|\n"

Input: parse_bank_account(bank_account) => Output: 123456789

bank_account = " _  _  _  _  _  _  _  _  _ \n| | _| _|| ||_ |_   ||_||_|\n|_||_  _||_| _||_|  ||_| _|\n"

Input: parse_bank_account(bank_account) => Output: 23056789

bank_account = " _  _  _  _  _  _  _  _  _ \n|_| _| _||_||_ |_ |_||_||_|\n|_||_  _||_| _||_| _||_| _|\n"

Input: parse_bank_account(bank_account) => Output: 823856989
```

#

<br />

# Challenge 165 Change it up

My solution -> *[165_change_it_up](165_change_it_up.py)*

## **_Task condition:_**

Create a function that takes a string as a parameter and does the following, in this order:

1. Replaces every letter with the letter following it in the alphabet (see note below)
2. Makes any vowels capital
3. Makes any consonants lower case

**Note:**

- the alphabet should wrap around, so `Z` becomes `A`.
- `y` isn't considered as a vowel.

So, for example the string `"Cat30"` would return `"dbU30"` (`Cat30` --> `Dbu30` --> `dbU30`)

So, for example the string "Cat30" would return "dbU30" (Cat30 --> Dbu30 --> dbU30)

### **_Examples_**

```
Input: changer("Cat30") => Output: "dbU30"

Input: changer("Alice") => Output: "bmjdf"

Input: changer("sponge1") => Output: "tqpOhf1"

Input: changer("Hello World") => Output: "Ifmmp xpsmE"

Input: changer("dogs") => Output: "Epht"

Input: changer("z") => Output: "A"
```

#

<br />

# Challenge 166 Gambling Game Joker

My solution -> *[166_gambling_game_joker](166_gambling_game_joker.py)*

## **_Task condition:_**

Popular gambling game Joker consists of drawing `6` balls from a drum on which are written numbers between `1` and `45`. The winning joker number is formed from the drawn numbers so that in the same order in which the balls are drawn, we write down their last digits.

For example, if the numbers `12`, `35`, `1`, `2`, `23` and `39` are drawn in order, then it is a joker `No. 251239`.

```
1[2], 3[5], [1], [2], 2[3], 3[9] --> 251239
```

Players buy winning tickets and look forward to drawing and calculating the joker number to calculate their possible gain. The winnings of the ticket are calculated by comparing the serial number written on the ticket with the calculated joker number in a way to count how many **_last digits_** of these two numbers match, as shown in the following table.

```
Serial No. | Name of prize
-----------+---------------
251239     |   I type
X51239     |   II type
XX1239     |   III type
XXX239     |   IV type
XXXX39     |   V type
XXXXX9     |   Losing card
XXXXXX     |   Losing card
```

In the left column are the serial numbers of the tickets, where `X` denotes arbitrary digits. In the right column of the table are the winnings names for each of the serial number forms. So if the serial number is exactly equal to the `Joker number` then we get the gain of type `I`, if the last `5` digits are equal we get the gain of type `II`, and so on, until the gain of type `V`, the kind we get when the last two digits are equal. All other serials are not winning.

Write a program that will return the names of the winnings for a given `Joker number` and given tickets. The names of the winnings must be written exactly as written in the table above (the number of winnings is written in Roman numbers with capital letters `‘I’` and `‘V’`, followed by a space and lowercase letters `‘type’`).

**Input**

- `joker_nums` --> an array of `6` numbers from which you have to make the winning `Joker number`
- `ticket_serials` --> an array of `3` ticket serial numbers

**Output**

You should return a list with the names of the winnings for the `3` given tickets

```
joker_card([12, 35, 1, 2, 23, 39], ["151239", "251229", "251339"]) --> ["II type", "Losing card", "V type"]
```

### **_Examples_**

```
Input: joker_card([12, 35, 1, 2, 23, 39], ["151239", "251229", "251339"]) => Output: ["II type", "Losing card", "V type"]

Input: joker_card([5, 45, 35, 25, 15, 1], ["555551", "235551", "555552"]) => Output: ["I type", "III type", "Losing card"]

Input: joker_card([2, 17, 33, 12, 39, 44], ["000022", "001194", "232294"]) => Output: ["Losing card", "V type", "IV type"]

Input: joker_card([20, 30, 40, 1, 2, 3], ["000123", "000125", "520123"]) => Output: ["I type", "Losing card", "III type"]
```

**_NOTES:_**

- Some tickets may have leading zeros.
- Some joker numbers may have leading zeros.
- Leading zeros still count towards the total.

#

<br />

# Challenge 167 String Evaluation

My solution -> *[167_string_evaluation](167_string_evaluation.py)*

## **_Task condition:_**

Evaluate the given string with the given conditons.

The conditions will be passed in an array and will be formatted like this:

```
{symbol or digit}{comparison operator}{symbol or digit}
```

Return the results in an array.

The characters in the conditions will always be in the string. Characters in the string are chosen from ascii letters + `@#$%^&*()_{}[]`.

```
input string: "aab#HcCcc##l#"
conditions: ["a<b", "#==4", "c>=C", "H!=a"]
```

The conditions in this example array can be interpreted as:

- `"a<b"`: The number of times `"a"` occurs in the string should be less than the number of times `"b"` occurs in the string
- `"#==4"`: `"#"` should occur exactly `4` times in the string
- `"c>=C"`: `"c"` should occur greater than or equal to the number of times `"C"` occurs
- `"H!=a"`: The number of times `"H"` occurs should not equal the number of times `"a"` occurs

In this example condition `1` is `False` and `2`, `3`, `4` are `True`. So the return value will be an array as such:

```
[False, True, True, True]
```

### **_Examples_**

```
Input: string_evaluation("aab#HcCcc##l#", ['a<b', '#==4', 'c>=C', 'H!=a']) => Output: [False, True, True, True]

Input: string_evaluation("abc#$%KDAyyaa@@@", ['#>@', 'A==2', 'a>A', '$!=2']) => Output: [False, False, True, True]

Input: string_evaluation("abb", ['a>b', 'b==a', 'b<=a', 'b>a', 'b!=b', 'a==1', 'b==1']) => Output: [False, False, False, True, False, True, False]
```

#

<br />

# Challenge 168 Kebabize

My solution -> *[168_kebabize](168_kebabize.py)*

## **_Task condition:_**

Modify the `kebabize()` function so that it converts a camel case string into a kebab case.

```
"camelsHaveThreeHumps"  -->  "camels-have-three-humps"
"camelsHave3Humps"  -->  "camels-have-humps"
"CAMEL"  -->  "c-a-m-e-l"
```

### **_Examples_**

```
Input: kebabize("myCamelCasedString") => Output: "my-camel-cased-string"

Input: kebabize("myCamelHas3Humps") => Output: "my-camel-has-humps"

Input: kebabize("SOS") => Output: "s-o-s"

Input: kebabize("42") => Output: ""

Input: kebabize("CodeWars") => Output: "code-wars"
```

**_NOTES:_**

- The returned string should only contain lowercase letters.

#

<br />

# Challenge 169 Longest alphabetical substring

My solution -> *[169_longest_alphabetical_substring](169_longest_alphabetical_substring.py)*

## **_Task condition:_**

Find the longest substring in alphabetical order.

**Example**: the longest alphabetical substring in `"asdfaaaabbbbcttavvfffffdf"` is `"aaaabbbbctt"`.

There are tests with strings up to `10 000` characters long so your code will need to be efficient.

The input will only consist of lowercase characters and will be at least one letter long.

If there are multiple solutions, return the one that appears first.

### **_Examples_**

```
Input: longest("asd") => Output: "as"

Input: longest("nab") => Output: "ab"

Input: longest("abcdeapbcdef") => Output: "abcde"

Input: longest("asdfaaaabbbbcttavvfffffdf") => Output: "aaaabbbbctt"

Input: longest("asdfbyfgiklag") => Output: "fgikl"

Input: longest("z") => Output: "z"

Input: longest("zyba") => Output: "z"
```

#

<br />

# Challenge 170 Denumerate string

My solution -> *[170_denumerate_string](170_denumerate_string.py)*

## **_Task condition:_**

You have to rebuild a string from an enumerated list. For this task, you have to check if input is correct beforehand.

- Input must be a list of tuples.
- Each tuple has two elements.
- Second element is an alphanumeric character.
- First element is the index of this character into the reconstructed string.
- Indexes start at 0 and have to match with output indexing: no gap is allowed.
- Finally tuples aren't necessarily ordered by index.

If any condition is invalid, the function should return `False`.

Input example:

```
[(4,'y'),(1,'o'),(3,'t'),(0,'m'),(2,'n')]
```

Returns

```
"monty"
```

### **_Examples_**

```
Input: denumerate([(4, 'y'), (1, 'o'), (3, 't'), (0, 'm'), (2, 'n')]) => Output: "monty"

Input: denumerate([(1, '3'), (2, 'l'), (4, 'o'), (3, 'l'), (0, 'h')]) => Output: "h3llo"

Input: denumerate([(0, '%')]) => Output: False

Input: denumerate([(1, 'a'), (2, 'b')]) => Output: False
```

#

<br />

# Challenge 171 Ascend, Descend, Repeat?

My solution -> *[171_ascend_descend_repeat](171_ascend_descend_repeat.py)*

## **_Task condition:_**

You are given three integer inputs: `length`, `minimum`, and `maximum`.

Return a string that:

1. Starts at minimum.
2. Ascends one at a time until reaching the `maximum`, then:
3. Descends one at a time until reaching the `minimum`.
4. Repeat until the string is the appropriate `length`.

```
 length: 5, minimum: 1, maximum: 3   ==>  "12321"
 length: 14, minimum: 0, maximum: 2  ==>  "01210121012101"
 length: 11, minimum: 5, maximum: 9  ==>  "56789876567"
```

### **_Examples_**

```
Input: ascend_descend(5, 1, 3) => Output: "12321"

Input: ascend_descend(14, 0, 2) => Output: "01210121012101"

Input: ascend_descend(11, 5, 9) => Output: "56789876567"
```

**_NOTES:_**

- `length` will always be non-negative.
- Negative numbers can appear for `minimum` and `maximum` values.
- Hyphens/dashes (`"-"`) for negative numbers do count towards the `length`.
- The resulting string must be truncated to the exact `length` provided.
- Return an `empty string` if `maximum < minimum` or `length = 0`.
- `minimum` and `maximum` can equal one another and result in a single number repeated for the length of the string.

#

<br />

# Challenge 172 String character frequency

My solution -> *[172_string_character_frequency](172_string_character_frequency.py)*

## **_Task condition:_**

In this task, we are going to determine if the count of each of the characters in a string can be equal if we remove a single character from that string.

```
solve("abba") = False -- if we remove any character, the count of each character will not be equal.
solve("abbba") = True -- if we remove one b, the count of each character becomes 2.
solve("aaaa") = True -- if we remove one character, the remaining characters have same count.
solve("wwwf") = True -- if we remove f, the remaining letters have same count.
```

More examples in the test cases. Empty string is not tested.

### **_Examples_**

```
Input: solve("aaaa") => Output: True

Input: solve("abba") => Output: False

Input: solve("abbba") => Output: True

Input: solve("aabbcc") => Output: False

Input: solve("aaaabb") => Output: False

Input: solve("aabbccddd") => Output: True

Input: solve("aabcde") => Output: True

Input: solve("abcde") => Output: True

Input: solve("aaabcde") => Output: False

Input: solve("abbccc") => Output: False

Input: solve("aabbccdddeee") => Output: False
```

#

<br />

# Challenge 173 Calculate String Rotation

My solution -> *[173_calculate_string_rotation](173_calculate_string_rotation.py)*

## **_Task condition:_**

Write a function that receives two strings and returns `n`, where `n` is equal to the number of characters we should shift the `first` string forward to match the `second`. The check should be case sensitive.

For instance, take the strings `"fatigue"` and `"tiguefa"`. In this case, the `first` string has been rotated `5` characters forward to produce the `second` string, so `5` would be returned.

If the `second` string isn't a valid rotation of the `first` string, the method returns `-1`.

```
"coffee", "eecoff" => 2
"eecoff", "coffee" => 4
"moose", "Moose" => -1
"isn't", "'tisn" => 2
"Esham", "Esham" => 0
"dog", "god" => -1
```

### **_Examples_**

```
Input: shifted_diff("eecoff", "coffee") => Output: 4

Input: shifted_diff("Moose", "moose") => Output: -1

Input: shifted_diff("isn't", "'tisn") => Output: 2

Input: shifted_diff("Esham", "Esham") => Output: 0

Input: shifted_diff(" ", " ") => Output: 0

Input: shifted_diff("hoop", "pooh") => Output: -1

Input: shifted_diff("  ", " ") => Output: -1
```

#

<br />

# Challenge 174 I'm longer than you!

My solution -> *[174_im_longer_than_you](174_im_longer_than_you.py)*

## **_Task condition:_**

Create a function `longer()` that accepts a `string` and sorts the words in it based on their respective lengths in an ascending order. If there are two words of the same lengths, sort them alphabetically. Look at the examples below for more details.

```
longer("Another Green World") => Green World Another
longer("Darkness on the edge of Town") => of on the Town edge Darkness
longer("Have you ever Seen the Rain") => the you Have Rain Seen ever
```

Inputs will contain only Latin characters and spaces. Lowercase characters are to be sorted before uppercase ones as follows:

```
longer("hello Hello") => Hello hello
```

### **_Examples_**

```
Input: longer("Another Green World") => Output: "Green World Another"

Input: longer("Darkness on the edge of Town") => Output: "of on the Town edge Darkness"

Input: longer("Have you ever Seen the Rain") => Output: "the you Have Rain Seen ever"

Input: longer("Like a Rolling Stone") => Output: "a Like Stone Rolling"

Input: longer("This will be our Year") => Output: "be our This Year will"

Input: longer("hello Hello") => Output: "Hello hello"
```

#

<br />

# Challenge 175 Proof Read

My solution -> *[175_proof_read](175_proof_read.py)*

## **_Task condition:_**

You've just finished writing the last chapter for your novel when a virus suddenly infects your document. It has swapped the `'i'`s and `'e'`s in `'ei'` words and capitalised random letters.

Write a function which will:

1. Remove the spelling errors in `'ei'` words. (Examples of `'ei'` words: `their, caffeine, deceive, weight`)
2. Only capitalise the first letter of each sentence. Make sure the rest of the sentence is in lower case. Each sentence is separated by a full stop.

```
He haD iEght ShOTs of CAffIEne. --> He had eight shots of caffeine.
```

### **_Examples_**

```
Input: proofread("SHe wEnt CaNoIenG.") => Output: "She went canoeing."

Input: proofread("He haD iEght ShOTs of CAffIEne") => Output: "He had eight shots of caffeine"

Input: proofread("THe neIghBour's ceiLing FEll on His Head. The WiEght of It crusHed him To thE gROuNd.") => Output: "The neighbour's ceiling fell on his head. The weight of it crushed him to the ground."

Input: proofread("ThE kiDs enJoYEd the SLiegh RidE.") => Output: "The kids enjoyed the sleigh ride."

Input: proofread("SHE did NOT diegn to GUESS her NIEGHBOUR'S wieght.") => Output: "She did not deign to guess her neighbour's weight."

Input: proofread("They had to fIEgn thIEr appreciation for her bIEge tights.") => Output: "They had to feign their appreciation for her beige tights."

Input: proofread("Niether of the fencers wanted to forfiet the match. They both expected to sieze victory.") => Output: "Neither of the fencers wanted to forfeit the match. They both expected to seize victory."

Input: proofread("Protien intAkE miGHt afFect aNy pOteNtIaL wieght LOSs.") => Output: "Protein intake might affect any potential weight loss."

Input: proofread("MargArEt cAn't eVen concIEve of foRegOing the pARty to finisH her paPEr.") => Output: "Margaret can't even conceive of foregoing the party to finish her paper."

Input: proofread("IN the wINter, it's NICE to gO for a sliegh rIDe") => Output: "In the winter, it's nice to go for a sleigh ride"

Input: proofread("The mAN's ONly pURpose in lIFe is to decIEve his wIFe.") => Output: "The man's only purpose in life is to deceive his wife."

Input: proofread("She LifTeD heR ViEL. The ShIeK LooKeD aT hER ExPeCtAnTlY") => Output: "She lifted her veil. The sheik looked at her expectantly"

Input: proofread("PetEr Was Not Sure of WHAt he WAs sEIEng. HE had To RIEn in HIs SHock.") => Output: "Peter was not sure of what he was seeing. He had to rein in his shock."

Input: proofread("That is OnE lonG frieghT traiN thAt's Blocking The Railway Crossing.") => Output: "That is one long freight train that's blocking the railway crossing."

Input: proofread("") => Output: ""
```

#

<br />

# Challenge 176 So Many Permutations!

My solution -> *[176_so_many_permutations](176_so_many_permutations.py)*

## **_Task condition:_**

Your task is to create all permutations of a non-empty input string and remove duplicates, if present.

Create as many "shufflings" as you can!

```
With input "a":
Your function should return: ["a"]

With input "ab":
Your function should return ["ab", "ba"]

With input "abc":
Your function should return ["abc", "acb", "bac", "bca", "cab", "cba"]

With input "aabb":
Your function should return ["aabb", "abab", "abba", "baab", "baba", "bbaa"]
```

### **_Examples_**

```
Input: sorted(permutations("a")) => Output: ["a"]

Input: sorted(permutations("ab")) => Output: ["ab", "ba"]

Input: sorted(permutations("aabb")) => Output: ["aabb", "abab", "abba", "baab", "baba", "bbaa"]
```

**_NOTES:_**

- The order of the permutations doesn't matter.

#

<br />

# Challenge 177 Tribonacci Sequence

My solution -> *[177_tribonacci_sequence](177_tribonacci_sequence.py)*

## **_Task condition:_**

Well met with Fibonacci bigger brother, AKA Tribonacci.

As the name may already reveal, it works basically like a Fibonacci, but summing the last `3` (instead of `2`) numbers of the sequence to generate the next. And, worse part of it, regrettably I won't get to hear non-native Italian speakers trying to pronounce it :(

So, if we are to start our Tribonacci sequence with `[1, 1, 1]` as a starting input (AKA signature), we have this sequence:

```
[1, 1 ,1, 3, 5, 9, 17, 31, ...]
```

But what if we started with `[0, 0, 1]` as a signature? As starting with `[0, 1]` instead of `[1, 1]` basically shifts the common Fibonacci sequence by once place, you may be tempted to think that we would get the same sequence shifted by `2` places, but that is not the case and we would get:

```
[0, 0, 1, 1, 2, 4, 7, 13, 24, ...]
```

Well, you may have guessed it by now, but to be clear: you need to create a fibonacci function that given a signature list, returns the first `n` elements - signature included of the so seeded sequence.

Signature will always contain `3` numbers; `n` will always be a non-negative number; if `n == 0`, then return an empty array and be ready for anything else which is not clearly specified ;)

### **_Examples_**

```
Input: tribonacci([1, 1, 1], 10) => Output: [1, 1, 1, 3, 5, 9, 17, 31, 57, 105]

Input: tribonacci([0, 0, 1], 10) => Output: [0, 0, 1, 1, 2, 4, 7, 13, 24, 44]

Input: tribonacci([0, 1, 1], 10) => Output: [0, 1, 1, 2, 4, 7, 13, 24, 44, 81]

Input: tribonacci([1, 0, 0], 10) => Output: [1, 0, 0, 1, 1, 2, 4, 7, 13, 24]

Input: tribonacci([0, 0, 0], 10) => Output: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

Input: tribonacci([1, 2, 3], 10) => Output: [1, 2, 3, 6, 11, 20, 37, 68, 125, 230]

Input: tribonacci([3, 2, 1], 10) => Output: [3, 2, 1, 6, 9, 16, 31, 56, 103, 190]

Input: tribonacci([1, 1, 1], 1) => Output: [1]

Input: tribonacci([300, 200, 100], 0) => Output: []

Input: tribonacci([0.5, 0.5, 0.5], 30) => Output: [0.5, 0.5, 0.5, 1.5, 2.5, 4.5, 8.5, 15.5, 28.5, 52.5, 96.5, 177.5, 326.5, 600.5, 1104.5, 2031.5, 3736.5, 6872.5, 12640.5, 23249.5, 42762.5, 78652.5, 144664.5, 266079.5, 489396.5, 900140.5, 1655616.5, 3045153.5, 5600910.5, 10301680.5]
```

#

<br />

# Challenge 178 Find the missing term in an Arithmetic Progression

My solution -> *[178_find_the_missing_term_in_an_arithmetic_progression](178_find_the_missing_term_in_an_arithmetic_progression.py)*

## **_Task condition:_**

An `Arithmetic Progression` is defined as one in which there is a constant difference between the consecutive terms of a given series of numbers. You are provided with consecutive elements of an Arithmetic Progression. There is however one hitch: exactly one term from the original series is missing from the set of numbers which have been given to you. The rest of the given series is the same as the original `AP`. Find the missing term.

You have to write a function that receives a list, list size will always be at least `3` numbers. The missing term will never be the first or last one.

```
find_missing([1, 3, 5, 9, 11]) == 7
```

**PS**: This is a sample question of the Facebook engineer challenge on HackerRank.

### **_Examples_**

```
Input: find_missing([1, 2, 3, 4, 6, 7, 8, 9]) => Output: 5

Input: find_missing([1, 3, 4, 5, 6, 7, 8, 9]) => Output: 2
```

#

<br />

# Challenge 179 Meeting

My solution -> *[179_meeting](179_meeting.py)*

## **_Task condition:_**

John has invited some friends. His list is:

```
s = "Fred:Corwill;Wilfred:Corwill;Barney:Tornbull;Betty:Tornbull;Bjon:Tornbull;Raphael:Corwill;Alfred:Corwill"
```

Could you make a program that

- makes this string uppercase
- gives it sorted in alphabetical order by last name.

When the last names are the same, sort them by first name. Last name and first name of a guest come in the result between parentheses separated by a comma.

So the result of function `meeting(s)` will be:

```
"(CORWILL, ALFRED)(CORWILL, FRED)(CORWILL, RAPHAEL)(CORWILL, WILFRED)(TORNBULL, BARNEY)(TORNBULL, BETTY)(TORNBULL, BJON)"
```

It can happen that in two distinct families with the same family name two people have the same first name too.

### **_Examples_**

```
Input: meeting("Alexis:Wahl;John:Bell;Victoria:Schwarz;Abba:Dorny;Grace:Meta;Ann:Arno;Madison:STAN;Alex:Cornwell;Lewis:Kern;Megan:Stan;Alex:Korn")
Output: "(ARNO, ANN)(BELL, JOHN)(CORNWELL, ALEX)(DORNY, ABBA)(KERN, LEWIS)(KORN, ALEX)(META, GRACE)(SCHWARZ, VICTORIA)(STAN, MADISON)(STAN, MEGAN)(WAHL, ALEXIS)"

Input: meeting("John:Gates;Michael:Wahl;Megan:Bell;Paul:Dorries;James:Dorny;Lewis:Steve;Alex:Meta;Elizabeth:Russel;Anna:Korn;Ann:Kern;Amber:Cornwell")
Output: "(BELL, MEGAN)(CORNWELL, AMBER)(DORNY, JAMES)(DORRIES, PAUL)(GATES, JOHN)(KERN, ANN)(KORN, ANNA)(META, ALEX)(RUSSEL, ELIZABETH)(STEVE, LEWIS)(WAHL, MICHAEL)"

Input: meeting("Alex:Arno;Alissa:Cornwell;Sarah:Bell;Andrew:Dorries;Ann:Kern;Haley:Arno;Paul:Dorny;Madison:Kern")
Output: "(ARNO, ALEX)(ARNO, HALEY)(BELL, SARAH)(CORNWELL, ALISSA)(DORNY, PAUL)(DORRIES, ANDREW)(KERN, ANN)(KERN, MADISON)"

Input: meeting("Anna:Wahl;Grace:Gates;James:Russell;Elizabeth:Rudd;Victoria:STAN;Jacob:Wahl;Alex:Wahl;Antony:Gates;Alissa:Meta;Megan:Bell;Amandy:Stan;Anna:Steve")
Output: "(BELL, MEGAN)(GATES, ANTONY)(GATES, GRACE)(META, ALISSA)(RUDD, ELIZABETH)(RUSSELL, JAMES)(STAN, AMANDY)(STAN, VICTORIA)(STEVE, ANNA)(WAHL, ALEX)(WAHL, ANNA)(WAHL, JACOB)"

Input: meeting("Ann:Russel;John:Gates;Paul:Wahl;Alex:Tolkien;Ann:Bell;Lewis:Kern;Sarah:Rudd;Sydney:Korn;Madison:Meta")
Output: "(BELL, ANN)(GATES, JOHN)(KERN, LEWIS)(KORN, SYDNEY)(META, MADISON)(RUDD, SARAH)(RUSSEL, ANN)(TOLKIEN, ALEX)(WAHL, PAUL)"

Input: meeting("Paul:Arno;Matthew:Schwarz;Amandy:Meta;Grace:Meta;Ann:Arno;Alex:Schwarz;Jacob:Rudd;Amber:Cornwell")
Output: "(ARNO, ANN)(ARNO, PAUL)(CORNWELL, AMBER)(META, AMANDY)(META, GRACE)(RUDD, JACOB)(SCHWARZ, ALEX)(SCHWARZ, MATTHEW)"

Input: meeting("Abba:Bell;Lewis:Cornwell;Jacob:STAN;Matthew:Schwarz;Ann:STAN;Sophia:Gates;Victoria:Korn;Anna:Bell;Paul:Kern;Alissa:Tolkien")
Output: "(BELL, ABBA)(BELL, ANNA)(CORNWELL, LEWIS)(GATES, SOPHIA)(KERN, PAUL)(KORN, VICTORIA)(SCHWARZ, MATTHEW)(STAN, ANN)(STAN, JACOB)(TOLKIEN, ALISSA)"

Input: meeting("Victoria:Thorensen;Ann:Arno;Alexis:Wahl;Emily:Stan;Anna:STAN;Jacob:Korn;Sophia:Gates;Amber:Kern")
Output: "(ARNO, ANN)(GATES, SOPHIA)(KERN, AMBER)(KORN, JACOB)(STAN, ANNA)(STAN, EMILY)(THORENSEN, VICTORIA)(WAHL, ALEXIS)"

Input: meeting("Andrew:Arno;Jacob:Russell;Anna:STAN;Antony:Gates;Amber:Korn;Lewis:Dorries;Ann:Burroughs;Alex:Kern;Anna:Arno;Elizabeth:Kern;John:Schwarz;Sarah:STAN")
Output: "(ARNO, ANDREW)(ARNO, ANNA)(BURROUGHS, ANN)(DORRIES, LEWIS)(GATES, ANTONY)(KERN, ALEX)(KERN, ELIZABETH)(KORN, AMBER)(RUSSELL, JACOB)(SCHWARZ, JOHN)(STAN, ANNA)(STAN, SARAH)"

Input: meeting("Megan:Wahl;Alexis:Arno;Alex:Wahl;Grace:STAN;Amber:Kern;Amandy:Schwarz;Alissa:Stan;Paul:Kern;Ann:Meta;Lewis:Burroughs;Andrew:Bell")
Output: "(ARNO, ALEXIS)(BELL, ANDREW)(BURROUGHS, LEWIS)(KERN, AMBER)(KERN, PAUL)(META, ANN)(SCHWARZ, AMANDY)(STAN, ALISSA)(STAN, GRACE)(WAHL, ALEX)(WAHL, MEGAN)"
```

#

<br />

# Challenge 180 N-th Fibonacci

My solution -> *[180_n_th_fibonacci](180_n_th_fibonacci.py)*

## **_Task condition:_**

I love Fibonacci numbers in general, but I must admit I love some more than others.

I would like for you to write me a function that, when given a number `n` (`n >= 1`), returns the nth number in the Fibonacci Sequence.

For example:

```
nth_fib(4) == 2
```

Because `2` is the `4th` number in the Fibonacci Sequence.

For reference, the first two numbers in the Fibonacci sequence are `0` and `1`, and each subsequent number is the sum of the previous two.

### **_Examples_**

```
Input: nth_fib(1) => Output: 0

Input: nth_fib(2) => Output: 1

Input: nth_fib(3) => Output: 1

Input: nth_fib(4) => Output: 2

Input: nth_fib(5) => Output: 3

Input: nth_fib(6) => Output: 5

Input: nth_fib(7) => Output: 8
```

#

<br />

# Challenge 181 Tortoise racing

My solution -> *[181_tortoise_racing](181_tortoise_racing.py)*

## **_Task condition:_**

Two tortoises named `A` and `B` must run a race. `A` starts with an average speed of `720 feet per hour`. Young `B` knows she runs faster than `A`, and furthermore has not finished her cabbage.

When she starts, at last, she can see that `A` has a `70 feet` lead but `B`'s speed is `850 feet per hour`. How long will it take `B` to catch `A`?

More generally: given two speeds `v1` (`A`'s speed, `integer > 0`) and `v2` (`B`'s speed, `integer > 0`) and a lead `g` (`integer > 0`) how long will it take `B` to catch `A`?

The result will be an array `[hour, min, sec]` which is the time needed in `hours`, `minutes` and `seconds` (round down to the nearest second).

If `v1 >= v2` then return `None`.

```
race(720, 850, 70) => [0, 32, 18]
race(80, 91, 37)   => [3, 21, 49]
```

**Hints for people who don't know how to convert to hours, minutes, seconds:**

- Tortoises don't care about fractions of seconds
- Think of calculation by hand using only integers (in your code use or simulate integer division)
- or Google: "convert decimal time to hours minutes seconds"

### **_Examples_**

```
Input: race(720, 850, 70) => Output: [0, 32, 18]

Input: race(80, 91, 37) => Output: [3, 21, 49]

Input: race(820, 81, 550) => Output: None
```

#

<br />

# Challenge 182 Pyramid Array

My solution -> *[182_pyramid_array](182_pyramid_array.py)*

## **_Task condition:_**

Write a function that given an integer `n >= 0`, returns an array of `n` ascending length subarrays, all filled with `1`s.

### **_Examples_**

```
Input: pyramid(0) => Output: []

Input: pyramid(1) => Output: [[1]]

Input: pyramid(2) => Output: [[1], [1, 1]]

Input: pyramid(3) => Output: [[1], [1, 1], [1, 1, 1]]
```

#

<br />

# Challenge 183 Highest Rank Number in an Array

My solution -> *[183_highest_rank_number_in_an_array](183_highest_rank_number_in_an_array.py)*

## **_Task condition:_**

Complete the method which returns the number which is most frequent in the given input array. If there is a tie for most frequent number, return the largest number among them.

```
[12, 10, 8, 12, 7, 6, 4, 10, 12]              -->  12
[12, 10, 8, 12, 7, 6, 4, 10, 12, 10]          -->  12
[12, 10, 8, 8, 3, 3, 3, 3, 2, 4, 10, 12, 10]  -->   3
```

### **_Examples_**

```
Input: highest_rank([12, 10, 8, 12, 7, 6, 4, 10, 12]) => Output: 12

Input: highest_rank([12, 10, 8, 12, 7, 6, 4, 10, 10]) => Output: 10

Input: highest_rank([12, 10, 8, 12, 7, 6, 4, 10, 12, 10]) => Output: 12

Input: highest_rank([12, 10, 8, 8, 3, 3, 3, 3, 2, 4, 10, 12, 10]) => Output: 3

Input: highest_rank([1, 2, 3]) => Output: 3

Input: highest_rank([1, 1, 2, 3]) => Output: 1

Input: highest_rank([1, 1, 2, 2, 3]) => Output: 2
```

**_NOTES:_**

- No empty arrays will be given.

#

<br />

# Challenge 184 Buying a car

My solution -> *[184_buying_a_car](184_buying_a_car.py)*

## **_Task condition:_**

Let us begin with an example:

A man has a rather old car being worth `$2000`. He saw a secondhand car being worth `$8000`. He wants to keep his old car until he can buy the secondhand one.

He thinks he can save `$1000` each month but the prices of his old car and of the new one decrease of `1.5` percent per month. Furthermore this percent of loss increases of `0.5` percent at the end of every two months. Our man finds it difficult to make all these calculations.

**Can you help him?**

How many months will it take him to save up enough money to buy the car he wants, and how much money will he have left over?

**Parameters and return of function:**

```
parameter (positive int or float, guaranteed) start_price_old (Old car price)
parameter (positive int or float, guaranteed) start_price_new (New car price)
parameter (positive int or float, guaranteed) saving_per_month 
parameter (positive float or int, guaranteed) percent_loss_by_month

nbMonths(2000, 8000, 1000, 1.5) should return [6, 766]
```

**Detail of the above example:**

```
end month 1: percent_loss 1.5 available -4910.0
end month 2: percent_loss 2.0 available -3791.7999...
end month 3: percent_loss 2.0 available -2675.964
end month 4: percent_loss 2.5 available -1534.06489...
end month 5: percent_loss 2.5 available -395.71327...
end month 6: percent_loss 3.0 available 766.158120825...
return [6, 766]
```

where `6` is the number of months at the end of which he can buy the new car and `766` is the nearest integer to `766.158`... (rounding `766.158` gives `766`).

**Note:**

Selling, buying and saving are normally done at end of month. Calculations are processed at the end of each considered month but if, by chance from the start, the value of the old car is bigger than the value of the new one or equal there is no saving to be made, no need to wait so he can at the beginning of the month buy the new car:

```
nbMonths(12000, 8000, 1000, 1.5) should return [0, 4000]
nbMonths(8000, 8000, 1000, 1.5) should return [0, 0]
```

We don't take care of a deposit of savings in a bank.

### **_Examples_**

```
Input: nb_months(2000, 8000, 1000, 1.5) => Output: [6, 766]

Input: nb_months(12000, 8000, 1000, 1.5) => Output: [0, 4000]

Input: nb_months(8000, 12000, 500, 1) => Output: [8, 597]

Input: nb_months(18000, 32000, 1500, 1.25) => Output: [8, 332]

Input: nb_months(7500, 32000, 300, 1.55) => Output: [25, 122]
```

#

<br />

# Challenge 185 Length of missing array

My solution -> *[185_length_of_missing_array](185_length_of_missing_array.py)*

## **_Task condition:_**

You get an array of arrays. If you sort the arrays by their length, you will see, that their length-values are consecutive. But one array is missing!

You have to write a function, that return the length of the missing array.

```
[[1, 2], [4, 5, 1, 1], [1], [5, 6, 7, 8, 9]] --> 3
```

If the array of arrays is `None` or empty, the method should return `0`.

When an array in the array is `None` or empty, the method should return `0` too!

There will always be a missing element and its length will be always between the given arrays.

### **_Examples_**

```
Input: get_length_of_missing_array([[1, 2], [4, 5, 1, 1], [1], [5, 6, 7, 8, 9]]) => Output: 3

Input: get_length_of_missing_array([[5, 2, 9], [4, 5, 1, 1], [1], [5, 6, 7, 8, 9]]) => Output: 2

Input: get_length_of_missing_array([[None], [None, None, None]]) => Output: 2

Input: get_length_of_missing_array([["a", "a", "a"], ["a", "a"], ["a", "a", "a", "a"], ["a"], ["a", "a", "a", "a", "a", "a"]]) => Output: 5
```

#

<br />

# Challenge 186 A Rule of Divisibility by 13

My solution -> *[186_a_rule_of_divisibility_by_13](186_a_rule_of_divisibility_by_13.py)*

## **_Task condition:_**

From Wikipedia:

**_"A divisibility rule is a shorthand way of determining whether a given integer is divisible by a fixed divisor without performing the division, usually by examining its digits."_**

When you divide the successive powers of `10` by `13` you get the following remainders of the integer divisions:

`1, 10, 9, 12, 3, 4` because:

```
10 ^ 0 ->  1 (mod 13)
10 ^ 1 -> 10 (mod 13)
10 ^ 2 ->  9 (mod 13)
10 ^ 3 -> 12 (mod 13)
10 ^ 4 ->  3 (mod 13)
10 ^ 5 ->  4 (mod 13)
```

(For "mod" you can see: [https://en.wikipedia.org/wiki/Modulo_operation](https://en.wikipedia.org/wiki/Modulo_operation))

Then the whole pattern repeats. Hence the following method:

Multiply

- the `right` most digit of the number with the `left` most number in the sequence shown above,
- the second `right` most digit with the second `left` most digit of the number in the sequence.

The cycle goes on and you sum all these products. Repeat this process until the sequence of sums is stationary.

What is the remainder when `1234567` is divided by `13`?

```
7      6     5      4     3     2     1  (digits of 1234567 from the right)
×      ×     ×      ×     ×     ×     ×  (multiplication)
1     10     9     12     3     4     1  (the repeating sequence)
```

Therefore following the method we get:

`7×1 + 6×10 + 5×9 + 4×12 + 3×3 + 2×4 + 1×1 = 178`

We repeat the process with the number `178`:

`8x1 + 7x10 + 1x9 = 87`

and again with `87`:

`7x1 + 8x10 = 87`

From now on the sequence is stationary (we always get `87`) and the remainder of `1234567` by `13` is the same as the remainder of `87` by `13` (i.e `9`).

Write a function which processes this sequence of operations on an integer `n (>=0)` and returns the stationary number.

```
for n = 1234567 it calculates 178, then 87, then 87 and returns 87.
for n = 321 it calculates 48, 48 and returns 48
```

### **_Examples_**

```
Input: thirt(8529) => Output: 79

Input: thirt(85299258) => Output: 31

Input: thirt(5634) => Output: 57

Input: thirt(1111111111) => Output: 71

Input: thirt(987654321) => Output: 30
```

#

<br />

# Challenge 187 Triple trouble

My solution -> *[187_triple_trouble](187_triple_trouble.py)*

## **_Task condition:_**

Write a function which takes two integers `num1` and `num2` and returns `1` if there is a straight triple of a digit at any place in `num1` and also a straight double of the same digit in `num2`.

If this isn't the case, return `0`.

```
451999277, 41177722899 -->  1 // num1 has straight triple 999s and num2 has straight double 99s
1222345, 12345 -->  0 // num1 has straight triple 2s but num2 has only a single 2
12345, 12345 -->  0
888, 77 --> 0 // num1 has three '8's, num2 has 2 '7's, but they are not the same digit
88888, 88888   --> 1 // more than 3 or 2 repetitions also count 
123123123, 123 --> 0 // '123' is not a single digit
```

### **_Examples_**

```
Input: triple_double(123123123, 123123) => Output: 0

Input: triple_double(111, 88) => Output: 0

Input: triple_double(111000, 100) => Output: 1

Input: triple_double(111888, 1188) => Output: 1

Input: triple_double(451999277, 41177722899) => Output: 1

Input: triple_double(1222345, 12345) => Output: 0

Input: triple_double(12345, 12345) => Output: 0

Input: triple_double(666789, 12345667) => Output: 1

Input: triple_double(10560002, 100) => Output: 1

Input: triple_double(1112, 122) => Output: 0
```

#

<br />

# Challenge 188 Pair of gloves

My solution -> *[188_pair_of_gloves](188_pair_of_gloves.py)*

## **_Task condition:_**

Winter is coming, you must prepare your ski holidays. The objective of this task is to determine the number of pair of gloves you can constitute from the gloves you have in your drawer.

Given an array describing the color of each glove, return the number of pairs you can constitute, assuming that only gloves of the same color can form pairs.

```
input = ["red", "green", "red", "blue", "blue"]
result = 2 (1 red pair + 1 blue pair)

input = ["red", "red", "red", "red", "red", "red"]
result = 3 (3 red pairs)
```

### **_Examples_**

```
Input: number_of_pairs(["red", "red"]) => Output: 1

Input: number_of_pairs(["red", "green", "blue"]) => Output: 0

Input: number_of_pairs(["gray", "black", "purple", "purple", "gray", "black"]) => Output: 3

Input: number_of_pairs([]) => Output: 0

Input: number_of_pairs(["red", "green", "blue", "blue", "red", "green", "red", "red", "red"]) => Output: 4
```

#

<br />

# Challenge 189 Multi-tap Keypad Text Entry on an Old Mobile Phone

My solution -> *[189_multi_tap_keypad_text_entry_on_an_old_mobile_phone](189_multi_tap_keypad_text_entry_on_an_old_mobile_phone.py)*

## **_Task condition:_**

Prior to having fancy iPhones, teenagers would wear out their thumbs sending SMS messages on candybar-shaped feature phones with `3x4` numeric keypads.

```
------- ------- -------
|     | | ABC | | DEF |
|  1  | |  2  | |  3  |
------- ------- -------
------- ------- -------
| GHI | | JKL | | MNO |
|  4  | |  5  | |  6  |
------- ------- -------
------- ------- -------
|PQRS | | TUV | | WXYZ|
|  7  | |  8  | |  9  |
------- ------- -------
------- ------- -------
|  *  | |space| |  #  |
|     | |  0  | |     |
------- ------- -------
```

Prior to the development of `T9` systems (predictive text entry), the method to type words was called `"multi-tap"` and involved pressing a button repeatedly to cycle through all its possible values, in order. For example:

- Pressing the button `7` repeatedly will cycle through the letters `P -> Q -> R -> S -> 7 -> P -> ....`.
- Pressing the button `0` is cycling through `SPACE -> 0 -> SPACE -> 0 -> ....`.
- Buttons with a single symbol on it just type this symbol.

A character is `"locked in"` and inserted into the message once the user presses a different key or pauses for a short period of time (thus, no extra button presses are required beyond what is needed for each letter individually). For example:

- To type a letter `"R"` you would press the `7` key three times (as the screen display for the current character cycles through `P->Q->R->S->7`).
- To type in a digit `3`, you would press the button `3` four times.
- To type in the message `"ABC"`, you would press the button `2` once, wait a second, then press the button `2` twice to enter the letter `B`, then pause for another second, and press the button `2` three times, to enter the letter `C`. You would have to press the button `2` six times in total.

In order to send the message `"WHERE DO U WANT 2 MEET L8R"` a teen would have to actually do `47` button presses. No wonder they abbreviated...

For this assignment, write code that can calculate the amount of button presses required for any phrase, with the following requirements:

- Punctuation can be ignored for this exercise.
- Likewise, the phone doesn't distinguish between upper and lowercase characters (but you should allow your module to accept input in either form, for convenience).
- Tested phrases contain letters (`A-Z` and `a-z`), digits (`0-9`), and special characters `#` and `*`.

### **_Examples_**

```
Input: presses("LOL") => Output: 9

Input: presses("HOW R U") => Output: 13
```

#

<br />

# Challenge 190 Handshake problem

My solution -> *[190_handshake_problem](190_handshake_problem.py)*

## **_Task condition:_**

Johnny is a farmer and he annually holds a beet farmers convention "Drop the beet".

Every year he takes photos of farmers handshaking. Johnny knows that no two farmers handshake more than once. He also knows that some of the possible handshake combinations may not happen.

However, Johnny would like to know the minimal amount of people that participated this year just by counting all the handshakes.

Help Johnny by writing a function, that takes the `amount of handshakes` and returns the `minimal amount of people` needed to perform these handshakes (a pair of farmers handshake only once).

### **_Examples_**

```
Input: get_participants(0) => Output: 0

Input: get_participants(1) => Output: 2

Input: get_participants(3) => Output: 3

Input: get_participants(6) => Output: 4

Input: get_participants(7) => Output: 5
```

#

<br />

# Challenge 191 Reverse every other word in the string

My solution -> *[191_reverse_every_other_word_in_the_string](191_reverse_every_other_word_in_the_string.py)*

## **_Task condition:_**

Reverse every other word in a given string, then return the string. Throw away any leading or trailing whitespace, while ensuring there is exactly one space between each word. Punctuation marks should be treated as if they are a part of the word in this task.

### **_Examples_**

```
Input: reverse_alternate("Did it work?") => Output: "Did ti work?"

Input: reverse_alternate("I really hope it works this time...") => Output: "I yllaer hope ti works siht time..."

Input: reverse_alternate("Reverse this string, please!") => Output: "Reverse siht string, !esaelp"

Input: reverse_alternate("Have a beer") => Output: "Have a beer"

Input: reverse_alternate("   ") => Output: ""

Input: reverse_alternate("This is not a test ") => Output: "This si not a test"

Input: reverse_alternate("This       is a  test ") => Output: "This si a tset"
```

#

<br />

# Challenge 192 Sum consecutives

My solution -> *[192_sum_consecutives](192_sum_consecutives.py)*

## **_Task condition:_**

You are given a list which contains only integers (positive and negative). Your job is to sum only the numbers that are the same and consecutive. The result should be one list.

Extra credit if you solve it in one line. You can assume there is never an empty list and there will always be an integer.

Same meaning: `1 == 1`

`1 != -1`

```
[1,4,4,4,0,4,3,3,1] # should return [1,12,0,4,6,1]

"""So as you can see sum of consecutives 1 is 1 
sum of 3 consecutives 4 is 12 
sum of 0... and sum of 2 
consecutives 3 is 6 ..."""

[1,1,7,7,3] # should return [2,14,3]
[-5,-5,7,7,12,0] # should return [-10,14,12,0]
```

### **_Examples_**

```
Input: sum_consecutives([1, 4, 4, 4, 0, 4, 3, 3, 1]) => Output: [1, 12, 0, 4, 6, 1]

Input: sum_consecutives([1, 1, 7, 7, 3]) => Output: [2, 14, 3]

Input: sum_consecutives([-5, -5, 7, 7, 12, 0]) => Output: [-10, 14, 12, 0]

Input: sum_consecutives([3, 3, 3, 3, 1]) => Output: [12, 1]

Input: sum_consecutives([2, 2, -4, 4, 5, 5, 6, 6, 6, 6, 6, 1]) => Output: [4, -4, 4, 10, 30, 1]

Input: sum_consecutives([1, 1, 1, 1, 1, 3]) => Output: [5, 3]

Input: sum_consecutives([1, -1, -2, 2, 3, -3, 4, -4]) => Output: [1, -1, -2, 2, 3, -3, 4, -4]

Input: sum_consecutives([0, 1, 1, 2, 2]) => Output: [0, 2, 4]
```

#

<br />

# Challenge 193 IPv4 to int32

My solution -> *[193_ipv4_to_int32](193_ipv4_to_int32.py)*

## **_Task condition:_**

Take the following IPv4 address: `128.32.10.1`. This address has `4` octets where each octet is a single byte (or `8` bits).

- `1st` octet `128` has the binary representation: `10000000`
- `2nd` octet `32` has the binary representation: `00100000`
- `3rd` octet `10` has the binary representation: `00001010`
- `4th` octet `1` has the binary representation: `00000001`

So `128.32.10.1 == 10000000.00100000.00001010.00000001`.

Because the above IP address has `32` bits, we can represent it as the `32` bit number: `2149583361`.

Write a function `ip_to_int32(ip)` that takes an `IPv4` address and returns a `32` bit number.

```
"128.32.10.1" => 2149583361
```

### **_Examples_**

```
Input: ip_to_int32("128.114.17.104") => Output: 2154959208

Input: ip_to_int32("0.0.0.0") => Output: 0

Input: ip_to_int32("128.32.10.1") => Output: 2149583361
```

#

<br />

# Challenge 194 Most frequently used words in a text

My solution -> *[194_most_frequently_used_words_in_a_text](194_most_frequently_used_words_in_a_text.py)*

## **_Task condition:_**

Write a function that, given a string of text (possibly with punctuation and line-breaks), returns an array of the top-3 most occurring words, in descending order of the number of occurrences.

**Assumptions:**

- A word is a string of letters (`A` to `Z`) optionally containing one or more apostrophes (`'`) in ASCII.
- Apostrophes can appear at the start, middle or end of a word (`'abc`, `abc'`, `'abc'`, `ab'c` are all valid)
- Any other characters (e.g. `#`, `\`, `/` , `.` ...) are not part of a word and should be treated as whitespace.
- Matches should be case-insensitive, and the words in the result should be lowercased.
- Ties may be broken arbitrarily.
- If a text contains fewer than `three` unique words, then either the `top-2` or `top-1` words should be returned, or an empty array if a text contains no words.

```
"In a village of La Mancha, the name of which I have no desire to call to
mind, there lived not long since one of those gentlemen that keep a lance
in the lance-rack, an old buckler, a lean hack, and a greyhound for
coursing. An olla of rather more beef than mutton, a salad on most
nights, scraps on Saturdays, lentils on Fridays, and a pigeon or so extra
on Sundays, made away with three-quarters of his income."

--> ["a", "of", "on"]


"e e e e DDD ddd DdD: ddd ddd aa aA Aa, bb cc cC e e e"

--> ["e", "ddd", "aa"]


"  //wont won't won't"

--> ["won't", "wont"]
```

**Bonus points (not really, but just for fun):**

1. Avoid creating an array whose memory footprint is roughly as big as the input text.
2. Avoid sorting the entire array of unique words.

### **_Examples_**

```
Input: top_3_words("a a a  b  c c  d d d d  e e e e e") => Output: ["e", "d", "a"]

Input: top_3_words("e e e e DDD ddd DdD: ddd ddd aa aA Aa, bb cc cC e e e") => Output: ["e", "ddd", "aa"]

Input: top_3_words("  //wont won't won't ") => Output: ["won't", "wont"]

Input: top_3_words("  , e   .. ") => Output: ["e"]

Input: top_3_words("  ...  ") => Output: []

Input: top_3_words("  '  ") => Output: []

Input: top_3_words("  '''  ") => Output: []

Input: top_3_words("""In a village of La Mancha, the name of which I have no desire to call to
        mind, there lived not long since one of those gentlemen that keep a lance
        in the lance-rack, an old buckler, a lean hack, and a greyhound for
        coursing. An olla of rather more beef than mutton, a salad on most
        nights, scraps on Saturdays, lentils on Fridays, and a pigeon or so extra
        on Sundays, made away with three-quarters of his income.""")
Output: ["a", "of", "on"]
```

#

<br />

# Challenge 195 Rectangle into Squares

My solution -> *[195_rectangle_into_squares](195_rectangle_into_squares.py)*

## **_Task condition:_**

The drawing below gives an idea of how to cut a given "true" rectangle into squares ("true" rectangle meaning that the two dimensions are different).

```
 _ _ _ _ _ _ _ _ _ _
|_3_|_3_|_3_|_2_|_2_|
|_3_|_3_|_3_|_2_|_2_|
|_3_|_3_|_3_|_1_|_1_|
 
```

Can you translate this drawing into an algorithm?

You will be given two dimensions

1. a positive integer length
2. a positive integer width

You will return a collection with the size of each of the squares.

```
sq_in_rect(5, 3) should return [3, 2, 1, 1]
sq_in_rect(3, 5) should return [3, 2, 1, 1]
```

When the initial parameters `lng == wdth`, return `None`.

### **_Examples_**

```
Input: sq_in_rect(5, 5) => Output: None

Input: sq_in_rect(5, 3) => Output: [3, 2, 1, 1]

Input: sq_in_rect(3, 5) => Output: [3, 2, 1, 1]

Input: sq_in_rect(20, 14) => Output: [14, 6, 6, 2, 2, 2]
```

#

<br />

# Challenge 196 String array duplicates

My solution -> *[196_string_array_duplicates.py](196_string_array_duplicates.py)*

## **_Task condition:_**

In this task, you will be given an array of strings and your task is to remove all consecutive duplicate letters from each string in the array.

```
dup(["abracadabra", "allottee", "assessee"]) = ["abracadabra", "alote", "asese"]

dup(["kelless", "keenness"]) = ["keles", "kenes"]
```

Strings will be lowercase only, no spaces. See test cases for more examples.

### **_Examples_**

```
Input: dup(["ccooddddddewwwaaaaarrrrsssss", "piccaninny", "hubbubbubboo"]) => Output: ['codewars', 'picaniny', 'hubububo']

Input: dup(["abracadabra", "allottee", "assessee"]) => Output: ['abracadabra', 'alote', 'asese']

Input: dup(["kelless", "keenness"]) => Output: ['keles', 'kenes']

Input: dup(["Woolloomooloo", "flooddoorroommoonlighters", "chuchchi"]) => Output: ['Wolomolo', 'flodoromonlighters', 'chuchchi']

Input: dup(["adanac", "soonness", "toolless", "ppellee"]) => Output: ['adanac', 'sones', 'toles', 'pele']

Input: dup(["callalloo", "feelless", "heelless"]) => Output: ['calalo', 'feles', 'heles']

Input: dup(["putteellinen", "keenness"]) => Output: ['putelinen', 'kenes']

Input: dup(["kelless", "voorraaddoosspullen", "achcha"]) => Output: ['keles', 'voradospulen', 'achcha']
```

#

<br />

# Challenge 197 Difference of 2

My solution -> *[197_difference_of_2](197_difference_of_2.py)*

## **_Task condition:_**

The objective is to return all pairs of integers from a given array of integers that have a difference of `2`.

The result array should be sorted in ascending order of values.

Assume there are no duplicate integers in the array. The order of the integers in the input array should not matter.

```
[1, 2, 3, 4] should return [(1, 3), (2, 4)]

[4, 1, 2, 3] should also return [(1, 3), (2, 4)]

[1, 23, 3, 4, 7] should return [(1, 3)]

[4, 3, 1, 5, 6] should return [(1, 3), (3, 5), (4, 6)]
```

### **_Examples_**

```
Input: twos_difference([1, 2, 3, 4]) => Output: [(1, 3), (2, 4)]

Input: twos_difference([1, 3, 4, 6]) => Output: [(1, 3), (4, 6)]

Input: twos_difference([0, 3, 1, 4]) => Output: [(1, 3)]

Input: twos_difference([4, 1, 2, 3]) => Output: [(1, 3), (2, 4)]

Input: twos_difference([6, 3, 4, 1, 5]) => Output: [(1, 3), (3, 5), (4, 6)]

Input: twos_difference([3, 1, 6, 4]) => Output: [(1, 3), (4, 6)]

Input: twos_difference([1, 3, 5, 6, 8, 10, 15, 32, 12, 14, 56]) => Output: [(1, 3), (3, 5), (6, 8), (8, 10), (10, 12), (12, 14)]

Input: twos_difference([1, 4, 7, 10]) => Output: []

Input: twos_difference([]) => Output: []
```

#

<br />

# Challenge 198 Sort Arrays (Ignoring Case)

My solution -> *[198_sort_arrays_ignoring_case](198_sort_arrays_ignoring_case.py)*

## **_Task condition:_**

Sort the given array of strings in alphabetical order, case insensitive. For example:

```
["Hello", "there", "I'm", "fine"]  -->  ["fine", "Hello", "I'm", "there"]
["C", "d", "a", "B"])              -->  ["a", "B", "C", "d"]
```

### **_Examples_**

```
Input: sortme(["Hello", "there", "I'm", "fine"]) => Output: ["fine", "Hello", "I'm", "there"]

Input: sortme(["C", "d", "a", "B"]) => Output: ["a", "B", "C", "d"]

Input: sortme(["CodeWars"]) => Output: ["CodeWars"]

Input: sortme([]) => Output: []
```

#

<br />

# Challenge 199 Hamming Distance

My solution -> *[199_hamming_distance](199_hamming_distance.py)*

## **_Task condition:_**

The *[Hamming Distance](https://en.wikipedia.org/wiki/Hamming_distance)* is a measure of similarity between two strings of equal length. Complete the function so that it returns the number of positions where the input strings do not match.

```
a = "I like turtles"
b = "I like turkeys"
Result: 3

a = "Hello World"
b = "Hello World"
Result: 0

a = "espresso"
b = "Expresso"
Result: 2
```

You can assume that the two inputs are ASCII strings of equal length.

### **_Examples_**

```
Input: hamming("hello world", "hello tokyo") => Output: 4

Input: hamming("a man a plan a canal", "a man a plan sobanal") => Output: 3

Input: hamming("hamming and cheese", "Hamming and Cheese") => Output: 2

Input: hamming("espresso", "Expresso") => Output: 2

Input: hamming("old father, old artificer", "of my soul the uncreated ") => Output: 24
```

#

<br />

# Challenge 200 longest_palindrome

My solution -> *[200_longest_palindrome](200_longest_palindrome.py)*

## **_Task condition:_**

Find the length of the longest substring in the given string `s` that is the same in reverse.

As an example, if the input was `“I like racecars that go fast”`, the substring (`racecar`) length would be `7`.

If the length of the input string is `0`, the return value must be `0`.

```
"a" -> 1 
"aab" -> 2  
"abcde" -> 1
"zzbaabcd" -> 4
"" -> 0
```

### **_Examples_**

```
Input: longest_palindrome("a") => Output: 1

Input: longest_palindrome("aa") => Output: 2

Input: longest_palindrome("baa") => Output: 2

Input: longest_palindrome("aab") => Output: 2

Input: longest_palindrome("abcdefghba") => Output: 1

Input: longest_palindrome("baablkj12345432133d") => Output: 9
```

#

<br />

# Challenge 201 Let's Recycle!

My solution -> *[201_lets_recycle](201_lets_recycle.py)*

## **_Task condition:_**

You will be given a list of objects. Each object has `type`, `material`, and possibly `secondMaterial`. The existing materials are: `paper`, `glass`, `organic`, and `plastic`.

Your job is to sort these objects across the `4` recycling bins according to their material (and `secondMaterial` if it's present), by listing the type's of objects that should go into those bins.

**_NOTES:_**

- The bins should come in the same order as the materials listed above.
- All bins should be listed in the output, even if some of them are empty.
- If an object is made of two materials, its type should be listed in both of the respective bins.
- The order of the type's in each bin should be the same as the order of their respective objects was in the input list.
- The output should be a tuple of `4` lists.

### **_Examples_**

```
a = [
    {"type": "rotten apples", "material": "organic"},
    {"type": "out of date yogurt", "material": "organic", "secondMaterial": "plastic"},
    {"type": "wine bottle", "material": "glass", "secondMaterial": "paper"},
    {"type": "amazon box", "material": "paper"},
    {"type": "beer bottle", "material": "glass", "secondMaterial": "paper"}
]

Input: print(recycle(a))
Output: (
    ["wine bottle", "amazon box", "beer bottle"],
    ["wine bottle", "beer bottle"],
    ["rotten apples", "out of date yogurt"],
    ["out of date yogurt"]
)
```

#

<br />

# Challenge 202 String transformer

My solution -> *[202_string_transformer](202_string_transformer.py)*

## **_Task condition:_**

Given a string, return a new string that has transformed based on the input:

- Change case of every character, ie. lower case to upper case, upper case to lower case.
- Reverse the order of words from the input.

**Note**: You will have to handle multiple spaces, and leading/trailing spaces.

```
"Example Input" ==> "iNPUT eXAMPLE"
```

You may assume the input only contain English alphabet and spaces.

### **_Examples_**

```
Input: string_transformer("Example string") => Output: "STRING eXAMPLE"

Input: string_transformer("Example Input") => Output: "iNPUT eXAMPLE"

Input: string_transformer("To be OR not to be That is the Question") => Output: "qUESTION THE IS tHAT BE TO NOT or BE tO"

Input: string_transformer("") => Output: ""

Input: string_transformer("You Know When  THAT  Hotline Bling") => Output: "bLING hOTLINE  that  wHEN kNOW yOU"

Input: string_transformer(" A b C d E f G ") => Output: " g F e D c B a "
```

#

<br />

# Challenge 203 Format words into a sentence

My solution -> *[203_format_words_into_a_sentence](203_format_words_into_a_sentence.py)*

## **_Task condition:_**

Complete the method so that it formats the words into a single comma separated value. The last word should be separated by the word "and" instead of a comma. The method takes in an array of strings and returns a single formatted string.

- Empty string values should be ignored.
- Empty arrays or None values being passed into the method should result in an empty string being returned.

```
["ninja", "samurai", "ronin"] --> "ninja, samurai and ronin"
["ninja", "", "ronin"] --> "ninja and ronin"
[] --> ""
```

### **_Examples_**

```
Input: format_words(["one", "two", "three", "four"]) => Output: "one, two, three and four"

Input: format_words(["one"]) => Output: "one"

Input: format_words(["one", "", "three"]) => Output: "one and three"

Input: format_words(["", "", "three"]) => Output: "three"

Input: format_words(["one", "two", ""]) => Output: "one and two"

Input: format_words([]) => Output: ""

Input: format_words(None) => Output: ""

Input: format_words([""]) => Output: ""
```

#

<br />

# Challenge 204 Loose Change

My solution -> *[204_loose_change](204_loose_change.py)*

## **_Task condition:_**

Welcome young Jedi!

In this task, you must create a function that takes an amount of `US currency` in `cents`, and returns a dictionary which shows the least amount of coins used to make up that amount.

The only coin denominations considered in this exercise are: `Pennies (1¢), Nickels (5¢), Dimes (10¢) and Quarters (25¢)`.

Therefore, the dictionary returned should contain exactly `4 key/value pairs`.

- If the function is passed either `0` or a `negative number`, the function should return the dictionary with all values equal to `0`.
- If a float is passed into the function, its value should be rounded down, and the resulting dictionary should never contain fractions of a coin.

```
56    ==>  {'Nickels': 1, 'Pennies': 1, 'Dimes': 0, 'Quarters': 2}
-435  ==>  {'Nickels': 0, 'Pennies': 0, 'Dimes': 0, 'Quarters': 0}
4.935 ==>  {'Nickels': 0, 'Pennies': 4, 'Dimes': 0, 'Quarters': 0}
```

### **_Examples_**

```
Input: loose_change(29) => Output: {"Nickels": 0, "Pennies": 4, "Dimes": 0, "Quarters": 1}

Input: loose_change(91) => Output: {"Nickels": 1, "Pennies": 1, "Dimes": 1, "Quarters": 3}

Input: loose_change(0) => Output: {"Nickels": 0, "Pennies": 0, "Dimes": 0, "Quarters": 0}

Input: loose_change(-2) => Output: {"Nickels": 0, "Pennies": 0, "Dimes": 0, "Quarters": 0}

Input: loose_change(3.9) => Output: {"Nickels": 0, "Pennies": 3, "Dimes": 0, "Quarters": 0}
```

#

<br />

# Challenge 205 Throwing Darts

My solution -> *[205_throwing_darts](205_throwing_darts.py)*

## **_Task condition:_**

You've just recently been hired to calculate scores for a `Dart Board` game!

Scoring specifications:

- `0` points - radius above `10`
- `5` points - radius between `5` and `10` inclusive
- `10` points - radius less than `5`

**If all radii are less than 5, award `100` BONUS POINTS!**

Write a function that accepts an array of radii (can be integers and/or floats), and returns a total score using the above specification.

An empty array should return `0`.

```
score_throws( [1, 5, 11] )    =>  15
score_throws( [15, 20, 30] )  =>  0
score_throws( [1, 2, 3, 4] )  =>  140
```

### **_Examples_**

```
Input: score_throws([1, 5, 11]) => Output: 15

Input: score_throws([15, 20, 30, 31, 32, 44, 100]) => Output: 0

Input: score_throws([1, 2, 3, 4]) => Output: 140

Input: score_throws([]) => Output: 0

Input: score_throws([1, 2, 3, 4, 5, 6, 7, 8, 9]) => Output: 65

Input: score_throws([0, 5, 10, 10.5, 4.5]) => Output: 30

Input: score_throws([1]) => Output: 110

Input: score_throws([21, 10, 10]) => Output: 10

Input: score_throws([5, 5, 5, 5]) => Output: 20

Input: score_throws([4.9, 5.1]) => Output: 15
```

#

<br />

# Challenge 206 Integer depth

My solution -> *[206_integer_depth](206_integer_depth.py)*

## **_Task condition:_**

The `depth` of an integer `n` is defined to be how many multiples of `n` it is necessary to compute before all `10` digits have appeared at least once in some multiple.

```
let see n = 42

Multiple         value         digits     comment
42*1              42            2,4 
42*2              84             8         4 existed
42*3              126           1,6        2 existed
42*4              168            -         all existed
42*5              210            0         2,1 existed
42*6              252            5         2 existed
42*7              294            9         2,4 existed
42*8              336            3         6 existed 
42*9              378            7         3,8 existed
```

Looking at the above table under `digits` column you can find all the digits from `0` to `9`, Hence it required `9` multiples of `42` to get all the digits. So the depth of `42` is `9`. Write a function which computes the depth of its integer argument. Only strictly positive integers will be passed as an input.

### **_Examples_**

```
Input: compute_depth(8) => Output: 12

Input: compute_depth(13) => Output: 8

Input: compute_depth(7) => Output: 10

Input: compute_depth(25) => Output: 36

Input: compute_depth(42) => Output: 9

Input: compute_depth(1) => Output: 10
```

#

<br />

# Challenge 207 Rainfall

My solution -> *[207_rainfall](207_rainfall.py)*

## **_Task condition:_**

`data` is string with rainfall records of a few cities for months from January to December. The records of towns are separated by `\n`. The name of each town is followed by `:`.

**Task:**

- function: `mean(town, strng)` should return the average of rainfall for the city `town` and the `strng` `data`.
- function: `variance(town, strng)` should return the variance of rainfall for the city `town` and the `strng` `data`.

```
mean("London", data), 51.19(9999999999996) 
variance("London", data), 57.42(833333333374)
```

**Notes:**

- If functions `mean` or `variance` have as parameter `town` a city which has no records return -1.
- Don't truncate or round: the tests will pass if `abs(your_result - test_result) <= 1e-2`.
- Shell
   1. Shell tests only variance.
   2. In "function "variance" $1 is "data", $2 is "town".
- A ref: *[http://www.mathsisfun.com/data/standard-deviation.html](http://www.mathsisfun.com/data/standard-deviation.html)*
- `data` is adapted from: *[http://www.worldclimate.com](http://www.worldclimate.com)*

### **_Examples_**

```
data = """Rome:Jan 81.2,Feb 63.2,Mar 70.3,Apr 55.7,May 53.0,Jun 36.4,Jul 17.5,Aug 27.5,Sep 60.9,Oct 117.7,Nov 111.0,Dec 97.9
London:Jan 48.0,Feb 38.9,Mar 39.9,Apr 42.2,May 47.3,Jun 52.1,Jul 59.5,Aug 57.2,Sep 55.4,Oct 62.0,Nov 59.0,Dec 52.9
Paris:Jan 182.3,Feb 120.6,Mar 158.1,Apr 204.9,May 323.1,Jun 300.5,Jul 236.8,Aug 192.9,Sep 66.3,Oct 63.3,Nov 83.2,Dec 154.7
NY:Jan 108.7,Feb 101.8,Mar 131.9,Apr 93.5,May 98.8,Jun 93.6,Jul 102.2,Aug 131.8,Sep 92.0,Oct 82.3,Nov 107.8,Dec 94.2
Vancouver:Jan 145.7,Feb 121.4,Mar 102.3,Apr 69.2,May 55.8,Jun 47.1,Jul 31.3,Aug 37.0,Sep 59.6,Oct 116.3,Nov 154.6,Dec 171.5
Sydney:Jan 103.4,Feb 111.0,Mar 131.3,Apr 129.7,May 123.0,Jun 129.2,Jul 102.8,Aug 80.3,Sep 69.3,Oct 82.6,Nov 81.4,Dec 78.2
Bangkok:Jan 10.6,Feb 28.2,Mar 30.7,Apr 71.8,May 189.4,Jun 151.7,Jul 158.2,Aug 187.0,Sep 319.9,Oct 230.8,Nov 57.3,Dec 9.4
Tokyo:Jan 49.9,Feb 71.5,Mar 106.4,Apr 129.2,May 144.0,Jun 176.0,Jul 135.6,Aug 148.5,Sep 216.4,Oct 194.1,Nov 95.6,Dec 54.4
Beijing:Jan 3.9,Feb 4.7,Mar 8.2,Apr 18.4,May 33.0,Jun 78.1,Jul 224.3,Aug 170.0,Sep 58.4,Oct 18.0,Nov 9.3,Dec 2.7
Lima:Jan 1.2,Feb 0.9,Mar 0.7,Apr 0.4,May 0.6,Jun 1.8,Jul 4.4,Aug 3.1,Sep 3.3,Oct 1.7,Nov 0.5,Dec 0.7"""

Input: mean("London", data) => Output: 51.199999999999996

Input: mean("Beijing", data) => Output: 52.416666666666664


Input: variance("London", data) => Output: 57.42833333333374

Input: variance("Beijing", data) => Output: 4808.37138888889
```

#

<br />

# Challenge 208 Where is my parent!?(cry)

My solution -> *[208_where_is_my_parent_cry](208_where_is_my_parent_cry.py)*

## **_Task condition:_**

Mothers arranged a dance party for the children in school. At that party, there are only mothers and their children. All are having great fun on the dance floor when suddenly all the lights went out. It's a dark night and no one can see each other. But you were flying nearby and you can see in the dark and have ability to teleport people anywhere you want.

**Legend:**

- Uppercase letters stands for mothers, lowercase stand for their children, i.e. `"A"` mother's children are `"aaaa"`.
- Function input: String contains only letters, uppercase letters are unique.

**Task:**

Place all people in alphabetical order where Mothers are followed by their children, i.e. `"aAbaBb" => "AaaBbb"`. 

### **_Examples_**

```
Input: find_children("abBA") => Output: "AaBb"

Input: find_children("AaaaaZazzz") => Output: "AaaaaaZzzz"

Input: find_children("CbcBcbaA") => Output: "AaBbbCcc"

Input: find_children("xXfuUuuF") => Output: "FfUuuuXx"

Input: find_children("") => Output: ""
```

#

<br />

# Challenge 209 Transform To Prime

My solution -> *[209_transform_to_prime](209_transform_to_prime.py)*

## **_Task condition:_**

Given a list of positive integers, determine the `minimum non-negative integer` that needs to be inserted so that the sum of all elements becomes a prime number.

**Notes**

- The list will always have `at least 2 elements`.
- All elements will be positive integers (`n > 0`).
- The list may contain duplicate values.
- The new sum must be the `closest prime number` that is `greater than or equal` to the current sum.

```
[3, 1, 2] ==> Should return 1  
Explanation: The sum is 6
The closest prime greater than or equal to 6 is 7
We need to add 1 to make the sum 7 (a prime)

[2, 12, 8, 4, 6] ==> Should return 5  
Explanation: The sum is 32
The closest prime greater than or equal to 32 is 37
We need to add 5 to make the sum 37 (a prime)

[50, 39, 49, 6, 17, 28] ==> Should return 2  
Explanation: The sum is 189
The closest prime greater than or equal to 189 is 191
We need to add 2 to make the sum 191 (a prime)
```

### **_Examples_**

```
Input: minimum_number([3, 1, 2]) => Output: 1

Input: minimum_number([5, 2]) => Output: 0

Input: minimum_number([1, 1, 1]) => Output: 0

Input: minimum_number([2, 12, 8, 4, 6]) => Output: 5

Input: minimum_number([50, 39, 49, 6, 17, 28]) => Output: 2
```

#

<br />

# Challenge 210 Duplicate Arguments

My solution -> *[210_duplicate_arguments](210_duplicate_arguments.py)*

## **_Task condition:_**

Complete the solution so that it returns `True` if it contains any duplicate argument values, and `False` otherwise. Any number of arguments may be passed into the function.

The arguments passed in will only be strings or numbers.

```
solution(1, 2, 3)             -->  False
solution(1, 2, 3, 2)          -->  True
solution("1", "2", "3", "2")  -->  True
```

### **_Examples_**

```
Input: solution(1, 2, 3, 1, 2) => Output: True

Input: solution() => Output: False

Input: solution(1, 1) => Output: True

Input: solution(1, 0) => Output: False

Input: solution("a", "b") => Output: False

Input: solution("a", "b", "a") => Output: True

Input: solution(1, 2, 42, 3, 4, 5, 42) => Output: True

Input: solution("a", "b", "c", "d") => Output: False

Input: solution("a", "b", "c", "d") => Output: False

Input: solution("a", "b", "c", "c") => Output: True

Input: solution("a", "b", "c", "d", "e", "f", "f", "b") => Output: True
```

#

<br />

# Challenge 211 How many pages in a book?

My solution -> *[211_how_many_pages_in_a_book](211_how_many_pages_in_a_book.py)*

## **_Task condition:_**

Every book has `n` pages with page numbers `1` to `n`. The summary is made by adding up the number of digits of all page numbers.

**Task**: Given the summary, find the number of pages n the book has.

If the input is `summary = 25`, then the output must be `n = 17`: The numbers `1` to `17` have `25` digits in total: `1234567891011121314151617`.

Be aware that you'll get enormous books having up to `100.000` pages.

All inputs will be valid.

### **_Examples_**

```
Input: amount_of_pages(5) => Output: 5

Input: amount_of_pages(25) => Output: 17

Input: amount_of_pages(1095) => Output: 401

Input: amount_of_pages(185) => Output: 97

Input: amount_of_pages(660) => Output: 256
```

#

<br />

# Challenge 212 first character that repeats

My solution -> *[212_first_character_that_repeats](212_first_character_that_repeats.py)*

## **_Task condition:_**

Find the first character that repeats in a string and return that character. If there is no such character, return `None`. Your function should be case-sensitive (`a` is not equivalent to `A`).

!!! This is not the same as finding the character that repeats first. !!! For example:

In `"translator"` you should return `"t"`, not `"a"`.

```
v      v  
translator
  ^   ^
```

While second `"a"` appears before second `"t"`, the first `"t"` is before the first `"a"`.

```
"tweet" => "t"
"like" => None
"translator" => "t"
```

### **_Examples_**

```
Input: first_dup("tweet") => Output: "t"

Input: first_dup("Ode to Joy") => Output: " "

Input: first_dup("ode to joy") => Output: "o"

Input: first_dup("bar") => Output: None

Input: first_dup("123123") => Output: "1"

Input: first_dup("!@#$!@#$") => Output: "!"

Input: first_dup("1a2b3a3c") => Output: "a"
```

#

<br />

# Challenge 213 Sum two arrays

My solution -> *[213_sum_two_arrays](213_sum_two_arrays.py)*

## **_Task condition:_**

Your task is to create a function called `sum_arrays()`, which takes two arrays consisting of integers, and returns the sum of those two arrays.

The twist is that (for example) `[3, 2, 9]` does not equal `3 + 2 + 9`, it would equal `"3" + "2" + "9"` converted to an integer for this task, meaning it would equal `329`. The output should be an array of the sum in a similar fashion to the input (for example, if the sum is `341`, you would return `[3, 4, 1]`). Examples are given below of what two arrays should return.

```
[3, 2, 9], [1, 2] --> [3, 4, 1]
[4, 7, 3], [1, 2, 3] --> [5, 9, 6]
[1], [5, 7, 6] --> [5, 7, 7]
```

If both arrays are empty, return an empty array.

In some cases, there will be an array containing a negative number as the first index in the array. In this case treat the whole number as a negative number. See below:

```
[3, 2, 6, 6], [-7, 2, 2, 8] --> [-3, 9, 6, 2] # 3266 + (-7228) = -3962
```

### **_Examples_**

```
Input: sum_arrays([3, 2, 9], [1, 2]) => Output: [3, 4, 1]

Input: sum_arrays([4, 7, 3], [1, 2, 3]) => Output: [5, 9, 6]

Input: sum_arrays([1], [5, 7, 6]) => Output: [5, 7, 7]

Input: sum_arrays([-3, 4, 2], [3, 4, 4]) => Output: [2]

Input: sum_arrays([], []) => Output: []

Input: sum_arrays([0], []) => Output: [0]

Input: sum_arrays([], [1, 2]) => Output: [1, 2]
```

#

<br />

# Challenge 214 Arrays Similar

My solution -> *[214_arrays_similar](214_arrays_similar.py)*

## **_Task condition:_**

Write a function that determines whether the passed in sequences are similar. Similar means they contain the same elements, and the same number of occurrences of elements.

```
arr1 = [1, 2, 2, 3, 4]
arr2 = [2, 1, 2, 4, 3]
arr3 = [1, 2, 3, 4]
arr4 = [1, 2, 3, "4"]
```

```
arrays_similar(arr1, arr2) # Should equal True
arrays_similar(arr2, arr3) # Should equal False
arrays_similar(arr3, arr4) # Should equal False
```

### **_Examples_**

```
Input: arrays_similar([1, 2, 2, 3, 4], [2, 1, 2, 4, 3]) => Output: True

Input: arrays_similar([2, 1, 2, 4, 3], [1, 2, 2, 3, 4]) => Output: True

Input: arrays_similar(["1", 1], [1, "1"]) => Output: True

Input: arrays_similar([2, 1, 2, 4, 3], [1, 1, 2]) => Output: False

Input: arrays_similar([1, 1, 2], [4, 3, 2, 1, 1]) => Output: False

Input: arrays_similar([1, 2, 2, 3], [3, 3, 2, 1]) => Output: False

Input: arrays_similar([1, 2], ["1", 2]) => Output: False

Input: arrays_similar(["1", 1], [1, 1]) => Output: False
```

#

<br />

# Challenge 215 More Zeros than Ones

My solution -> *[215_more_zeros_than_ones](215_more_zeros_than_ones.py)*

## **_Task condition:_**

Create a function which takes a string as input and returns an array containing the characters in the string whose binary representation of their ASCII code has more zeroes than ones.

The returned array must not contain duplicate characters. Only the first occurrence of each character in the input should be included, keeping the order of appearance.

All input will be valid strings of `length > 0`. Leading zeroes in binary should not be counted.

```
input = "abcdea"

characters = [
     "a",     "b",        "c",       "d",       "e",       "a"
]
ascii codes = [
    97,       98,         99,        100,       101,       97
]

binary = [
  0b1100001, 0b1100010, 0b1100011, 0b1100100, 0b1100101, 0b1100001
]

has more zeroes than ones = [
    true,      true,      false,     true,      false,      true
]

result = [
     "a",     "b",                   "d"                  // duplicate character
]

"DIGEST" --> ["D", "I", "E", "T"]
```

### **_Examples_**

```
Input: more_zeros("abcde") => Output: ["a", "b", "d"]

Input: more_zeros("thequickbrownfoxjumpsoverthelazydog") => Output: ["h", "b", "p", "a", "d"]

Input: more_zeros("THEQUICKBROWNFOXJUMPSOVERTHELAZYDOG") => Output: ["T", "H", "E", "Q", "I", "C", "B", "R", "F", "X", "J", "P", "L", "A", "D"]

Input: more_zeros("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890_") => Output: ["a", "b", "d", "h", "p", "A", "B", "C", "D", "E", "F", "H", "I", "J", "L", "P", "Q", "R", "T", "X", "0"]

Input: more_zeros("DIGEST") => Output: ["D", "I", "E", "T"]

Input: more_zeros("abcdabcd") => Output: ["a", "b", "d"]

Input: more_zeros("Forgiveness is the fragrance that the violet sheds on the heal that has crushed it") => Output: ["F", " ", "h", "a", "d"]
```

#

<br />

# Challenge 216 Clock in Mirror

My solution -> *[216_clock_in_mirror](216_clock_in_mirror.py)*

## **_Task condition:_**

Peter can see a clock in the mirror from the place he sits in the office. When he saw the clock shows `12:22`.

```
              ·············
          ·····    12     ·····
        ···11               1 ···
      ··                         ··
    ···                           ···
   ··10               ●           2 ··
   ·                 ●                ·
  ··                 ●               ··
  ·                 ●                 ·
  · 9               ◉•              3 ·
  ·                   ••              ·
  ··                    ••           ··
   ·                      •••        ·
   ·· 8                      ••   4 ··
    ···                        •  ··
      ··                         ··
        ··· 7               5 ···
          ·····     6     ·····
              ·············
```

He knows that the time is `11:38`.

```
              ·············
          ·····    12     ·····
        ···11               1 ···
      ··                         ··
    ···                           ···
   ··10            ●              2 ··
   ·               ●                 ·
  ··                ●                ··
  ·                 ●                 ·
  · 9               •◉              3 ·
  ·              •••                  ·
  ··           ••                    ··
   ·        •••                      ·
   ·· 8   •••                     4 ··
    ···                           ··
      ··                         ··
        ··· 7               5 ···
          ·····     6     ·····
              ·············
```

In the same manner:

- `05:25 --> 06:35`
- `01:50 --> 10:10`
- `11:58 --> 12:02`
- `12:01 --> 11:59`

Please complete the function `what_is_the_time(time_in_mirror)`, where `time_in_mirror` is the mirrored time (what Peter sees) as string.

Return the `real` time as a string.

Consider hours to be between `1 <= hour < 13`.

So there is no `00:20`, instead it is `12:20`.

There is no `13:20`, instead it is `01:20`.

### **_Examples_**

```
Input: what_is_the_time("06:35") => Output: "05:25"

Input: what_is_the_time("11:59") => Output: "12:01"

Input: what_is_the_time("12:02") => Output: "11:58"

Input: what_is_the_time("04:00") => Output: "08:00"

Input: what_is_the_time("06:00") => Output: "06:00"

Input: what_is_the_time("12:00") => Output: "12:00"
```

#

<br />

# Challenge 217 Emotional Sort ( ︶︿︶ )

My solution -> *[217_emotional_sort](217_emotional_sort.py)*

## **_Task condition:_**

You'll have to create a function that will return an array of `emotions` sorted. It has two parameters, the first parameter called will expect an `array` of emotions where an emotion will be one of the following:

- `:D` -> Super Happy
- `:)` -> Happy
- `:|` -> Normal
- `:(` -> Sad
- `T_T` -> Super Sad

Example of the array: `["T_T", ":D", ":|", ":)", ":("]`.

And the second parameter will expect a `boolean`. If this parameter is `True` then the order of the emotions will be descending (from `Super Happy` to `Super Sad`) if it's `False` then it will be ascending (from `Super Sad` to `Super Happy`).

Example if order is `True` with the above array: `[":D", ":)", ":|", ":(", "T_T"]`.

- Super Happy -> Happy -> Normal -> Sad -> Super Sad

If order is `False`: `["T_T", ":(", ":|", ":)", ":D"]`.

- Super Sad -> Sad -> Normal -> Happy -> Super Happy

```
array: [":D", ":|", ":)", ":(", ":D"]
order: true 
should return [":D", ":D", ":)", ":|", ":("]

array: [":D", ":|", ":)", ":(", ":D"]
order: false
should return [":(", ":|", ":)", ":D", ":D"]
```

More in test cases!

### **_Examples_**

```
Input: sort_emotions([":D", "T_T", ":D", ":("], True) => Output: [":D", ":D", ":(", "T_T"]

Input: sort_emotions(["T_T", ":D", ":(", ":("], True) => Output: [":D", ":(", ":(", "T_T"]

Input: sort_emotions([":)", "T_T", ":)", ":D", ":D"], True) => Output: [":D", ":D", ":)", ":)", "T_T"]

Input: sort_emotions([":D", "T_T", ":D", ":("], False) => Output: ["T_T", ":(", ":D", ":D"]

Input: sort_emotions(["T_T", ":D", ":(", ":("], False) => Output: ["T_T", ":(", ":(", ":D"]

Input: sort_emotions([":)", "T_T", ":)", ":D", ":D"], False) => Output: ["T_T", ":)", ":)", ":D", ":D"]

Input: sort_emotions([], False) => Output: []

Input: sort_emotions([], True) => Output: []
```

**_NOTES:_**

- The array could be empty, in that case return the same empty array `¯\_( ツ )_/¯`.
- All emotions will be valid.

#

<br />

# Challenge 218 Find the unique number

My solution -> *[218_find_the_unique_number](218_find_the_unique_number.py)*

## **_Task condition:_**

Complete the function which returns the only unique number from an array.

All numbers in the unsorted array are present twice, except the one you have to find. The numbers are always valid integer values between `1` and `2147483647`, so no need for type and error checking. The array contains at least one number and may contain millions of numbers. So make sure your solution is optimized for speed.

```
[1, 8, 4, 4, 6, 1, 8]  -->  6
```

### **_Examples_**

```
Input: find_unique([1, 8, 4, 4, 6, 1, 8]) => Output: 6

Input: find_unique([517540064, 517540064, 2110375128]) => Output: 2110375128

Input: find_unique([1268909776, 1479009547, 1268909776, 1479009547, 8752444]) => Output: 8752444

Input: find_unique(list(range(1, 1_000_000))*2 + [1234567]) => Output: 1234567
```

#

<br />

# Challenge 219 Crack the PIN

My solution -> *[219_crack_the_pin](219_crack_the_pin.py)*

## **_Task condition:_**

Given is a `md5` hash of a `five digits` long `PIN`. It is given as string. Md5 is a function to hash your password: `"password123" ===> "482c811da5d5b4bc6d497ffa98491e38"`.

Why is this useful? Hash functions like `md5` can create a hash from string in a short time and it is impossible to find out the password, if you only got the hash. The only way is cracking it, means try every combination, hash it and compare it with the hash you want to crack. (There are also other ways of attacking `md5` but that's another story). Every Website and OS is storing their passwords as hashes, so if a hacker gets access to the database, he can do nothing, as long the password is safe enough.

*[What is a hash?](https://en.wikipedia.org/wiki/Hash_function#:~:text=A%20hash%20function%20is%20any,table%20called%20a%20hash%20table.)*

*[What is md5?](https://en.wikipedia.org/wiki/MD5)*

**Note**: Many languages have build in tools to hash md5. If not, you can write your own `md5` function or google for an example.

Your task is to return the cracked `PIN` as string.

This is a little fun task, to show you, how weak `PINs` are and how important a bruteforce protection is, if you create your own login.

### **_Examples_**

```
Input: crack("827ccb0eea8a706c4c34a16891f84e7b") => Output: "12345"

Input: crack("86aa400b65433b608a9db30070ec60cd") => Output: "00078"
```

#

<br />

# Challenge 220 Count the divisible numbers

My solution -> *[220_count_the_divisible_numbers](220_count_the_divisible_numbers.py)*

## **_Task condition:_**

Complete the function that takes `3` numbers `x`, `y` and `k` (where `x ≤ y`), and returns the number of integers within the range `[x..y]` (both ends included) that are divisible by `k`.

More scientifically: `{ i : x ≤ i ≤ y, i mod k = 0 }`

Given `x = 6, y = 11, k = 2` the function should return `3`, because there are three numbers divisible by `2` between `6` and `11`: `6, 8, 10`

### **_Examples_**

```
Input: divisible_count(6, 11, 2) => Output: 3
```

**_NOTES:_**

- The test cases are very large. You will need a `O(log n)` solution or better to pass. (A `constant time` solution is possible.)

#

<br />

# Challenge 221 Even Fibonacci Sum

My solution -> *[221_even_fibonacci_sum](221_even_fibonacci_sum.py)*

## **_Task condition:_**

Give the summation of all even numbers in a `Fibonacci sequence` up to, but not including, the number passed to your function. Or, in other words, sum all the even `Fibonacci numbers` that are lower than the given number `n` (`n` is not the nth element of `Fibonacci sequence`) without including `n`.

The `Fibonacci sequence` is a series of numbers where the next value is the addition of the previous two values. The series starts with `0` and `1`:

`0 1 1 2 3 5 8 13 21...`

```
0 --> 0
33 --> 10
25997544 --> 19544084
```

### **_Examples_**

```
Input: even_fib(1) => Output: 0

Input: even_fib(2) => Output: 0

Input: even_fib(3) => Output: 2

Input: even_fib(5) => Output: 2

Input: even_fib(8) => Output: 2

Input: even_fib(10) => Output: 10

Input: even_fib(33) => Output: 10

Input: even_fib(25997544) => Output: 19544084
```

#

<br />

# Challenge 222 Who won the election?

My solution -> *[222_who_won_the_election](222_who_won_the_election.py)*

## **_Task condition:_**

In democracy we have a lot of elections. For example, we have to vote for a class representative in school, for a new parliament or a new government.

Usually, we vote for a candidate, i.e. a set of eligible candidates is given. This is done by casting a ballot into a ballot-box. After that, it must be counted how many ballots (= votes) a candidate got.

A candidate will win this election if he has the *[absolute majority](https://en.wikipedia.org/wiki/Supermajority#Majority_of_the_entire_membership)*.

Return the name of the winner. If there is no winner, return `None`.

There are no given candidates. An elector can vote for anyone. Each ballot contains only one name and represents one vote for this name. A name is an arbitrary string, e.g. `"A"`, `"B"`, or `"XJDHD"`. There are no spoiled ballots.

The ballot-box is represented by an unsorted list of names. Each entry in the list corresponds to one vote for this name. You do not know the names in advance (because there are no candidates).

A name wins the election if it gets more than `n / 2` votes (`n = number` of all votes, i.e. the size of the given list).

```
# 3 votes for "A", 2 votes for "B"  -->  "A" wins the election
["A", "A", "A", "B", "B"]  -->  "A"

# 2 votes for "A", 2 votes for "B"  -->  no winner
["A", "A", "B", "B"]  -->  None

# 1 vote for each name --> no winner
["A", "B", "C", "D"]  -->  None

# 3 votes for "A", 2 votes for "B", 1 vote for "C"  -->  no winner, as "A" does not have more than n / 2 = 3 votes
["A", "A", "A", "B", "B", "C"] -->  None
```

### **_Examples_**

```
Input: get_winner(("A")) => Output: "A"

Input: get_winner(("A", "A", "A", "B", "B", "B", "A")) => Output: "A"

Input: get_winner(("A", "A", "A", "B", "B", "B")) => Output: None

Input: get_winner(("A", "A", "A", "B", "C", "B")) => Output: None

Input: get_winner(("A", "A", "B", "B", "C")) => Output: None
```

**_NOTES:_**

- Please keep in mind the list of votes can be large (`n <= 1 200 000`). The given list is immutable, i.e. you cannot modify the list (otherwise this could lead to vote rigging).

#

<br />

# Challenge 223 Ranking System

My solution -> *[223_ranking_system](223_ranking_system.py)*

## **_Task condition:_**

You are given an array of unique numbers. The numbers represent points. The higher the number the higher the points.

In the array `[1, 3, 2]`, `3` is the highest point value so it gets `1st` place. `2` is the second highest so it gets `second` place. `1` is the `3rd` highest so it gets `3rd` place.

Your task is to return an array giving each number its rank in the array.

```
                                Input 	-->  Output
                            [1, 3, 2] 	-->  [3, 1, 2]
                      [1, 2, 3, 4, 5] 	-->  [5, 4, 3, 2, 1]
                      [3, 4, 1, 2, 5] 	-->  [3, 2, 5, 4, 1]
                 [10, 20, 40, 50, 30] 	-->  [5, 4, 2, 1, 3]
                              [1, 10] 	-->  [2, 1]
[22, 33, 18, 9, 110, 4, 1, 88, 6, 50] 	-->  [5, 4, 6, 7, 1, 9, 10, 2, 8, 3]
```

### **_Examples_**

```
Input: rankings([1, 3, 2]) => Output: [3, 1, 2]

Input: rankings([1, 2, 3, 4, 5]) => Output: [5, 4, 3, 2, 1]

Input: rankings([3, 4, 1, 2, 5]) => Output: [3, 2, 5, 4, 1]

Input: rankings([10, 20, 40, 50, 30]) => Output: [5, 4, 2, 1, 3]

Input: rankings([1, 10]) => Output: [2, 1]

Input: rankings([22, 33, 18, 9, 110, 4, 1, 88, 6, 50]) => Output: [5, 4, 6, 7, 1, 9, 10, 2, 8, 3]
```

#

<br />

# Challenge 224 Get n first prime numbers

My solution -> *[224_get_n_first_prime_numbers](224_get_n_first_prime_numbers.py)*

## **_Task condition:_**

Write a function that returns a list of n first prime numbers.

### **_Examples_**

```
Input: get_primes(1) => Output: [2]

Input: get_primes(2) => Output: [2, 3]

Input: get_primes(3) => Output: [2, 3, 5]
```

#

<br />

# Challenge 225 Most Frequent Weekdays

My solution -> *[225_most_frequent_weekdays](225_most_frequent_weekdays.py)*

## **_Task condition:_**

What is your favourite day of the week? Check if it's the most frequent day of the week in the year.

You are given a year as integer (e. g. `2001`). You should return the most frequent day(s) of the week in that year. The result has to be a list of days sorted by the order of days in week (e. g. `['Monday', 'Tuesday']`, `['Saturday', 'Sunday']`, `['Monday', 'Sunday']`). Week starts with `Monday`.

**Input**: Year as an int.

**Output**: The list of most frequent days sorted by the order of days in week (`from Monday to Sunday`).

**Preconditions**:

- Week starts on `Monday`.
- Year is between `1583` and `4000`.
- Calendar is `Gregorian`.

```
* 2427 -> ['Friday']
* 2185 -> ['Saturday']
* 2860 -> ['Thursday', 'Friday']
```

### **_Examples_**

```
Input: most_frequent_days(2427) => Output: ["Friday"]

Input: most_frequent_days(2185) => Output: ["Saturday"]

Input: most_frequent_days(1770) => Output: ["Monday"]

Input: most_frequent_days(1785) => Output: ["Saturday"]

Input: most_frequent_days(1984) => Output: ["Monday", "Sunday"]

Input: most_frequent_days(2000) => Output: ["Saturday", "Sunday"]
```

#

<br />

# Challenge 226 Numericals of a String

My solution -> *[226_numericals_of_a_string](226_numericals_of_a_string.py)*

## **_Task condition:_**

You are given an input string.

For each symbol in the string if it's the first character occurrence, replace it with a `'1'`, else replace it with the amount of times you've already seen it.

```
input   =  "Hello, World!"
result  =  "1112111121311"

input   =  "aaaaaaaaaaaa"
result  =  "123456789101112"
```

There might be some non-ascii characters in the string.

Take note of performance.

### **_Examples_**

```
Input: numericals("Hello, World!") => Output: "1112111121311"

Input: numericals("Hello, World! It's me, JomoPipi!") => Output: "11121111213112111131224132411122"

Input: numericals("hello hello") => Output: "11121122342"

Input: numericals("Hello") => Output: "11121"

Input: numericals("aaaaaaaaaaaa") => Output: "123456789101112"
```

#

<br />

# Challenge 227 Who has the most money?

My solution -> *[227_who_has_the_most_money](227_who_has_the_most_money.py)*

## **_Task condition:_**

You're going on a trip with some students and it's up to you to keep track of how much money each Student has. A student is defined like this:

```
class Student:
    def __init__(self, name, fives, tens, twenties):
        self.name = name
        self.fives = fives
        self.tens = tens
        self.twenties = twenties
```

As you can tell, each Student has some `fives`, `tens`, and `twenties`. Your job is to return the name of the student with the most money. If every student has the same amount, then return `"all"`.

### **_Examples_**

```
phil = Student("Phil", 2, 2, 1)
cam = Student("Cameron", 2, 2, 0)
geoff = Student("Geoff", 0, 3, 0)

Input: most_money([cam, geoff, phil]) => Output: "Phil"

Input: most_money([cam, geoff]) => Output: "all"

Input: most_money([geoff]) => Output: "Geoff"
```

**_NOTES:_**

- Each student will have a unique name.
- There will always be a clear winner: either one person has the most, or everyone has the same amount.
- If there is only one student, then that student has the most money.

#

<br />

# Challenge 228 All Star Code Challenge #15 - Text Scrolling Machine

My solution -> *[228_all_star_code_challenge_15_text_scrolling_machine](228_all_star_code_challenge_15_text_scrolling_machine.py)*

## **_Task condition:_**

Your family runs a shop and have just brought a *[Scrolling Text Machine](http://3.imimg.com/data3/RP/IP/MY-2369478/l-e-d-multicolour-text-board-250x250.jpg)* to help get some more business.

The scroller works by replacing the current text string with a similar text string, but with the first letter shifted to the end; this simulates movement.

Your father is far too busy with the business to worry about such details, so, naturally, he's making you come up with the text strings.

Create a function that accepts a string argument and returns an array of strings with each letter from the input string being rotated to the end.

```
"Hello" --> ["elloH", "lloHe", "loHel", "oHell", "Hello"]
```

### **_Examples_**

```
Input: rotate("Hello") => Output: ["elloH", "lloHe", "loHel", "oHell", "Hello"]

Input: rotate(" ") => Output: [" "]

Input: rotate("") => Output: []

Input: rotate("123") => Output: ["231", "312", "123"]
```

**_NOTES:_**

- The original string should be included in the output array.
- The order matters. Each element of the output array should be the rotated version of the previous element.
- The output array SHOULD be the same length as the input string.
- The function should return an empty array with an empty string ('') as input.

#

<br />

# Challenge 229 Simple Fun #79: Delete a Digit

My solution -> *[229_simple_fun_79_delete_a_digit](229_simple_fun_79_delete_a_digit.py)*

## **_Task condition:_**

Given an integer `n`, find the maximal number you can obtain by deleting exactly one digit of the given number.

For `n = 152`, the output should be `52`;

For `n = 1001`, the output should be `101`.

**Input/Output**

- `[input]` integer `n`
- Constraints: `10 ≤ n ≤ 1000000`.
- `[output]` an integer

### **_Examples_**

```
Input: delete_digit(152) => Output: 52

Input: delete_digit(1001) => Output: 101

Input: delete_digit(10) => Output: 1
```

#

<br />

# Challenge 230 Round by 0.5 steps

My solution -> *[230_round_by_0_5_steps](230_round_by_0_5_steps.py)*

## **_Task condition:_**

Round any given number to the closest 0.5 step

I.E.

```
solution(4.2) = 4
solution(4.3) = 4.5
solution(4.6) = 4.5
solution(4.8) = 5
```

Round up if number is as close to previous and next 0.5 steps.

```
solution(4.75) == 5
```

### **_Examples_**

```
Input: solution(4.2) => Output: 4

Input: solution(4.25) => Output: 4.5

Input: solution(4.4) => Output: 4.5

Input: solution(4.6) => Output: 4.5

Input: solution(4.75) => Output: 5

Input: solution(4.8) => Output: 5
```

#

<br />

# Challenge 231 Coding Meetup #15 - Higher-Order Functions Series - Find the odd names

My solution -> *[231_coding_meetup_15_higher_order_functions_series_find_the_odd_names](231_coding_meetup_15_higher_order_functions_series_find_the_odd_names.py)*

## **_Task condition:_**

You will be given an array of objects representing data about developers who have signed up to attend the next coding meetup that you are organising.

Given the following input array:

```
list1 = [
  { firstName: "Aba", lastName: "N.", country: "Ghana", continent: "Africa", age: 21, language: "Python" },
  { firstName: "Abb", lastName: "O.", country: "Israel", continent: "Asia", age: 39, language: "Java" }
]
```

Write a function that when executed as `find_odd_names(list1)` returns only the developers where if you add the ASCII representation of all characters in their first names, the result will be an odd number:

```
[
  { firstName: "Abb", lastName: "O.", country: "Israel", continent: "Asia", age: 39, language: "Java" }
]
```

Explanation of the above:

- Sum of ASCII codes of letters in "Aba" is: `65 + 98 + 97 = 260` which is an even number.
- Sum of ASCII codes of letters in "Abb" is: `65 + 98 + 98 = 261` which is an odd number.

### **_Examples_**

```
list1 = [
    {"firstName": "Aba", "lastName": "N.", "country": "Ghana", "continent": "Africa", "age": 21, "language": "Python"},
    {"firstName": "Abb", "lastName": "O.", "country": "Israel", "continent": "Asia", "age": 39, "language": "Java"}
]

list2 = [
    {"firstName": "Aba", "lastName": "N.", "country": "Ghana", "continent": "Africa", "age": 21, "language": "Python"},
]

Input: find_odd_names(list1) => Output: [{"firstName": "Abb", "lastName": "O.", "country": "Israel", "continent": "Asia", "age": 39, "language": "Java"}]

Input: find_odd_names(list2) => Output: []
```

**_NOTES:_**

- Preserve the order of the original list.
- Return an empty array `[]` if there is no developer with an `"odd"` name.
- The input array and first names will always be valid and formatted as in the example above.

#

<br />

# Challenge 232 What's A Name In?

My solution -> *[232_whats_a_name_in](232_whats_a_name_in.py)*

## **_Task condition:_**

What's in a name?

...Or rather, what's a name in? For us, a particular string is where we are looking for a name.

Write a function, taking two strings in parameter, that tests whether or not the first string contains all of the letters of the second string, in order.

The function should return `True` if that is the case, and else `False`. Letter comparison should be `case-INsensitive`.

```
    "Across the rivers", "chris" --> true
      ^      ^  ^^   ^
      c      h  ri   s
                
    Contains all of the letters in "chris", in order.
----------------------------------------------------------
    "Next to a lake", "chris" --> false

    Contains none of the letters in "chris".
--------------------------------------------------------------------
    "Under a sea", "chris" --> false
         ^   ^
         r   s

    Contains only some of the letters in "chris".
--------------------------------------------------------------------
    "A crew that boards the ship", "chris" --> false
       cr    h              s i
       cr                h  s i  
       c     h      r       s i
                 ...
          
    Contains all of the letters in "chris", but not in order.
--------------------------------------------------------------------
    "A live son", "Allison" --> false
     ^ ^^   ^^^
     A li   son
            
    Contains all of the correct letters in "Allison", in order, but not enough of all of them (missing an 'l').
```

### **_Examples_**

```
Input: name_in_str("Across the rivers", "chris") => Output: True

Input: name_in_str("Next to a lake", "chris") => Output: False

Input: name_in_str("Under a sea", "chris") => Output: False

Input: name_in_str("A crew that boards the ship", "chris") => Output: False

Input: name_in_str("A live son", "Allison") => Output: False

Input: name_in_str("Just enough nice friends", "Jennifer") => Output: False

Input: name_in_str("thomas", "Thomas") => Output: True

Input: name_in_str("pippippi", "Pippi") => Output: True

Input: name_in_str("pipipp", "Pippi") => Output: False

Input: name_in_str("ppipip", "Pippi") => Output: False
```

#

<br />

# Challenge 233 Split and then add both sides of an array together.

My solution -> *[233_split_and_then_add_both_sides_of_an_array_together](233_split_and_then_add_both_sides_of_an_array_together.py)*

## **_Task condition:_**

You will receive an array as parameter that contains `1 or more` integers and a number `n`.

Here is a little visualization of the process:

- **Step 1**: Split the array in two:

```
[1, 2, 5, 7, 2, 3, 5, 7, 8]
      /            \
[1, 2, 5, 7]    [2, 3, 5, 7, 8]
```

- **Step 2**: Put the arrays on top of each other:

```
   [1, 2, 5, 7]
[2, 3, 5, 7, 8]
```

- **Step 3**: Add them together:

```
[2, 4, 7, 12, 15]
```

Repeat the above steps `n` times or until there is only one number left, and then return the array.

```
Input: arr=[4, 2, 5, 3, 2, 5, 7], n=2


Round 1
-------
step 1: [4, 2, 5]  [3, 2, 5, 7]

step 2:    [4, 2, 5]
        [3, 2, 5, 7]

step 3: [3, 6, 7, 12]


Round 2
-------
step 1: [3, 6]  [7, 12]

step 2:  [3,  6]
         [7, 12]

step 3: [10, 18]


Result: [10, 18]
```

### **_Examples_**

```
Input: split_and_add([1, 2, 3, 4, 5], 2) => Output: [5, 10]

Input: split_and_add([1, 2, 3, 4, 5], 3) => Output: [15]

Input: split_and_add([15], 3) => Output: [15]

Input: split_and_add([32, 45, 43, 23, 54, 23, 54, 34], 2) => Output: [183, 125]

Input: split_and_add([32, 45, 43, 23, 54, 23, 54, 34], 0) => Output: [32 ,45, 43, 23, 54, 23, 54, 34]

Input: split_and_add([3, 234, 25, 345, 45, 34, 234, 235, 345], 3) => Output: [305, 1195]

Input: split_and_add([3, 234, 25, 345, 45, 34, 234, 235, 345, 34, 534, 45, 645, 645, 645, 4656, 45, 3], 4) => Output: [1040, 7712]

Input: split_and_add([23, 345, 345, 345, 34536, 567, 568, 6, 34536, 54, 7546, 456], 20) => Output: [79327]
```

#

<br />

# Challenge 234 Braking well

My solution -> *[234_braking_well](234_braking_well.py)*

## **_Task condition:_**

Braking distance `d1` is the distance a vehicle will go from the point when it brakes to when it comes to a complete stop. It depends on the original speed `v` and on the coefficient of friction `mu` between the tires and the road surface.

The `braking distance` is one of two principal components of the `total stopping distance`. The other component is the `reaction distance`, which is the `product` of the `speed` and the `perception-reaction time` of the driver.

The kinetic energy `E` is `0.5*m*v**2`, the work `W` given by braking is `mu*m*g*d1`. Equalling `E` and `W` gives the braking distance: `d1 = v*v / (2*mu*g)` where `g` is the gravity of Earth and `m` the vehicle's mass.

We have `v` in `km per hour`, `g` as `9.81 m/s/s` and in the following we suppose that the `reaction time` is constant and equal to `1 s`. The coefficient `mu` is dimensionless.

Tasks:

- The first one is to calculate the `total stopping distance` in `meters` given `v`, `mu` (and the reaction time `t = 1`).

`dist(v, mu) -> d = total stopping distance`

- The second task is to calculate `v` in `km per hour` knowing `d` in `meters` and `mu` with the supposition that the reaction time is still `t = 1`.

`speed(d, mu) -> v such that dist(v, mu) = d`

```
dist(100, 0.7) -> 83.9598760937531

speed(83.9598760937531, 0.7) -> 100.0
```

### **_Examples_**

```
Input: dist(144, 0.3) => Output: 311.83146449201496

Input: dist(92, 0.5) => Output: 92.12909477605366

Input: dist(142, 0.2) => Output: 435.94398509960854

Input: dist(96, 0.2) => Output: 207.8876429946766


Input: speed(159, 0.8) => Output: 153.79671564846308

Input: speed(164, 0.7) => Output: 147.91115701756493

Input: speed(153, 0.7) => Output: 142.14404997566152

Input: speed(88, 0.9) => Output: 113.64202099481099
```

**_NOTES:_**

- Remember to convert the velocity from `km/h` to `m/s` or from `m/s` to `km/h` when necessary.
- Don't forget the reaction time t: `t = 1`.
- Don't truncate or round your results.

#

<br />

# Challenge 235 Sum of prime-indexed elements

My solution -> *[235_sum_of_prime_indexed_elements](235_sum_of_prime_indexed_elements.py)*

## **_Task condition:_**

In this task, you will be given an integer array and your task is to return the sum of elements occupying prime-numbered indices.

The first element of the array is at index `0`.

### **_Examples_**

```
Input: total([]) => Output: 0

Input: total([1, 2, 3, 4]) => Output: 7

Input: total([1, 2, 3, 4, 5, 6]) => Output: 13

Input: total([1, 2, 3, 4, 5, 6, 7, 8]) => Output: 21

Input: total([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]) => Output: 21

Input: total([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]) => Output: 33

Input: total([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) => Output: 47
```

#

<br />

# Challenge 236 The latest clock

My solution -> *[236_the_latest_clock](236_the_latest_clock.py)*

## **_Task condition:_**

Write a function which receives `4` digits and returns the latest time of day that can be built with those digits.

The time should be in `HH:MM` format.

```
digits: 1, 9, 8, 3 => result: "19:38"
digits: 9, 1, 2, 5 => result: "21:59" (19:25 is also a valid time, but 21:59 is later)
```

### **_Examples_**

```
Input: latest_clock(1, 9, 8, 3) => Output: "19:38"

Input: latest_clock(9, 1, 2, 5) => Output: "21:59"
```

**_NOTES:_**

- Result should be a valid `24-hour` time, between `00:00` and `23:59`.
- Only inputs which have valid answers are tested.

#

<br />

# Challenge 237 The Shell Game

My solution -> *[237_the_shell_game](237_the_shell_game.py)*

## **_Task condition:_**

"The Shell Game" involves cups upturned on a playing surface, with a ball placed underneath one of them. The index of the cups are swapped around multiple times. After that the players will try to find which cup contains the ball.

Your task is as follows. Given the cup that the ball starts under, and list of swaps, return the location of the ball at the end. Cups are given like list indices.

For example, given the starting position `0` and the swaps `[(0, 1), (1, 2), (1, 0)]`:

- The first swap moves the ball from `0` to `1`.
- The second swap moves the ball from `1` to `2`.
- The final swap doesn't affect the position of the ball.

So

```
(start = 0, swaps = [(0, 1), (2, 1), (0, 1)]) --> 2
```

There will always be at least two cups. You can assume all swaps are valid, and involve two distinct indices.

### **_Examples_**

```
Input: find_the_ball(5, []) => Output: 5

Input: find_the_ball(0, [(0, 1), (2, 1), (0, 1)]) => Output: 2
```

#

<br />

# Challenge 238 Organise duplicate numbers in list

My solution -> *[238_organise_duplicate_numbers_in_list](238_organise_duplicate_numbers_in_list.py)*

## **_Task condition:_**

Sam is an avid collector of numbers. Every time he finds a new number he throws it on the top of his number-pile. Help Sam organise his collection so he can take it to the International Number Collectors Conference in Cologne.

Given an array of numbers, your function should return an array of arrays, where each subarray contains all the duplicates of a particular number. Subarrays should be in the same order as the first occurence of the number they contain:

```
group([3, 2, 6, 2, 1, 3])
>>> [[3, 3], [2, 2], [6], [1]]
```

Assume the input is always going to be an array of numbers. If the input is an empty array, an empty array should be returned.

### **_Examples_**

```
Input: group([3, 2, 6, 2, 1, 3]) => Output: [[3, 3], [2, 2], [6], [1]]

Input: group([3, 2, 6, 2]) => Output: [[3], [2, 2], [6]]

Input: group([]) => Output: []

Input: group([1, 100, 4, 2, 4]) => Output: [[1], [100], [4, 4], [2]]

Input: group([-1, 1, -1]) => Output: [[-1, -1], [1]]
```

#

<br />

# Challenge 239 Duplicates. Duplicates Everywhere.

My solution -> *[239_duplicates_duplicates_everywhere](239_duplicates_duplicates_everywhere.py)*

## **_Task condition:_**

You are given a table, in which every key is a stringified number, and each corresponding value is an array of characters, e.g.

```
{
  "1": ["A", "B", "C"],
  "2": ["A", "B", "D", "A"],
}
```

Create a function that returns a table with the same keys, but each character should appear only once among the value-arrays, e.g.

```
{
  "1": ["C"],
  "2": ["A", "B", "D"],
}
```

### Rules

- Whenever two keys share the same character, they should be compared numerically, and the larger key will keep that character. That's why in the example above the array under the key `"2"` contains `"A"` and `"B"`, as `2 > 1`.
- If duplicate characters are found in the same array, the first occurance should be kept.

### **_Examples_**

```
a = {
    "1": ["A", "B", "C"],
    "2": ["A", "B", "D", "A"]
}
res_a = {
    "1": ["C"],
    "2": ["A", "B", "D"]
}
Input: remove_duplicate_ids(a) => Output: res_a

b = {
    "1": ["C", "F", "G"],
    "2": ["A", "B", "C"],
    "3": ["A", "B", "D"]
}
res_b = {
    "1": ["F", "G"],
    "2": ["C"],
    "3": ["A", "B", "D"]
}
Input: remove_duplicate_ids(b) => Output: res_b

c = {
    "1": ["A"],
    "2": ["A"],
    "3": ["A"]
}
res_c = {
    "1": [],
    "2": [],
    "3": ["A"]
}
Input: remove_duplicate_ids(c) => Output: res_c

d = {
    "432": ["A", "A", "B", "D"],
    "53": ["L", "G", "B", "C"],
    "236": ["L", "A", "X", "G", "H", "X"],
    "11": ["P", "R", "S", "D"]
}
res_d = {
    "11": ["P", "R", "S"],
    "53": ["C"],
    "236": ["L", "X", "G", "H"],
    "432": ["A", "B", "D"]
}
Input: remove_duplicate_ids(d) => Output: res_d
```

#

<br />

# Challenge 240 Sort My Animals

My solution -> *[240_sort_my_animals](240_sort_my_animals.py)*

## **_Task condition:_**

Consider the following class:

```
class Animal:
    def __init__(self, name, number_of_legs):
        self.name = name
        self.number_of_legs = number_of_legs
```

Write a method that accepts a list of objects of type Animal, and returns a new list. The new list should be a copy of the original list, sorted first by the animal's number of legs, and then by its name.

If an empty list is passed in, it should return an empty list back.

### **_Examples_**

```
animals = [
    Animal("Cat", 4),
    Animal("Snake", 0),
    Animal("Dog", 4),
    Animal("Centipede", 50),
    Animal("Human", 2),
    Animal("Bird", 2),
    Animal("Cow", 4),
    Animal("Ant", 6)
]

Input: sort_animals(animals)[0].name => Output: "Snake"
Input: sort_animals(animals)[0].number_of_legs => Output: 0

Input: sort_animals(animals)[1].name => Output: "Bird"
Input: sort_animals(animals)[1].number_of_legs => Output: 2

Input: sort_animals(animals)[2].name => Output: "Human"
Input: sort_animals(animals)[2].number_of_legs => Output: 2

Input: sort_animals(animals)[3].name => Output: "Cat"
Input: sort_animals(animals)[3].number_of_legs => Output: 4

Input: sort_animals(animals)[4].name => Output: "Cow"
Input: sort_animals(animals)[4].number_of_legs => Output: 4

Input: sort_animals(animals)[5].name => Output: "Dog"
Input: sort_animals(animals)[5].number_of_legs => Output: 4

Input: sort_animals(animals)[6].name => Output: "Ant"
Input: sort_animals(animals)[6].number_of_legs => Output: 6

Input: sort_animals(animals)[7].name => Output: "Centipede"
Input: sort_animals(animals)[7].number_of_legs => Output: 50
```

#

<br />

# Challenge 241 Turn String Input into Hash

My solution -> *[241_turn_string_input_into_hash](241_turn_string_input_into_hash.py)*

## **_Task condition:_**

Please write a function that will take a string as input and return a hash. The string will be formatted as such. The key will always be a symbol and the value will always be an integer:

```
"a=1, b=2, c=3, d=4"
```

This string should return a hash that looks like:

```
{"a": 1, "b": 2, "c": 3, "d": 4}
```

### **_Examples_**

```
Input: str_to_hash("a=1, b=2, c=3, d=4") => Output: {"a": 1, "b": 2, "c": 3, "d": 4}

Input: str_to_hash("") => Output: {}
```

#

<br />

# Challenge 242 Upside down numbers

My solution -> *[242_upside_down_numbers](242_upside_down_numbers.py)*

## **_Task condition:_**

Consider the numbers `6969` and `9116`. When you rotate them `180 degrees` (upside down), these numbers remain the same. To clarify, if we write them down on a paper and turn the paper upside down, the numbers will be the same. Try it and see! Some numbers such as `2` or `5` don't yield numbers when rotated.

Given a range, return the count of upside down numbers within that range. For example, `solve(0, 10) = 3`, because there are only `3` upside down `numbers >= 0 and < 10`. They are `0, 1, 8`.

More examples in the test cases.

Good luck!

### **_Examples_**

```
Input: solve(0, 10) => Output: 3

Input: solve(10, 100) => Output: 4

Input: solve(100, 1000) => Output: 12

Input: solve(1000, 10000) => Output: 20

Input: solve(10000, 15000) => Output: 6

Input: solve(15000, 20000) => Output: 9

Input: solve(60000, 70000) => Output: 15

Input: solve(60000, 130000) => Output: 55
```

#

<br />

# Challenge 243 The Lamp: Revisited

My solution -> *[243_the_lamp_revisited](243_the_lamp_revisited.py)*

## **_Task condition:_**

Define a class called `Lamp`. It will have a string attribute for `color` and boolean attribute, `on`, that will refer to whether the lamp is on or not. Define your class constructor with a parameter for color and assign `on` as `False` on initialize.

Give the lamp an instance method called `toggle_switch` that will switch the value of the `on` attribute.

Define another instance method called `state` that will return `"The lamp is on."` if it's on and `"The lamp is off."` otherwise.

### **_Examples_**

```
my_lamp = Lamp("Blue")

Input: my_lamp.color => Output: "Blue"

Input: my_lamp.on => Output: False

Input: my_lamp.state() => Output: "The lamp is off."

my_lamp.toggle_switch()

Input: my_lamp.state() => Output: "The lamp is on."
```

#

<br />

# Challenge 244 Casino chips

My solution -> *[244_casino_chips](244_casino_chips.py)*

## **_Task condition:_**

You are given three piles of casino chips: white, green and black chips:

- the first pile contains only white chips
- the second pile contains only green chips
- the third pile contains only black chips

Each day you take exactly two chips of different colors and head to the casino. You can choose any color, but you are not allowed to take two chips of the same color in a day.

You will be given an array representing the number of chips of each color and your task is to return the maximum number of days you can pick the chips. Each day you need to take exactly two chips.

```
* [1, 1, 1] -> 1, because after you pick on day one, there will be only one chip left
* [1, 2, 1] -> 2, you can pick twice; you pick two chips on day one then on day two
* [4, 1, 1] -> 2
```

More examples in the test cases. Good luck!

**Brute force is not the way to go here. Look for a simplifying mathematical approach.**

### **_Examples_**

```
Input: solve([1, 1, 1]) => Output: 1

Input: solve([1, 2, 1]) => Output: 2

Input: solve([4, 1, 1]) => Output: 2

Input: solve([8, 2, 8]) => Output: 9

Input: solve([8, 1, 4]) => Output: 5

Input: solve([7, 4, 10]) => Output: 10

Input: solve([12, 12, 12]) => Output: 18

Input: solve([1, 23, 2]) => Output: 3
```

#

<br />

# Challenge 245 Dbftbs Djqifs

My solution -> *[245_dbftbs_djqifs](245_dbftbs_djqifs.py)*

## **_Task condition:_**

*[Caesar Ciphers](https://en.wikipedia.org/wiki/Caesar_cipher)* are one of the most basic forms of encryption. It consists of a message and a key, and it shifts the letters of the message for the value of the key.

Your task is to create a function encryptor that takes `2` arguments - `key` and `message` - and returns the `encrypted message`.

Make sure to only shift letters, and be sure to keep the cases of the letters the same. All punctuation, numbers, spaces, and so on should remain the same.

Also be aware of keys greater than `26` and less than `-26`. There's only `26` letters in the alphabet!

```
A message "Caesar Cipher" and a key of "1" returns "Dbftbs Djqifs".

A message "Caesar Cipher" and a key of "-1" returns "Bzdrzq Bhogdq".
```

### **_Examples_**

```
Input: encryptor(13, "") => Output: ""

Input: encryptor(13, "Caesar Cipher") => Output: "Pnrfne Pvcure"

Input: encryptor(-5, "Hello World!") => Output: "Czggj Rjmgy!"

Input: encryptor(27, "Whoopi Goldberg") => Output: "Xippqj Hpmecfsh"
```

#

<br />

# Challenge 246 Next bigger number with the same digits

My solution -> *[246_next_bigger_number_with_the_same_digits](246_next_bigger_number_with_the_same_digits.py)*

## **_Task condition:_**

Create a function that takes a positive integer and returns the next bigger number that can be formed by rearranging its digits. For example:

```
  12 ==> 21
 513 ==> 531
2017 ==> 2071
```

If the digits can't be rearranged to form a bigger number, return `-1`:

```
  9 ==> -1
111 ==> -1
531 ==> -1
```

### **_Examples_**

```
Input: next_bigger(12) => Output: 21

Input: next_bigger(21) => Output: -1

Input: next_bigger(513) => Output: 531

Input: next_bigger(2017) => Output: 2071

Input: next_bigger(414) => Output: 441

Input: next_bigger(144) => Output: 414
```

#

<br />

# Challenge 247 Life without primes

My solution -> *[247_life_without_primes](247_life_without_primes.py)*

## **_Task condition:_**

Consider an array that has no prime numbers, and none of its elements has any prime digit. It would start with: `[1, 4, 6, 8, 9, 10, 14, 16, 18, 40, 44..]`.

`12` and `15` are not in the list because `2` and `5` are primes.

You will be given an integer `n` and your task will be return the number at that index in the array. For example:

```
solve(0) = 1
solve(2) = 6
```

More examples in the test cases.

Good luck!

### **_Examples_**

```
Input: solve(10) => Output: 44

Input: solve(50) => Output: 169

Input: solve(100) => Output: 644

Input: solve(150) => Output: 896

Input: solve(200) => Output: 1060

Input: solve(300) => Output: 1668

Input: solve(400) => Output: 4084

Input: solve(500) => Output: 4681

Input: solve(1000) => Output: 9110

Input: solve(2000) => Output: 18118

Input: solve(3000) => Output: 46166
```

#

<br />

# Challenge 248 Almost Even

My solution -> *[248_almost_even](248_almost_even.py)*

## **_Task condition:_**

We need the ability to divide an unknown integer into a given number of even parts - or at least as even as they can be. The sum of the parts should be the original value, but each part should be an integer, and they should be as close as possible.

Complete the function so that it returns an array of integers representing the parts. If the input number is too small to split it into requested amount of parts, the additional parts should have value `0`. Ignoring the order of the parts, there is only one valid solution for each input to your function!

```
split_integer(20, 6)  # returns [3, 3, 3, 3, 4, 4]
```

**Inputs**

The input to your function will always be valid for this kata.

### **_Examples_**

```
Input: split_integer(10, 1) => Output: [10]

Input: split_integer(2, 2) => Output: [1, 1]

Input: split_integer(20, 5) => Output: [4, 4, 4, 4, 4]

Input: split_integer(20, 6) => Output: [3, 3, 3, 3, 4, 4]

Input: split_integer(11, 3) => Output: [3, 4, 4]

Input: split_integer(4000, 37) => Output: [108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 108, 109, 109, 109, 109]
```

#

<br />

# Challenge 249 Number of anagrams in an array of words

My solution -> *[249_number_of_anagrams_in_an_array_of_words](249_number_of_anagrams_in_an_array_of_words.py)*

## **_Task condition:_**

An `anagram` is a word, a phrase, or a sentence formed from another by rearranging its letters. An example of this is `"angel"`, which is an anagram of `"glean"`.

Write a function that receives an array of words, and returns the total number of distinct pairs of anagramic words inside it.

```
There are 2 anagrams in the array ["dell", "ledl", "abc", "cba"]

There are 7 anagrams in the array ["dell", "ledl", "abc", "cba", "bca", "bac"]
```

### **_Examples_**

```
Input: anagram_counter([]) => Output: 0

Input: anagram_counter(["dell", "ledl", "abc", "cba"]) => Output: 2

Input: anagram_counter(["dell", "ledl", "lled", "cba"]) => Output: 3

Input: anagram_counter(["dell", "ledl", "abc", "cba", "bca", "bac", "cab"]) => Output: 11
```

#

<br />

# Challenge 250 Zero-plentiful Array

My solution -> *[250_zero_plentiful_array](250_zero_plentiful_array.py)*

## **_Task condition:_**

An array is called `zero-plentiful` if it contains multiple zeros, and every sequence of zeros is at least `4` items long.

Your task is to return the number of zero sequences if the given array is zero-plentiful, otherwise `0`.

```
[0, 0, 0, 0, 0, 1]  -->  1
# 1 group of 5 zeros (>= 4), thus the result is 1

[0, 0, 0, 0, 1, 0, 0, 0, 0]  -->  2
# 2 group of 4 zeros (>= 4), thus the result is 2

[0, 0, 0, 0, 1, 0]  -->  0 
# 1 group of 4 zeros and 1 group of 1 zero (< 4)
# _every_ sequence of zeros must be at least 4 long, thus the result is 0

[0, 0, 0, 1, 0, 0]  -->  0
# 1 group of 3 zeros (< 4) and 1 group of 2 zeros (< 4)

[1, 2, 3, 4, 5]  -->  0
# no zeros

[]  -->  0
# no zeros
```

### **_Examples_**

```
Input: zero_plentiful([3]) => Output: 0

Input: zero_plentiful([0, 0, 0, 0, 0, 0]) => Output: 1

Input: zero_plentiful([0, 2, 19, 4, 4]) => Output: 0

Input: zero_plentiful([0, 0, 0, 0, 1, 0, 0, 0]) => Output: 0

Input: zero_plentiful([0, 0, 0, 1, 0, 0, 0, 0]) => Output: 0

Input: zero_plentiful([1, 0, 0, 0, 0, 5, 4, 0, 0, 0, 0, 0]) => Output: 2

Input: zero_plentiful([-3, 2, 1, 3, -1, -2]) => Output: 0

Input: zero_plentiful([]) => Output: 0

Input: zero_plentiful([0, 2, 0, 0, 0, 0, 3, 4, 5, 0, 0, 0, 0, 0]) => Output: 0

Input: zero_plentiful([10, 0, 0, 0]) => Output: 0
```

#

<br />

# Challenge 251 Unwanted dollars

My solution -> *[251_unwanted_dollars](251_unwanted_dollars.py)*

## **_Task condition:_**

If you're faced with an input box, like this:

```
                                         +--------------+
Enter the price of the item, in dollars: |              |
                                         +--------------+
```

do you put the `$` sign in, or not? Inevitably, some people will type a `$` sign and others will leave it out. The instructions could be made clearer - but that won't help those annoying people who never read instructions anyway.

A better solution is to write code that can handle the input whether it includes a `$` sign or not.

So, we need a simple function that converts a string representing a number (possibly with a `$` sign in front of it) into the number itself.

Remember to consider negative numbers (the `-` sign may come either before or after the `$` sign, if there is one), and any extraneous space characters (leading, trailing, or around the `$` sign) that the users might put in. You do not need to handle input with trailing characters other than spaces (e.g. `"1.2 3"` or `"1$"`). If the given string does not represent a number, (either with or without a `$` sign), return `0.0`.

### **_Examples_**

```
Input: money_value("12.34") => Output: 12.34

Input: money_value(" $5.67") => Output: 5.67

Input: money_value("-0.89") => Output: -0.89

Input: money_value("-$ 0.1") => Output: -0.10

Input: money_value("$-2.3456") => Output: -2.3456

Input: money_value("007") => Output: 7.00

Input: money_value(" $ 89") => Output: 89.0

Input: money_value("   .11") => Output: 0.11

Input: money_value("$.2") => Output: 0.20

Input: money_value("-.34") => Output: -0.34

Input: money_value("$$$") => Output: 0.0
```

#

<br />

# Challenge 252 Rotate Array (JS)

My solution -> *[252_rotate_array_js](252_rotate_array_js.py)*

## **_Task condition:_**

Create a function named `"rotate()"` that takes an array and returns a new one with the elements inside rotated `n` spaces.

If `n` is `greater` than `0` it should rotate the array to the `right`. If `n` is `less` than `0` it should rotate the array to the `left`. If `n` is `0`, then it should return the array `unchanged`.

```
data = [1, 2, 3, 4, 5];

rotate(data, 1) # => [5, 1, 2, 3, 4]
rotate(data, 2) # => [4, 5, 1, 2, 3]
rotate(data, 3) # => [3, 4, 5, 1, 2]
rotate(data, 4) # => [2, 3, 4, 5, 1]
rotate(data, 5) # => [1, 2, 3, 4, 5]

rotate(data, 0) # => [1, 2, 3, 4, 5]

rotate(data, -1) # => [2, 3, 4, 5, 1]
rotate(data, -2) # => [3, 4, 5, 1, 2]
rotate(data, -3) # => [4, 5, 1, 2, 3]
rotate(data, -4) # => [5, 1, 2, 3, 4]
rotate(data, -5) # => [1, 2, 3, 4, 5]
```

Furthermore the method should take ANY array of objects and perform this operation on them:

```
rotate(['a', 'b', 'c'], 1)     # => ['c', 'a', 'b']
rotate([1.0, 2.0, 3.0], 1)     # => [3.0, 1.0, 2.0]
rotate([True, True, False], 1) # => [False, True, True]
```

Finally the rotation shouldn't be limited by the indices available in the array. Meaning that if we exceed the indices of the array it keeps rotating.

```
data = [1, 2, 3, 4, 5]

rotate(data, 7)     # => [4, 5, 1, 2, 3]
rotate(data, 11)    # => [5, 1, 2, 3, 4]
rotate(data, 12478) # => [3, 4, 5, 1, 2]
```

### **_Examples_**

```
Input: rotate([1, 2, 3, 4, 5], 1) => Output: [5, 1, 2, 3, 4]

Input: rotate([1, 2, 3, 4, 5], 2) => Output: [4, 5, 1, 2, 3]

Input: rotate([1, 2, 3, 4, 5], 3) => Output: [3, 4, 5, 1, 2]

Input: rotate([1, 2, 3, 4, 5], 4) => Output: [2, 3, 4, 5, 1]

Input: rotate([1, 2, 3, 4, 5], 5) => Output: [1, 2, 3, 4, 5]

Input: rotate([1, 2, 3, 4, 5], 0) => Output: [1, 2, 3, 4, 5]


Input: rotate([1, 2, 3, 4, 5], -1) => Output: [2, 3, 4, 5, 1]

Input: rotate([1, 2, 3, 4, 5], -2) => Output: [3, 4, 5, 1, 2]

Input: rotate([1, 2, 3, 4, 5], -3) => Output: [4, 5, 1, 2, 3]

Input: rotate([1, 2, 3, 4, 5], -4) => Output: [5, 1, 2, 3, 4]

Input: rotate([1, 2, 3, 4, 5], -5) => Output: [1, 2, 3, 4, 5]
```

#

<br />

# Challenge 253 Begin your day with a challenge, but an easy one.

My solution -> *[253_begin_your_day_with_a_challenge_but_an_easy_one](253_begin_your_day_with_a_challenge_but_an_easy_one.py)*

## **_Task condition:_**

There are no explanations. You have to create the code that gives the following results in Python:

```
one_two_three(0) == [0, 0]
one_two_three(1) == [1, 1]
one_two_three(2) == [2, 11]
one_two_three(3) == [3, 111]
one_two_three(19) == [991, 1111111111111111111]
```

### **_Examples_**

```
Input: one_two_three(0) => Output: [0, 0]

Input: one_two_three(1) => Output: [1, 1]

Input: one_two_three(2) => Output: [2, 11]

Input: one_two_three(3) => Output: [3, 111]

Input: one_two_three(19) => Output: [991, 1111111111111111111]
```

#

<br />

# Challenge 254 Exercise in Summing

My solution -> *[254_exercise_in_summing](254_exercise_in_summing.py)*

## **_Task condition:_**

Your task is to finish two functions, `minimum_sum()` and `maximum_sum()`, that take `2` parameters:

- `values`: an array of integers with an arbitrary length; may be positive and negative
- `n`: how many integers should be summed; always `0` or bigger

```
values = [5, 4, 3, 2, 1];
minimum_sum(values, 2) #should return 1 + 2 = 3
maximum_sum(values, 3) #should return 3 + 4 + 5 = 12
```

All values given to the functions will be integers. Also take care of the following special cases:

- if values is empty, both functions should return `0`
- if `n` is `0`, both functions should also return `0`
- if `n` is `larger` than `values's length`, use the `length` instead.

### **_Examples_**

```
Input: minimum_sum([5, 4, 3, 2, 1], 2) => Output: 3

Input: maximum_sum([5, 4, 3, 2, 1], 3) => Output: 12
```

#

<br />

# Challenge 255 Simple Fun #52: Pair Of Shoes

My solution -> *[255_simple_fun_52_pair_of_shoes](255_simple_fun_52_pair_of_shoes.py)*

## **_Task condition:_**

Yesterday you found some shoes in your room. Each shoe is described by two values:

- `type` indicates if it's a `left` or a `right` shoe;
- `size` is the `size` of the shoe.

Your task is to check whether it is possible to pair the shoes you found in such a way that each pair consists of a right and a left shoe of an equal size.

```
For: shoes = [[0, 21], [1, 23], [1, 21], [0, 23]] the output should be True

For: shoes = [[0, 21], [1, 23], [1, 21], [1, 23]] the output should be False
```

**Input/Output**

- `[input]` 2D integer array `shoes`.
   - Array of shoes. Each `shoe` is given in the format `[type, size]`, where type is either `0` or `1` for `left` and `right` respectively, and `size` is a `positive integer`.
   - **Constraints**: `2 ≤ shoes.length ≤ 50`,  `1 ≤ shoes[i][1] ≤ 100`.
- `[output]` a boolean value
   - `True` if it is possible to pair the shoes, `False` otherwise.

### **_Examples_**

```
Input: pair_of_shoes([[0, 21], [1, 23], [1, 21], [0, 23]]) => Output: True

Input: pair_of_shoes([[0, 21], [1, 23], [1, 21], [1, 23]]) => Output: False

Input: pair_of_shoes([[0, 23], [1, 21], [1, 23], [0, 21], [1, 22], [0, 22]]) => Output: True

Input: pair_of_shoes([[0, 23], [1, 21], [1, 23], [0, 21]]) => Output: True

Input: pair_of_shoes([[0, 23], [1, 21], [1, 22], [0, 21]]) => Output: False

Input: pair_of_shoes([[0, 23]]) => Output: False

Input: pair_of_shoes([[0, 23], [1, 23]]) => Output: True

Input: pair_of_shoes([[0, 23], [1, 23], [1, 23], [0, 23]]) => Output: True

Input: pair_of_shoes([[0, 23], [1, 22]]) => Output: False

Input: pair_of_shoes([[0, 23], [1, 23], [1, 23], [0, 23], [0, 23], [0, 23]]) => Output: False
```

#

<br />

# Challenge 256 Next Version

My solution -> *[256_next_version](256_next_version.py)*

## **_Task condition:_**

You're fed up about changing the version of your software manually. Instead, you will create a little script that will make it for you.

**Exercice**

Create a function `next_version()`, that will take a string in parameter, and will return a string containing the next version number.

```
Current           ->  Next version
"1.2.3"           ->  "1.2.4"
"0.9.9"           ->  "1.0.0"
"1"               ->  "2"
"1.2.3.4.5.6.7.8" ->  "1.2.3.4.5.6.7.9"
"9.9"             ->  "10.0"
```

**Rules**

- All numbers, except the first one, must be lower than `10`: if there are, you have to set them to `0` and increment the next number in sequence.
- You can assume all tests inputs to be valid.

### **_Examples_**

```
Input: next_version("1.2.3") => Output: "1.2.4"

Input: next_version("0.9.9") => Output: "1.0.0"

Input: next_version("1") => Output: "2"

Input: next_version("1.2.3.4.5.6.7.8") => Output: "1.2.3.4.5.6.7.9"

Input: next_version("9.9") => Output: "10.0"
```

#

<br />

# Challenge 257 Basics 03: Strings, Numbers and Calculation

My solution -> *[257_basics_03_strings_numbers_and_calculation](257_basics_03_strings_numbers_and_calculation.py)*

## **_Task condition:_**

Here you have to do some mathematical operations on a "dirty string". This task checks some basics, it's not too difficult.

So what to do?

**Input**: String which consists of two positive numbers (doubles) and exactly one operator like `+, -, * or /` always between these numbers. The string is dirty, which means that there are different characters inside too, not only numbers and the operator. You have to combine all digits left and right, perhaps with `"."` inside (doubles), and to `calculate the result` which has to be `rounded to an integer` and `converted to a string` at the end.

**Easy example:**

```
Input: "gdfgdf234dg54gf*23oP42"
Output: "54929268" (because 23454*2342=54929268)
```

First there are some static tests, later on random tests too...

**Hope you have fun! :-)**

### **_Examples_**

```
Input: calculate_string(";$%§fsdfsd235??df/sdfgf5gh.000kk0000") => Output: "47"

Input: calculate_string("sdfsd23454sdf*2342") => Output: "54929268"

Input: calculate_string("fsdfsd235???34.4554s4234df-sdfgf2g3h4j442") => Output: "-210908"

Input: calculate_string("fsdfsd234.4554s4234df+sf234442") => Output: "234676"

Input: calculate_string("a1a2b3c.c0c/a1a0b.cc00c") => Output: "12"
```

#

<br />

# Challenge 258 Swap Case Using N

My solution -> *[258_swap_case_using_n](258_swap_case_using_n.py)*

## **_Task condition:_**

Your job is to change the given string `s` using a non-negative integer `n`.

Each bit in `n` will specify whether or not to swap the case for each alphabetic character in `s`: if the bit is `1`, swap the case; if its `0`, leave it as is. When you finish with the last bit of `n`, start again with the first bit.

You should skip the checking of bits when a non-alphabetic character is encountered, but they should be preserved in their original positions.

```
swap("Hello world!", 11)  -->  "heLLO wORLd!"
```

...because `11` is `1011` in binary, so the `1st`, `3rd`, `4th`, `5th`, `7th`, `8th` and `9th` alphabetical characters have to be swapped:

```
H e l l o   w o r l d !
1 0 1 1 1 x 0 1 1 1 0 x
^   ^ ^ ^    ^ ^ ^
```

```
swap("gOOd MOrniNg", 7864)        -->  "GooD MorNIng"
swap("", 11345)                   -->  ""
swap("the lord of the rings", 0)  -->  "the lord of the rings"
```

### **_Examples_**

```
Input: swap("Hello world!", 11) => Output: "heLLO wORLd!"

Input: swap("the quick broWn fox leapt over the fence", 9) => Output: "The QUicK BrowN foX LeaPT ovER thE FenCE"

Input: swap("eVerybody likes ice cReam", 85) => Output: "EVErYbODy LiKeS IcE creAM"

Input: swap("gOOd MOrniNg", 7864) => Output: "GooD MorNIng"

Input: swap("how are you today?", 12345) => Output: "HOw are yoU TOdaY?"

Input: swap("the lord of the rings", 0) => Output: "the lord of the rings"

Input: swap("", 11345) => Output: ""
```

#

<br />

# Challenge 259 The maximum and minimum difference -- Simple version

My solution -> *[259_the_maximum_and_minimum_difference_simple_version](259_the_maximum_and_minimum_difference_simple_version.py)*

## **_Task condition:_**

Given two array of integers (`arr1`, `arr2`). Your task is going to find a pair of numbers(an element in `arr1`, and another element in `arr2`), their difference is as big as possible (`absolute value`); Again, you should to find a pair of numbers, their difference is as small as possible. Return the maximum and minimum difference values by an array: `[max difference,  min difference]`.

```
Given arr1 = [3, 10, 5], arr2 = [20, 7, 15, 8]
should return [17, 2] because 20 - 3 = 17, 10 - 8 = 2
```

### **_Examples_**

```
Input: max_and_min([3, 10, 5], [20, 7, 15, 8]) => Output: [17, 2]

Input: max_and_min([3], [20]) => Output: [17, 17]

Input: max_and_min([3, 10, 5], [3, 10, 5]) => Output: [7, 0]

Input: max_and_min([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]) => Output: [9, 1]
```

**_NOTES:_**

- `arr1` and `arr2` contains only integers (`positive`, `negative` or `0`);
- `arr1` and `arr2` may have different lengths, they always has at least one element;
- All inputs are valid.

#

<br />

# Challenge 260 Free pizza

My solution -> *[260_free_pizza](260_free_pizza.py)*

## **_Task condition:_**

In an attempt to boost sales, the manager of the pizzeria you work at has devised a pizza rewards system: if you already made at least `5` orders of at least `20` dollars, you get a free `12` inch pizza with `3` toppings of your choice.

However, the rewards system may change in the future. Your manager wants you to implement a function that, given a dictionary of customers, a minimum number of orders and a minimum order value, returns a set of the customers who are eligible for a reward.

Customers in the dictionary are represented as:

```
{ "customer_name" : [list_of_order_values_as_integers] }
```

See example test case for more details.

### **_Examples_**

```
"""Example reward 1
Make at least 5 orders of at least 20$ each and get a free pizza!"""
min_orders = 5
min_price = 20
customers = {
"John Doe" : [22, 30, 11, 17, 15, 52, 27, 12], # Only has four orders of 20$ or more, so no pizza
"Jane Doe" : [5, 17, 30, 33, 40, 22, 26, 10, 11, 45] # Has six orders of 20$ or more, which means FREE PIZZA!
}

Input: pizza_rewards(customers, min_orders, min_price) => Output: {'Jane Doe'}


"""Example reward 2
Make at least 2 orders of at least 50$ each and get a free pizza!"""
min_orders = 2
min_price = 50
customers = {
"Joey Bonzo" : [22, 67, 53, 29], # Has two orders of 50$ or more, which means FREE PIZZA!
"Jennifer Bonzo" : [51, 19] # Only has one order of 50$ or more, so no pizza
}

Input: pizza_rewards(customers, min_orders, min_price) => Output: {'Joey Bonzo'}


"""Example reward 3
Make at least 3 orders of at least 15$ each and get a free pizza!"""
min_orders = 3
min_price = 15
customers = {
"Natsumi Sakamoto" : [15, 15, 14], # Only has two orders of 15$ or more, so no pizza
"Gorou Hironaka" : [15, 15, 15], # Has three orders of 15$ or more, which means FREE PIZZA!
"Shinju Tanabe" : [120, 240], # Only has two orders of 15$ or more, so no pizza
}

Input: pizza_rewards(customers, min_orders, min_price) => Output: {'Gorou Hironaka'}
```

#

<br />

# Challenge 261 Simple Fun #141: Hamming Distance

My solution -> *[261_simple_fun_141_hamming_distance](261_simple_fun_141_hamming_distance.py)*

## **_Task condition:_**

The `hamming distance` between a pair of numbers is the number of binary bits that differ in their binary notation.

For `a = 25`, `b = 87`, the result should be `4`:

```
25: 00011001
87: 01010111
```

The `hamming distance` between these two would be `4` (the `2nd`, `5th`, `6th`, `7th` bit).

**Input/Output**

- `[input]` integer `a` - First Number. `1 <= a <= 2^20`
- `[input]` integer `b` - Second Number. `1 <= b <= 2^20`
- `[output]` an integer - Hamming Distance.

### **_Examples_**

```
Input: hamming_distance(25, 87) => Output: 4

Input: hamming_distance(256, 302) => Output: 4

Input: hamming_distance(543, 634) => Output: 4

Input: hamming_distance(34013, 702) => Output: 7
```

#

<br />

# Challenge 262 Simplify the number!

My solution -> *[262_simplify_the_number](262_simplify_the_number.py)*

## **_Task condition:_**

Given a positive integer as input, return the output as a string in the following format:

Each digit (from left to right) multiplied by the corresponding power of `10`, so that the sum equals the input number.

- If the digit is zero, exclude it from the output;
- For the last digit, just use the digit itself, without `*1`.

```
0     -->  ""
56    -->  "5*10+6"
60    -->  "6*10"
999   -->  "9*100+9*10+9"
10004 -->  "1*10000+4"
```

**Note**: `input >= 0`

### **_Examples_**

```
Input: simplify(8964631) => Output: "8*1000000+9*100000+6*10000+4*1000+6*100+3*10+1"

Input: simplify(56) => Output: "5*10+6"

Input: simplify(999) => Output: "9*100+9*10+9"

Input: simplify(11) => Output: "1*10+1"

Input: simplify(991) => Output: "9*100+9*10+1"

Input: simplify(47) => Output: "4*10+7"

Input: simplify(234) => Output: "2*100+3*10+4"

Input: simplify(196587) => Output: "1*100000+9*10000+6*1000+5*100+8*10+7"

Input: simplify(660) => Output: "6*100+6*10"

Input: simplify(600) => Output: "6*100"

Input: simplify(9090) => Output: "9*1000+9*10"

Input: simplify(10104) => Output: "1*10000+1*100+4"

Input: simplify(80008) => Output: "8*10000+8"

Input: simplify(90000) => Output: "9*10000"

Input: simplify(0) => Output: ""
```

#

<br />

# Challenge 263 Assemble string

My solution -> *[263_assemble_string](263_assemble_string.py)*

## **_Task condition:_**

In this task, you need to restore a string from a list of its copies.

You will receive an array of strings. All of them are supposed to be the same as the original but, unfortunately, they were corrupted which means some of the characters were replaced with asterisks (`"*"`).

You have to restore the original string based on non-corrupted information you have. If in some cases it is not possible to determine what the original character was, use `"#"` character as a special marker for that.

If the array is empty, then return an empty string.

```
input = [
  "a*cde",
  "*bcde",
  "abc*e"
]
result = "abcde"


input = [
  "a*c**",
  "**cd*",
  "a*cd*"
]
result = "a#cd#"
```

### **_Examples_**

```
Input: assemble(['H*llo, W*rld!', 'Hel*o, *or*d!', '*ello* World*']) => Output: 'Hello, World!'

Input: assemble(['.** . ." ."" ! ! .', '. . . ." **" ! * .', '* . .*.* ."" * ! .', '. . .*." .**** ! .', '**. * .* .*" ! ! .']) => Output: '. . . ." ."" ! ! .'

Input: assemble(['. . . .', '. . . .', '. . . .', '. . . .', '. . . .']) => Output: '. . . .'

Input: assemble(['12***6789', '**3456789', '12345**8*', '***456**9', '1*3*5*7*9', '*2*456789']) => Output: '123456789'

Input: assemble(['******', '******', '******', '******']) => Output: '######'

Input: assemble(['*#*#*#*#*#*#*#*', '*#*#*#*#*#*#*#*', '*#*#*#*#*#*#*#*', '*#*#*#*#*#*#*#*']) => Output: '###############'

Input: assemble([]) => Output: ''
```

#

<br />

# Challenge 264 Anagram difference

My solution -> *[264_anagram_difference](264_anagram_difference.py)*

## **_Task condition:_**

Given two words, how many letters do you have to remove from them to make them anagrams?

- `First word`: c **od** e **w** ar **s** (**4** letters removed)
- `Second word`: **ha** c **k** er **r** a **nk** (**6** letters removed)
- `Result`: **10**

**Hints**

- A word is an anagram of another word if they have the same letters (usually in a different order).
- Do not worry about case. All inputs will be lowercase.

### **_Examples_**

```
Input: anagram_difference("", "") => Output: 0

Input: anagram_difference("a", "") => Output: 1

Input: anagram_difference("", "a") => Output: 1

Input: anagram_difference("ab", "a") => Output: 1

Input: anagram_difference("ab", "ba") => Output: 0

Input: anagram_difference("ab", "cd") => Output: 4

Input: anagram_difference("codewars", "hackerrank") => Output: 10
```

#

<br />

# Challenge 265 Sort odd and even numbers in different order

My solution -> *[265_sort_odd_and_even_numbers_in_different_order](265_sort_odd_and_even_numbers_in_different_order.py)*

## **_Task condition:_**

You are given an array of integers. Your task is to sort odd numbers within the array in ascending order, and even numbers in descending order.

Note that zero is an even number. If you have an empty array, you need to return it.

```
[5, 3, 2, 8, 1, 4]  -->  [1, 3, 8, 4, 5, 2]

odd numbers ascending:   [1, 3,       5   ]
even numbers descending: [      8, 4,    2]
```

### **_Examples_**

```
Input: sort_array([5, 3, 2, 8, 1, 4, 11]) => Output: [1, 3, 8, 4, 5, 2, 11]

Input: sort_array([2, 22, 37, 11, 4, 1, 5, 0]) => Output: [22, 4, 1, 5, 2, 11, 37, 0]

Input: sort_array([1, 111, 11, 11, 2, 1, 5, 0]) => Output: [1, 1, 5, 11, 2, 11, 111, 0]

Input: sort_array([]) => Output: []
```

#

<br />

# Challenge 266 Character with longest consecutive repetition

My solution -> *[266_character_with_longest_consecutive_repetition](266_character_with_longest_consecutive_repetition.py)*

## **_Task condition:_**

For a given string `s` find the character `c` (or `C`) with longest consecutive repetition and return:

```
(c, l)
```

where `l` (or `L`) is the length of the repetition. If there are two or more characters with the same `l` return the first in order of appearance.

For empty string return:

```
('', 0)
```

Happy coding! :)

### **_Examples_**

```
Input: longest_repetition("aaaabb") => Output: ('a', 4)

Input: longest_repetition("bbbaaabaaaa") => Output: ('a', 4)

Input: longest_repetition("cbdeuuu900") => Output: ('u', 3)

Input: longest_repetition("abbbbb") => Output: ('b', 5)

Input: longest_repetition("aabb") => Output: ('a', 2)

Input: longest_repetition("ba") => Output: ('b', 1)

Input: longest_repetition("") => Output: ('', 0)
```

#

<br />

# Challenge 267 Columnize

My solution -> *[267_columnize](267_columnize.py)*

## **_Task condition:_**

You are given an array of strings that need to be spread among `N` columns. Each column's width should be the same as the length of the longest string inside it.

Separate columns with `" | "`, and lines with `"\n"`; content should be left-justified.

`["1", "12", "123", "1234", "12345", "123456"]` should become:

```
1     
12    
123   
1234  
12345 
123456
```

for 1 column,

```
1     | 12    
123   | 1234  
12345 | 123456
```

for 2 columns,

```
1     | 12     | 123 | 1234
12345 | 123456
```

for 4 columns.

### **_Examples_**

```
Input: columnize(["1", "12", "123", "1234", "12345", "123456"], 1) => Output: "1     \n12    \n123   \n1234  \n12345 \n123456"

Input: columnize(["1", "12", "123", "1234", "12345", "123456"], 3) => Output: "1    | 12    | 123   \n1234 | 12345 | 123456"

Input: columnize(["1", "12", "123", "1234", "12345", "123456"], 5) => Output: "1      | 12 | 123 | 1234 | 12345\n123456"

Input: columnize(["1", "12", "123", "1234", "12345", "123456"], 999) => Output: "1 | 12 | 123 | 1234 | 12345 | 123456"

Input: columnize(["", "12", "123", "", "12345", ""], 2) => Output: "      | 12\n123   |   \n12345 |   "

Input: columnize(["", "", "", ""], 2) => Output: " | \n | "

Input: columnize(["1          ", "12", "123", "1234", "12345", "      "], 2) => Output: "1           | 12    \n123         | 1234  \n12345       |       "
```

#

<br />

# Challenge 268 Loneliest character

My solution -> *[268_loneliest_character](268_loneliest_character.py)*

## **_Task condition:_**

Complete the function which accepts a string and returns an array of character(s) that have the most spaces to their right and left.

**Notes**

- the string can have leading/trailing spaces - you should not count them;
- the strings contain only unique characters from `a` to `z`;
- the order of characters in the returned array doesn't matter;

```
"a b  c"                        -->  ['b']
"a bcs           d k"           -->  ['d']
"    a b  sc     p     t   k"   -->  ['p']
"a  b  c  de"                   -->  ['b', 'c']
"     a  b  c de        "       -->  ['b']
"abc"                           -->  ['a', 'b', 'c']
```

Good luck!

### **_Examples_**

```
Input: sorted(loneliest("a")) => Output: ["a"]

Input: sorted(loneliest("abc d   ef  g   h i j      ")) => Output: ["g"]

Input: sorted(loneliest("a   b   c ")) => Output: ["b"]

Input: sorted(loneliest("  abc  d  z    f gk s ")) => Output: ["z"]

Input: sorted(loneliest("a  b  c  de  ")) => Output: ["b", "c"]

Input: sorted(loneliest("abc")) => Output: ["a", "b", "c"]
```

#

<br />

# Challenge 269 Inserting multiple strings into another string

My solution -> *[269_inserting_multiple_strings_into_another_string](269_inserting_multiple_strings_into_another_string.py)*

## **_Task condition:_**

Dear Coder,

We at `[SomeLargeCompany]` have decided to expand on the functionality of our online text editor.

We have written a new function that accepts a phrase, a word and an array of indexes. We want this function to return the phrase, with the word inserted at each of the indexes given by the array.

However, our current function only gets the first insertion right, but all of the following ones are out of place!

Please fix this for us, and you will be showered with money.

Yours Sincerely, `[SomeLargeCompany]`

**Notes**

- the indicies are always in range and passed as a sorted array;
- if the index array is empty, just return the initial phrase

### **_Examples_**

```
Input: insert_at_indexes("I like codewars! It makes me happy.", " really", [1, 28]) => Output: "I really like codewars! It makes me really happy."

Input: insert_at_indexes("I really like codewars! It makes me really happy.", "'d", [1, 26]) => Output: "I'd really like codewars! It'd makes me really happy."

Input: insert_at_indexes("'I' write a wi said Phi", "ll", [3, 14, 24]) => Output: "'I'll write a will said Phill"
```

#

<br />

# Challenge 270 String Suffixes

My solution -> *[270_string_suffixes](270_string_suffixes.py)*

## **_Task condition:_**

Let's say take `2` strings, `A` and `B`, and define the similarity of the strings to be the length of the longest prefix common to both strings. For example, the similarity of strings `abc` and `abd` is `2`, while the similarity of strings `aaa` and `aaab` is `3`.

Write a function that calculates the `sum` of similarities of a string `S` with each of it's suffixes.

```
"ababaa" -> 11
"abc" -> 3
```

**Explanation**:

In the first case, the suffixes of the string are `ababaa`, `babaa`, `abaa`, `baa`, `aa` and `a`. The similarities of each of these strings with the string `ababaa` are `6, 0, 3, 0, 1, 1` respectively. Thus the answer is `6 + 0 + 3 + 0 + 1 + 1 = 11`.

For the second case, the answer is simply `3 + 0 + 0 = 3`.

**Note**: Each string will have at least one character - no need to check for empty strings :)

### **_Examples_**

```
Input: string_suffix("aa") => Output: 3

Input: string_suffix("abc") => Output: 3

Input: string_suffix("ababaa") => Output: 11

Input: string_suffix("aaaa") => Output: 10

Input: string_suffix("aaaaa") => Output: 15

Input: string_suffix("aaaaaa") => Output: 21

Input: string_suffix("mnsomn") => Output: 8

Input: string_suffix("apple") => Output: 5

Input: string_suffix("a") => Output: 1

Input: string_suffix("pippi") => Output: 8
```

#

<br />

# Challenge 271 Weight assistant

My solution -> *[271_weight_assistant](271_weight_assistant.py)*

## **_Task condition:_**

Hi everyone!

At a powerlifting competition, there are `2` assistants who assemble the barbell for the athletes. Each of them is responsible for their part of the bar. Write a function assistance(weight) that outputs which disks and in what order should be hung on each end of the bar.

**Rules**

```
Weight of barbell = 20 kg
lock = 2.5kg
```

- Available disks:

```
red = 25 kg
blue = 20 kg
yellow = 15 kg
green = 10 kg
black = 5 kg
orange = 2.5 kg
white = 1.25 kg
```

- The number of disks is not limited.
- The heaviest disks are always hung at the beginning, and the lightest disks are hung at the end.
- If you can hang a minimum number of weights on the bar in several ways, then choose the method that has heavier weights. (Check the last example)
- Also you have a `lock` that weight `2.5 kg`. If there is at least one disk on the neck, then there must be a lock hanging at the end of bar.
- If you can't hang the required weight, display `"Error"`.

**Inputs**

You have access to one value - the weight of the bar in kg. Weight can be float.

```
0 < weight < 500
```

```
0 => "Error" (Because it's lower that minimum weight (20 kg))
20 => "Nothing to hang" (Because bar weight 20 kg already)
22.5 => "Error" (You can't hang disks without locks)
25 => "Only lock" (Because they weight 2.5 kg)
30 => "1 orange, lock"
35 => "1 black, lock"
50 => "1 green, 1 orange, lock"
65 => "1 blue, lock"
100 => "1 red, 1 green, 1 orange, lock"
102.5 => "1 red, 1 green, 1 orange, 1 white, lock"
103 => "Error"
345 => "6 reds, 1 green, lock" (If there are several pancakes, then it should be written in the plural)
105 => "1 red, 1 yellow, lock" ("You can't hang 2 blue and a lock because the red one is heavier than the blue one.")
```

Good luck!

### **_Examples_**

```
Input: assistance(0) => Output: "Error"

Input: assistance(20) => Output: "Nothing to hang"

Input: assistance(22.5) => Output: "Error"

Input: assistance(25) => Output: "Only lock"

Input: assistance(30) => Output: "1 orange, lock"

Input: assistance(35) => Output: "1 black, lock"

Input: assistance(50) => Output: "1 green, 1 orange, lock"

Input: assistance(65) => Output: "1 blue, lock"

Input: assistance(100) => Output: "1 red, 1 green, 1 orange, lock"

Input: assistance(102.5) => Output: "1 red, 1 green, 1 orange, 1 white, lock"

Input: assistance(103) => Output: "Error"

Input: assistance(345) => Output: "6 reds, 1 green, lock"

Input: assistance(105) => Output: "1 red, 1 yellow, lock"
```

#

<br />

# Challenge 272 Minimum difference in duplicate characters

My solution -> *[272_minimum_difference_in_duplicate_characters](272_minimum_difference_in_duplicate_characters.py)*

## **_Task condition:_**

Write a function that takes a string and finds a repeating character in the string (there may be multiple repeating characters). The function should return the minimum difference between the indices of these characters, and the character itself.

> _For example, in the string `"aabcba"`, the minimum position difference of repeated characters will be equal to `1`, since for the character `a`, the position difference is `1`._

The output should be in the form of an array.

- If there are no duplicate characters in the string, it should return `None`.
- The string can only contain `lowercase` letters, and nothing else!!! (an empty string is not allowed).
- If the difference between repeated characters is the same, return the first minimal difference encountered.

```
"aa" -> (1, 'a')

"aabbca" -> (1, 'a')

"abka" -> (3, 'a')

"abcded" -> (2, 'd')

"abbbbbc" -> (1, 'b')

"abc" => None
```

### **_Examples_**

```
Input: min_repeating_character_difference("aabbca") => Output: (1, 'a')

Input: min_repeating_character_difference("abded") => Output: (2, 'd')

Input: min_repeating_character_difference("abbbbbc") => Output: (1, 'b')

Input: min_repeating_character_difference("aa") => Output: (1, 'a')

Input: min_repeating_character_difference("aba") => Output: (2, 'a')

Input: min_repeating_character_difference("asdfghjk") => Output: None

Input: min_repeating_character_difference("abcde") => Output: None

Input: min_repeating_character_difference("qwertyuiopasdfghjklcvbn") => Output: None
```

#

<br />

# Challenge 273 rotate the letters of each element

My solution -> *[273_rotate_the_letters_of_each_element](273_rotate_the_letters_of_each_element.py)*

## **_Task condition:_**

Create a function that given a sequence of strings, groups the elements that can be obtained by rotating others, ignoring upper or lower cases.

In the event that an element appears more than once in the input sequence, only one of them will be taken into account for the result, discarding the rest.

**Input**

Sequence of strings. Valid characters for those strings are uppercase and lowercase characters from the alphabet and whitespaces.

**Output**

Sequence of elements. Each element is the group of inputs that can be obtained by rotating the strings.

Sort the elements of each group alphabetically.

Sort the groups descendingly by size and in the case of a tie, by the first element of the group alphabetically.

```
['Tokyo', 'London', 'Rome', 'Donlon', 'Kyoto', 'Paris', 'Okyot'] --> [['Kyoto', 'Okyot', 'Tokyo'], ['Donlon', 'London'], ['Paris'], ['Rome']]

['Rome', 'Rome', 'Rome', 'Donlon', 'London'] --> [['Donlon', 'London'], ['Rome']]

[] --> []
```

### **_Examples_**

```
Input: group_cities(["Tokyo", "London", "Rome", "Donlon", "Kyoto", "Paris", "Okyot"]) => Output: [["Kyoto", "Okyot", "Tokyo"], ["Donlon", "London"], ["Paris"], ["Rome"]]

Input: group_cities(["Tokyo", "London", "Rome", "Donlon"]) => Output: [["Donlon", "London"], ["Rome"], ["Tokyo"]]

Input: group_cities(["Rome", "Rome", "Rome", "Donlon", "London"]) => Output: [["Donlon", "London"], ["Rome"]]

Input: group_cities(["Ab", "Aa"]) => Output: [["Aa"], ["Ab"]]

Input: group_cities([]) => Output: []
```

#

<br />

# Challenge 274 Spin the sentence

My solution -> *[274_spin_the_sentence](274_spin_the_sentence.py)*

## **_Task condition:_**

In this task you will have to modify a sentence so it meets the following rules:

- convert every word backwards that is:

```
longer than 6 characters
```

**OR**

```
has 2 or more "T" or "t" in it
```

- convert every word uppercase that is:

```
exactly 2 characters long
```

**OR**

```
before a comma
```

- convert every word to a "0" that is:

```
exactly one character long
```

**NOTES:**

```
Punctuation must not be touched. if a word is 6 characters long, and a "." is behind it,
it counts as 6 characters so it must not be flipped, but if a word is 7 characters long,
it must be flipped but the "." must stay at the end of the word.
-----------------------------------------------------------------------------------------
Only the first transformation applies to a given word, for example "companions,"
will be "snoinapmoc," and not "SNOINAPMOC,".
-----------------------------------------------------------------------------------------
As for special characters like apostrophes or dashes, they count as normal characters, 
so e.g "sand-colored" must be transformed to "deroloc-dnas".
```

### **_Examples_**

```
Input: spin_solve("Welcome.") => Output: "emocleW."

Input: spin_solve("If a man does not keep pace with his companions, perhaps it is because he hears a different drummer.") => Output: "IF 0 man does not keep pace with his snoinapmoc, spahrep IT IS esuaceb HE hears 0 tnereffid remmurd."

Input: spin_solve("As Grainier drove along in the wagon behind a wide, slow, sand-colored mare, clusters of orange butterflies exploded off the purple blackish piles of bear sign and winked and winked and fluttered magically like leaves without trees.") => Output: "AS reiniarG drove along IN the wagon behind 0 WIDE, SLOW, deroloc-dnas MARE, sretsulc OF orange seilfrettub dedolpxe off the purple hsikcalb piles OF bear sign and winked and winked and derettulf yllacigam like leaves tuohtiw trees."

Input: spin_solve("You should check the mileage on your car since you've been driving it so much, and because it's starting to make weird noises.") => Output: "You should check the egaelim ON your car since you've been gnivird IT SO MUCH, and esuaceb it's gnitrats TO make weird noises."

Input: spin_solve("Wherever you go, you can always find beauty.") => Output: "reverehW you GO, you can always find beauty."

Input: spin_solve("Action is indeed, commmmmmmming.") => Output: "Action IS INDEED, gnimmmmmmmmoc."

Input: spin_solve("Mother, please, help, me.") => Output: "MOTHER, PLEASE, HELP, ME."

Input: spin_solve("Jojojo, jojo, tata man kata.") => Output: "JOJOJO, JOJO, atat man kata."
```

#

<br />

# Challenge 275 Decipher Student Messages

My solution -> *[275_decipher_student_messages](275_decipher_student_messages.py)*

## **_Task condition:_**

Two students are giving each other test answers during a test. They don't want to be caught so they are sending each other coded messages.

For example one student is sending the following message: `"Answer to Number 5 Part b"`. He starts with a square grid (in this example a `5x5` grid) and he writes the message down, including with spaces:

```
Answe
r to 
Numbe
r 5 P
art b
```

He then starts writing the message down one column at a time, from the top to the bottom. The encoded message is now: `"ArNran u rstm5twob  e ePb"`

You are the teacher of this class. Your job is to decipher the messages and bust the students.

Complete the function that takes one parameter (`the encoded message`) and return the original message.

**Note**: The length of the string is always going to be a perfect square.

Have fun !!!

### **_Examples_**

```
Input: decipher_message("ArNran u rstm5twob  e ePb") => Output: "Answer to Number 5 Part b"

Input: decipher_message("ArNran u rstm8twob  e ePc") => Output: "Answer to Number 8 Part c"

Input: decipher_message("7660yyyay59y9y85") => Output: "7yy96y5y6y980ay5"

Input: decipher_message(" 5y7622a067 8y62") => Output: " 608526yy2767a 2"
```

#

<br />

# Challenge 276 Clocky Mc Clock-Face

My solution -> *[276_clocky_mc_clock_face](276_clocky_mc_clock_face.py)*

## **_Task condition:_**

Due to lack of maintenance the minute-hand has fallen off Town Hall clock face.

And because the local council has lost most of our tax money to an elaborate email scam there are no funds to fix the clock properly.

Instead, they are asking for volunteer programmers to write some code that tell the time by only looking at the remaining hour-hand!

What a bunch of cheapskates!

Can you do it?

Given the `angle` (in degrees) of the hour-hand, return the time in `12` hour `HH:MM` format. Round down to the nearest minute.

```
12:00 = 0 degrees

03:00 = 90 degrees

06:00 = 180 degrees

09:00 = 270 degrees

12:00 = 360 degrees
```

### **_Examples_**

```
Input: what_time_is_it(0) => Output: "12:00"

Input: what_time_is_it(360) => Output: "12:00"

Input: what_time_is_it(90) => Output: "03:00"

Input: what_time_is_it(180) => Output: "06:00"

Input: what_time_is_it(270) => Output: "09:00"

Input: what_time_is_it(30) => Output: "01:00"
```

**_NOTES:_**

- 0 <= `angle` <= 360;
- Do not make any `AM` or `PM` assumptions for the `HH:MM` result. They are indistinguishable for this task.
   - `3` o'clock is `03:00`, not `15:00`;
   - `7` minutes past midnight is `12:07`;
   - `7` minutes past noon is also `12:07`;

#

<br />

# Challenge 277 Primorial Of a Number

My solution -> *[277_primorial_of_a_number](277_primorial_of_a_number.py)*

## **_Task condition:_**

**Definition (Primorial Of a Number)**

_Is similar to factorial of a number, **In primorial**, not all the natural numbers get multiplied, **only prime numbers are multiplied to calculate the primorial of a number**. It's denoted with P<sub>#</sub> and it is the product of the first n prime numbers._

**Task**

_**Given** a number N, **calculate its primorial**._

**Notes**

_Only **positive** numbers will be passed (N > 0)._

**Input >> Output Examples:**

```
1 - num_primorial(3) ==> return (30)
```

**_Explanation:_**

_**Since** the passed number is (3), **then the primorial** should obtained by multiplying `2 * 3 * 5 = 30`._

Mathematically written as , **_P<sub>3</sub>#_ = 30**.

```
2 - num_primorial(5) ==> return (2310)
```

**_Explanation:_**

_**Since** the passed number is (5), **then the primorial** should obtained by multiplying `2 * 3 * 5 * 7 * 11 = 2310`._

Mathematically written as , **_P<sub>5</sub>#_ = 2310**.

```
3 - num_primorial(6) ==> return (30030)
```

**_Explanation:_**

_**Since** the passed number is (6), **then the primorial** should obtained by multiplying `2 * 3 * 5 * 7 * 11 * 13 = 30030`._

Mathematically written as , **_P<sub>6</sub>#_ = 30030**.

### **_Examples_**

```
Input: num_primorial(3) => Output: 30

Input: num_primorial(4) => Output: 210

Input: num_primorial(5) => Output: 2310

Input: num_primorial(8) => Output: 9699690

Input: num_primorial(9) => Output: 223092870
```

#

<br />

# Challenge 278 Sum of Two Integers

My solution -> *[278_sum_of_two_integers](278_sum_of_two_integers.py)*

## **_Task condition:_**

**Given** Two integers `a`, `b` , **find** `The sum` of them , **BUT You are not allowed** to use the operators `+` and `-`.

```
1 - add(5, 19) ==> return (24) 

2 - add(-27, 18) ==> return (-9)

3 - add(-14, -16) ==> return (-30)
```

### **_Examples_**

```
Input: add(1, 2) => Output: 3

Input: add(5, 19) => Output: 24

Input: add(23, 17) => Output: 40

Input: add(-14, -16) => Output: -30

Input: add(-50, -176) => Output: -226

Input: add(-10, -29) => Output: -39

Input: add(-13, 13) => Output: 0

Input: add(-27, 18) => Output: -9

Input: add(-90, 30) => Output: -60
```

**_NOTES:_**

- **The numbers** (`a, b`) may be positive, negative values or zeros.
- **Returning value** will be an integer.
- **Python**: `reduce`, `eval`, `exec`, `operator`, `.add`, `__add__`, `__sub__`, `.sub` are prohibited.

#

<br />

# Challenge 279 Fold an array

My solution -> *[279_fold_an_array](279_fold_an_array.py)*

## **_Task condition:_**

In this task you have to write a method that folds a given array of integers by the middle x-times.

An example says more than thousand words:

```
Fold 1-times:
[1,2,3,4,5] -> [6,6,3]

A little visualization (NOT for the algorithm but for the idea of folding):

 Step 1         Step 2        Step 3       Step 4       Step5
                     5/           5|         5\          
                    4/            4|          4\      
1 2 3 4 5      1 2 3/         1 2 3|       1 2 3\       6 6 3
----*----      ----*          ----*        ----*        ----*


Fold 2-times:
[1,2,3,4,5] -> [9,6]
```

As you see, if the count of numbers is odd, the middle number will stay. Otherwise the fold-point is between the middle-numbers, so all numbers would be added in a way.

The array will always contain numbers and will never be null. The parameter runs will always be a positive integer greater than `0` and says how many runs of folding your method has to do.

If an array with one element is folded, it stays as the same array.

The input array should not be modified!

### **_Examples_**

```
Input: fold_array([1, 2, 3, 4, 5], 1) => Output: [6, 6, 3]

Input: fold_array([1, 2, 3, 4, 5], 2) => Output: [9, 6]

Input: fold_array([1, 2, 3, 4, 5], 3) => Output: [15]

Input: fold_array([-9, 9, -8, 8, 66, 23], 1) => Output: [14, 75, 0]
```

#

<br />

# Challenge 280 Alphabet war - airstrike - letters massacre

My solution -> *[280_alphabet_war_airstrike_letters_massacre](280_alphabet_war_airstrike_letters_massacre.py)*

## **_Task condition:_**

There is a war... between alphabets!
There are two groups of hostile letters. The tension between `left side` letters and `right side` letters was too high and the war began. The letters called airstrike to help them in war - dashes and dots are spread throughout the battlefield. Who will win?

Write a function that accepts a fight string which consists of only `small letters` and `*` which represents a `bomb drop place`. Return who wins the fight after bombs are exploded. When the left side wins return `Left side wins!`, and when the right side wins return `Right side wins!`. In other cases, return `Let's fight again!`.

The left side letters and their power:

```
 w - 4
 p - 3 
 b - 2
 s - 1
```

The right side letters and their power:

```
 m - 4
 q - 3 
 d - 2
 z - 1
```

The other letters don't have power and are only victims. Sum up each side's letters' power values to determine which side wins. The `*` bombs kill the adjacent letters (i.e. `aa*aa` => `a___a`, `**aa**` => `______`);

```
"s*zz"           --> "Right side wins!"
"*zd*qm*wp*bs*"  --> "Let's fight again!"
"zzzz*s*"        --> "Right side wins!"
"www*www****z"   --> "Left side wins!"
```

### **_Examples_**

```
Input: alphabet_war("z") => Output: "Right side wins!"

Input: alphabet_war("****") => Output: "Let's fight again!"

Input: alphabet_war("z*dq*mw*pb*s") => Output: "Let's fight again!"

Input: alphabet_war("zdqmwpbs") => Output: "Let's fight again!"

Input: alphabet_war("zz*zzs") => Output: "Right side wins!"

Input: alphabet_war("sz**z**zs") => Output: "Left side wins!"

Input: alphabet_war("z*z*z*zs") => Output: "Left side wins!"

Input: alphabet_war("*wwwwww*z*") => Output: "Left side wins!"

Input: alphabet_war("w****z") => Output: "Let's fight again!"

Input: alphabet_war("mb**qwwp**dm") => Output: "Let's fight again!"
```

#

<br />

# Challenge 281 Seven-segment display: how many switches?

My solution -> *[281_seven_segment_display_how_many_switches](281_seven_segment_display_how_many_switches.py)*

## **_Task condition:_**

A *[seven-segment display](https://en.wikipedia.org/wiki/Segment_display#Seven-segment_display)* is an electronic device used to show decimal numerals. It consists of seven segments arranged in a rectangular shape. There are two vertical segments on each side and one horizontal segment at the top, middle, and bottom. By activating specific combinations of segments, the display can represent all decimal digits.

You are working on a maker project involving a seven-segment display component. Your goal is to verify its functionality and understand how it operates.

**Working with segments**

Digits are displayed with segments as follows:

```
 _     _  _       _   _  _   _   _
| | |  _| _| |_| |_  |_   | |_| |_|
|_| | |_  _|   |  _| |_|  | |_|  _|
```

A conventional way to indicate individual segments is to label them with letters `a`, `b`, `c`, `d`, `e`, `f`, `g`, arranged as follows:

```
 aaaa 
f    b
f    b
 gggg
e    c
e    c
 dddd
```

Each **segment** can switch its state from `off` to `on` or vice versa. Depending on the digit currently displayed, certain segments are `on` and others `off`. When a new digit is displayed, some segments may switch their state, while others may remain unchanged. Here are a few examples:

- when the display transitions from digit `6` to `8`, segment `b` turns `on`: the number of segment switches is `1`.
- when the display transitions from digit `2` to `3`, segment `e` turns `off` and segment `c` turns `on`: the number of segment switches is `2`.
- when the display transitions from blank state to digit `8`, `all` segments turn `on`: the number of segment switches is `7`.

One or more seven-segment displays can be arranged together to compose a display board. The amount of displays corresponds to the board size. For instance, a display board of size `4` can display any `4-digit` number from `0` to `9999`. When a number requires less digits then the display board size, it is displayed aligned to the right, and the components for the unused digits are blank.

**Your task**

Your task is to write a solution that takes two parameters:

- `size`: the size of the display board, i.e. the number of digits (size can be `1` or more)
- `sequence`: a sequence of integers, each composed of a number of digits between `1` and size

and returns the total number of segment switches performed by the display board throughout the sequence.

Note initially the display board is blank, meaning all segments for `all digit positions` are `off`, and upon completion the last number of the sequence remains displayed.

### **_Examples_**

```
Input: count_segment_switches(1, [0]) => Output: 6

Input: count_segment_switches(1, [1]) => Output: 2

Input: count_segment_switches(1, [2]) => Output: 5

Input: count_segment_switches(1, [3]) => Output: 5

Input: count_segment_switches(1, [4]) => Output: 4

Input: count_segment_switches(1, [5]) => Output: 5

Input: count_segment_switches(1, [6]) => Output: 6

Input: count_segment_switches(1, [7]) => Output: 3

Input: count_segment_switches(1, [8]) => Output: 7

Input: count_segment_switches(1, [9]) => Output: 6

Input: count_segment_switches(1, [2, 3, 7]) => Output: 9

Input: count_segment_switches(1, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) => Output: 34

Input: count_segment_switches(2, [14, 8, 0, 8, 11, 10, 12]) => Output: 27
```

#

<br />

# Challenge 282 One Line Task: The sum of a 3-dimensional array

My solution -> *[282_one_line_task_the_sum_of_a_3_dimensional_array](282_one_line_task_the_sum_of_a_3_dimensional_array.py)*

## **_Task condition:_**

Write a function `cube_matrix_sum()` that calculates the sum of the elements of a `3-dimensional` array.

The function should be one line long and less than `48` characters long.

Imports are prohibited.

```
cube_matrix = [
  [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
  [[10, 11, 12], [13, 14, 15], [16, 17, 18]],
  [[19, 20, 21], [22, 23, 24], [25, 26, 27]]
]
cube_matrix_sum(cube_matrix) == 378
```

All elements of an array of type int or float. There may be negative elements.

### **_Examples_**

```
cube_matrix_1 = [
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    [[10, 11, 12], [13, 14, 15], [16, 17, 18]],
    [[19, 20, 21], [22, 23, 24], [25, 26, 27]]
]
Input: cube_matrix_sum(cube_matrix_1) => Output: 378

cube_matrix_2 = [
    [[0, 1, 0], [-1, 0, 0], [0, 0, 0]],
    [[-1, 0, 0], [0, 0, 0], [1, 0, 0]],
    [[0, 0, 0], [1.1, 0, 0], [-1.1, 0, 0]]
]
Input: cube_matrix_sum(cube_matrix_2) => Output: 0
```

#

<br />

# Challenge 283 Custom Licence Plate

My solution -> *[283_custom_licence_plate](283_custom_licence_plate.py)*

## **_Task condition:_**

**Story**

In the fictional country of Bugliem, you can ask for a custom licence plate on your car, provided that it meets the followoing criteria:

- it's `2-8` characters long;
- it contains only letters `A-Z`, numbers `0-9`, and dashes `-`;
- letters and numbers are separated by a dash;
- it doesn't start or end with a dash, and it doesn't have consecutive dashes;
- it's not made up of numbers only;

You also have to pay 1000 local units to obtain one, although this will not be tested.

**Task**

To make the life of the local authorities easier (and get your driving record cleaned), you need to implement a function that accepts an ascii input string, and returns the number plate if possible.

You have to replace all special characters and spaces with dashes (consecutive characters should be replaced with a single dash), and truncate the result to maximum `8` characters (if longer). If the result complies with the above criteria, return it capitalized; otherwise return `"not possible"`.

```
"mercedes"    -->  "MERCEDES"
"anter69"     -->  "ANTER-69"
"1st"         -->  "1-ST"
"~c0d3w4rs~"  -->  "C-0-D-3"
"I'm cool!"   -->  "I-M-COOL"
"1337"        -->  "not possible"
```

### **_Examples_**

```
Input: licence_plate("mercedes") => Output: "MERCEDES"

Input: licence_plate("anter69") => Output: "ANTER-69"

Input: licence_plate("1st") => Output: "1-ST"

Input: licence_plate("~c0d3w4rs~") => Output: "C-0-D-3"

Input: licence_plate("I'm cool!") => Output: "I-M-COOL"

Input: licence_plate("1337") => Output: "not possible"
```

#

<br />

# Challenge 284 Sales report

My solution -> *[284_sales_report](284_sales_report.py)*

## **_Task condition:_**

Imagine you run a business selling some products. Every evening, you run a program that generates a report on the day's sales. The products are grouped into product groups and the report tells you the day's revenue for each product, group, and the grand total. The program takes as input a sequence of tuples (`product_id`, `group_id`, `value`), where `value` is the value sold for for each of the given products. The input is subject to the following constraints:

1. Each `product` has a unique `product_id` consisting of a `string of four digits`.
2. Each `product` belongs to a `unique group`.
3. Each `group` has a unique `group_id` consisting of a `string of three digits`.
4. The input may contain multiple tuples with the same `product_id`.
5. The `value` reported for a product is the `sum of the values` of all tuples that have the product's `product_id`.
6. The input is sorted by `group_id` and then by `product_id`.
7. The value is given as a positive integer.
8. The type of the input is unknown other than that it is iterable.

The output of the program is a string that, when printed, follows the format of the following example:

```
Group: 001
    Product: 0001 Value:     12
    Product: 0012 Value:   1032
    Group total:                  1044

Group: 007                
    Product: 0027 Value:    207
    Product: 0112 Value:  12119
    Product: 1009 Value:    200
    Group total:                 12526

Total:                           13570
```

Do not use tabs in the output, but make sure to insert the correct amount of spaces. Do not include any whitespace at the end of a line. The values may have up to `six digits` and a `single space` separates each column. The `groups` must appear in `ascending order` of their `group_id`. The `products` within each group must appear in `ascending order` of their `product_id`.

Write a function `generate_report(records)` that generates the report for given input records.

Example: Let the input be:

```
[('0001', '001', 12), ('0012', '001', 1000), ('0012', '001', 32), ('0027', '007', 207), ('0112', '007', 12119), ('1009', '007', 200)] 
```

Then the output shall be as shown in the example above.

### **_Examples_**

```
records = (
    ("0001", "001", 12),
    ("0012", "001", 1000),
    ("0012", "001", 32),
    ("0027", "007", 207),
    ("0112", "007", 12119),
    ("1009", "007", 200)
)

Input: generate_report([])
Output: "Total:                               0"

Input: generate_report(records[:1])
Output: """\
Group: 001
    Product: 0001 Value:     12
    Group total:                    12

Total:                              12"""

Input: generate_report(records[:2])
Output: """\
Group: 001
    Product: 0001 Value:     12
    Product: 0012 Value:   1000
    Group total:                  1012

Total:                            1012"""

Input: generate_report(records)
Output: """\
Group: 001
    Product: 0001 Value:     12
    Product: 0012 Value:   1032
    Group total:                  1044

Group: 007
    Product: 0027 Value:    207
    Product: 0112 Value:  12119
    Product: 1009 Value:    200
    Group total:                 12526

Total:                           13570"""
```

#

<br />

# Challenge 285 Simple Fun #283: Censor The Forbidden Words

My solution -> *[285_simple_fun_283_censor_the_forbidden_words](285_simple_fun_283_censor_the_forbidden_words.py)*

## **_Task condition:_**

`Codewars Weekly` has gained popularity in the past months and is receiving lots of fan letters. Unfortunately, some of the readers use offensive words and the editor wants to keep the magazine family friendly.

To manage this, you have been asked to implement a censorship algorithm. You will be given the fan letter `text` and a list of `forbidden_words`. Your algorithm should replace all occurrences of the forbidden words in the text with sequences of asterisks of the same length.

Be careful to censor only words, no one want to see `"classic"` spelled as `"cl***ic"`.

**Input / Output**

`[input]` string `text`

Text to censor, composed of mixed case English (or non-English, for random cases) words separated by a single whitespace character each. No punctuation is used. All words may consist of Latin alphabet letters only.

`[input]` string array `forbidden_words`

The list of words to censor, all in lowercase.

`[output]` a string

The censored text. Its length should be the same as the length of text.

For `text = "The cat does not like the fire"` and `forbiddenWords = ["cat","fire"]`, the output should be `"The *** does not like the ****"`.

### **_Examples_**

```
Input: censor_this("The cat does not like the fire", ["cat", "fire"]) => Output: "The *** does not like the ****"

Input: censor_this("The cat does not like the therapy", ["the", "like"]) => Output: "*** cat does not **** *** therapy"

Input: censor_this("Javascript is the BEST programming language and LOLCODE is the Worst", ["worst", "best"]) => Output: "Javascript is the **** programming language and LOLCODE is the *****"

Input: censor_this("A bald eagle is a worthy adversary", ["bald", "a"]) => Output: "* **** eagle is * worthy adversary"

Input: censor_this("The MAGIC words are fiz buzz and plaf", []) => Output: "The MAGIC words are fiz buzz and plaf"

Input: censor_this("The MAGIC words are fiz buzz and plaf", ["fluzz", "z", "ping", "narf", "tedd", "troz", "zort"]) => Output: "The MAGIC words are fiz buzz and plaf"
```

#

<br />

# Challenge 286 SMS Lottery Bet Validator

My solution -> *[286_sms_lottery_bet_validator](286_sms_lottery_bet_validator.py)*

## **_Task condition:_**

**Story**

You were asked to write a simple validator for a company that is planning to introduce lottery betting via text messages. The same validator will be used for multiple games: e.g. `5 out of 90`, `7 out of 35`, etc. (`N out of M`).

The text messages should contain exactly `N` unique numbers between `1` and `M` (both included), separated by a comma (`,`) and/or `space(s)`. Any other character makes the bet invalid.

**Your task**

You receive the game type and the user's text message as input, and you need to check if the bet is valid or not. If it's `valid`, return the chosen `numbers as a list`, sorted in `increasing order`. If it's invalid, return `None`.

**Note**: Leading and trailing spaces will not be tested. Tabs, newlines and other whitespaces are not tested either. Think of a classic Nokia 3310 user for reference :-).

```
validate_bet([5, 90], "1 2 3 4 5")       -->  [1, 2, 3, 4, 5]
validate_bet([5, 90], "5 , 3, 1  4,2")   -->  [1, 2, 3, 4, 5]
validate_bet([5, 90], "1, 2; 3, 4, 5")   -->  None
validate_bet([5, 90], "1, 2, 3, 4")      -->  None
validate_bet([5, 90], "1, 2, 3, 4, 95")  -->  None
```

### **_Examples_**

```
Input: validate_bet([5, 90], "1 2 3 4 5") => Output: [1, 2, 3, 4, 5]

Input: validate_bet([5, 90], "5 , 3, 1  4,2") => Output: [1, 2, 3, 4, 5]

Input: validate_bet([5, 90], "1, 2, 3; 4, 5") => Output: None

Input: validate_bet([5, 90], "1, 2, 3, 4") => Output: None

Input: validate_bet([5, 90], "1, 2, 3, 4, 95") => Output: None
```

#

<br />

# Challenge 287 Character limits: How long is your piece of string?

My solution -> *[287_character_limits_how_long_is_your_piece_of_string](287_character_limits_how_long_is_your_piece_of_string.py)*

## **_Task condition:_**

Cara is applying for several different jobs. The online application forms ask her to respond within a specific character count. Cara needs to check that her answers fit into the character limit.

Annoyingly, some application forms count spaces as a character, and some don't.

Your challenge:

Write Cara a function `char_check()` with the arguments:

- `"text"`: a string containing Cara's answer for the question
- `"max"`: a number equal to the maximum number of characters allowed in the answer
- `"spaces"`: a boolean which is `True` if spaces are included in the character count and `False` if they are not

The function `char_check()` should return an array: `[True, "Answer"]`, where `"Answer"` is equal to the original text, if Cara's answer is short enough.

If her answer `"text"` is too long, return an array: `[False, "Answer"]`. The second element should be the original `"text"` string truncated to the length of the limit.

When the `"spaces"` argument is `False`, you should remove the spaces from the `"Answer"`.

For example:

- `char_check("Cara Hertz", 10, True)` should return `[True, "Cara Hertz"]`
- `char_check("Cara Hertz", 9, False)` should return `[True, "CaraHertz"]`
- `char_check("Cara Hertz", 5, True)` should return `[False, "Cara"]`
- `char_check("Cara Hertz", 5, False)` should return `[False, "CaraH"]`

### **_Examples_**

```
Input: char_check("I am applying for the role of Base Manager on Titan.", 60, True)
Output: [True, 'I am applying for the role of Base Manager on Titan.']

Input: char_check("I am looking to relocate to the vicinity of Saturn for family reasons.", 70, True)
Output: [True, 'I am looking to relocate to the vicinity of Saturn for family reasons.']

Input: char_check("As Deputy Base Manager on Phobos for five Martian years, I have significant relevant experience.", 90, False)
Output: [True, 'AsDeputyBaseManageronPhobosforfiveMartianyears,Ihavesignificantrelevantexperience.']

Input: char_check("A challenging career moment came with the rapid depletion of water supplies on Phobos.", 80, False)
Output: [True, 'AchallengingcareermomentcamewiththerapiddepletionofwatersuppliesonPhobos.']

Input: char_check("Despite what some have suggested, this had nothing to do with the decorative fountains I had installed in my private quarters.", 100, False)
Output: [False, 'Despitewhatsomehavesuggested,thishadnothingtodowiththedecorativefountainsIhadinstalledinmyprivatequa']

Input: char_check("Anyway what sort of society would we be if a Deputy Base Manager couldn't allow herself a few luxuries?", 70, False)
Output: [False, "AnywaywhatsortofsocietywouldwebeifaDeputyBaseManagercouldn'tallowherse"]

Input: char_check("I swiftly resolved the situation with base-wide water rationing.", 60, True)
Output: [False, 'I swiftly resolved the situation with base-wide water ration']

Input: char_check("After four Martian weeks of not washing, several colonists complained of the smell.", 80, True)
Output: [False, 'After four Martian weeks of not washing, several colonists complained of the sme']

Input: char_check("But, as I pointed out, anyone complaining about standing downwind was lying. There was no wind.", 75, True)
Output: [False, 'But, as I pointed out, anyone complaining about standing downwind was lying']

Input: char_check("I have no notice period on Phobos. I can start immediately.", 50, True)
Output: [False, 'I have no notice period on Phobos. I can start imm']
```

#

<br />

# Challenge 288 Fat Fingers

My solution -> *[288_fat_fingers](288_fat_fingers.py)*

## **_Task condition:_**

Freddy has a really fat left pinky finger, and every time Freddy tries to type an `A`, he accidentally hits the `CapsLock` key!

Given a string that Freddy wants to type, emulate the keyboard misses where each `A` supposedly pressed is replaced with `CapsLock`, and return the string that Freddy actually types. It doesn't matter if the `A` in the string is capitalized or not. When `CapsLock` is enabled, capitalization is reversed, but punctuation is not affected.

```
"The quick brown fox jumps over the lazy dog."
-> "The quick brown fox jumps over the lZY DOG."

"The end of the institution, maintenance, and administration of government, is to secure the existence of the body politic, to protect it, and to furnish the individuals who compose it with the power of enjoying in safety and tranquillity their natural rights, and the blessings of life: and whenever these great objects are not obtained, the people have a right to alter the government, and to take measures necessary for their safety, prosperity and happiness."
-> "The end of the institution, mINTENnce, ND dministrTION OF GOVERNMENT, IS TO SECURE THE EXISTENCE OF THE BODY POLITIC, TO PROTECT IT, nd to furnish the individuLS WHO COMPOSE IT WITH THE POWER OF ENJOYING IN Sfety ND TRnquillity their nTURl rights, ND THE BLESSINGS OF LIFE: nd whenever these greT OBJECTS re not obtINED, THE PEOPLE Hve  RIGHT TO lter the government, ND TO Tke meSURES NECESSry for their sFETY, PROSPERITY nd hPPINESS."

"aAaaaaAaaaAAaAa"
-> ""
```

### **_Examples_**

```
Input: fat_fingers("The quick brown fox jumps over the lazy dog.") => Output: "The quick brown fox jumps over the lZY DOG."

Input: fat_fingers("aAaaaaAaaaAAaAa") => Output: ""

Input: fat_fingers("The end of the institution, maintenance, and administration of government, is to secure the existence of the body politic, to protect it, and to furnish the individuals who compose it with the power of enjoying in safety and tranquillity their natural rights, and the blessings of life: and whenever these great objects are not obtained, the people have a right to alter the government, and to take measures necessary for their safety, prosperity and happiness.") => Output: "The end of the institution, mINTENnce, ND dministrTION OF GOVERNMENT, IS TO SECURE THE EXISTENCE OF THE BODY POLITIC, TO PROTECT IT, nd to furnish the individuLS WHO COMPOSE IT WITH THE POWER OF ENJOYING IN Sfety ND TRnquillity their nTURl rights, ND THE BLESSINGS OF LIFE: nd whenever these greT OBJECTS re not obtINED, THE PEOPLE Hve  RIGHT TO lter the government, ND TO Tke meSURES NECESSry for their sFETY, PROSPERITY nd hPPINESS."

Input: fat_fingers("") => Output: ""

Input: fat_fingers("a99&a6/<a}") => Output: "99&6/<}"

Input: fat_fingers("Freddy is pretty good with his fingers right now!") => Output: "Freddy is pretty good with his fingers right now!"

Input: fat_fingers("abABaBabAb") => Output: "BBbbB"

Input: fat_fingers("Important messaGe!") => Output: "ImportNT MESSGe!"
```

#

<br />

# Challenge 289 Text align right

My solution -> *[289_text_align_right](289_text_align_right.py)*

## **_Task condition:_**

Your task is to emulate text justify right in monospace font. You will be given a `single-lined text` and the expected `justification width`. The longest word will never be greater than this width.

Here are the rules:

- Use spaces to fill in the gaps on the left side of the words.
- Each line should contain as many words as possible.
- Use `'\n'` to separate lines.
- Gap between words can't differ by more than `one space`.
- Lines should end with a word not a space.
- `'\n'` is not included in the length of a line.
- Last line should not contain `'\n'`.

Example with `width=30`:

```
        Bacon ipsum dolor amet
excepteur ut kevin burgdoggen,
   shankle cupim dolor officia
       ground round id ullamco
   deserunt nisi. Commodo tail
    qui salami, brisket boudin 
tri-tip. Labore flank laboris,
  cow enim proident aliqua sed
      hamburger consequat. Sed
     consequat ut non bresaola
   capicola shoulder excepteur
 veniam, bacon kevin. Pastrami
   shank laborum est excepteur
 non eiusmod bresaola flank in
nostrud. Corned beef ex pig do
   kevin filet mignon in irure
 deserunt ipsum qui duis short
        loin. Beef ribs dolore
  meatball officia rump fugiat
  in enim corned beef non est.
```

### **_Examples_**

```
Input: align_right("abc def", 10) => Output: '   abc def'

Input: align_right("I take up the whole line", 24) => Output: 'I take up the whole line'

Input: align_right("Two lines, I am", 10) => Output: 'Two lines,\n      I am'
```

#

<br />

# Challenge 290 Make everyone happy :)

My solution -> *[290_make_everyone_happy](290_make_everyone_happy.py)*

## **_Task condition:_**

We often use smiley faces in correspondence with other people. They allow us to quickly show our reaction to the person(s) we are talking to.

But one day you wanted to make your correspondence more joyful. So today you have the opportunity to make it happen.

Your task will be to replace sad emoticons with funny ones.

The emoticons, will be represented from:

- Eyes: marked as `:`, `;` or `=`
- Nose (optional): marked as `-` or `~`
- Mouth: marked as `(` or `[`

```
smile("Howdy :(")  // should return "Howdy :)"
smile("Never be sad =[")  // should return "Never be sad =]"
smile("Change this `=(` and this `:[`")  // should return "Change this `=)` and this `:]`"
```

### **_Examples_**

```
Input: smile('Howdy :(') => Output: 'Howdy :)'

Input: smile('Never be sad =[') => Output: 'Never be sad =]'

Input: smile('It\'s been raining all day ;-(') => Output: 'It\'s been raining all day ;-)'

Input: smile('My friend got married ;~[') => Output: 'My friend got married ;~]'

Input: smile('Change this `=(` and this `:[`') => Output: 'Change this `=)` and this `:]`'

Input: smile('Funny smileys: ;~[ :( :-( :~[ :-[') => Output: 'Funny smileys: ;~] :) :-) :~] :-]'

Input: smile('The list of positive numbers is [1,2,3,4...]') => Output: 'The list of positive numbers is [1,2,3,4...]'

Input: smile('(((-)(((-)))(-)))') => Output: '(((-)(((-)))(-)))'
```

#

<br />

# Challenge 291 Clay Pigeon Shooting

My solution -> *[291_clay_pigeon_shooting](291_clay_pigeon_shooting.py)*

## **_Task condition:_**

Pete and his mate Phil are out in the countryside shooting clay pigeons with a shotgun - amazing fun.

They decide to have a competition. `3` rounds, `2` shots each. Winner is the one with the most hits.

Some of the clays have something attached to create lots of smoke when hit, guarenteed by the packaging to generate "real excitement!" (genuinely this happened). None of the explosive things actually worked, but for this task lets say they did.

For each round you will receive the following format:

`[{"P1": "XX", "P2": "XO"}, True]`

That is an array containing an object and a boolean. `P1` represents `Pete`, `P2` represents `Phil`. `X` represents a `hit` and `O` represents a `miss`. If the boolean is `True`, any hit is worth `2`. If it is `False`, any hit is worth `1`.

Find out who won. If it's `Pete`, return `"Pete Wins!"`. If it is `Phil`, return `"Phil Wins!"`. If the scores are `equal`, return `"Draw!"`.

Note that as there are three rounds, the actual input (`x`) will look something like this:

`[[{"P1": "XX", "P2": "XO"}, True], [{"P1": "OX", "P2": "OO"}, False], [{"P1": "XX", "P2": "OX"}, True]]`

### **_Examples_**

```
Input: shoot([[{"P1": "XX", "P2": "XO"}, True], [{"P1": "OX", "P2": "OO"}, False], [{"P1": "XX", "P2": "OX"}, True]]) => Output: "Pete Wins!"

Input: shoot([[{"P1": "XX", "P2": "XO"}, False], [{"P1": "OX", "P2": "XX"}, False], [{"P1": "OO", "P2": "XX"}, True]]) => Output: "Phil Wins!"

Input: shoot([[{"P1": "OO", "P2": "XX"}, False], [{"P1": "OO", "P2": "XX"}, False], [{"P1": "XX", "P2": "OO"}, True]]) => Output: "Draw!"

Input: shoot([[{"P1": "XX", "P2": "XX"}, True], [{"P1": "XX", "P2": "OX"}, False], [{"P1": "OO", "P2": "OX"}, True]]) => Output: "Phil Wins!"

Input: shoot([[{"P1": "XX", "P2": "XX"}, True], [{"P1": "OO", "P2": "OO"}, False], [{"P1": "XX", "P2": "XX"}, True]]) => Output: "Draw!"
```

#

<br />

# Challenge 292 Count the photos!

My solution -> *[292_count_the_photos](292_count_the_photos.py)*

## **_Task condition:_**

In a string we describe a road. There are cars that move to the right and we denote them with `">"` and cars that move to the left and we denote them with `"<"`. There are also cameras that are indicated by: `"."`.

A camera takes a photo of a car if it moves to the direction of the camera.

Your task is to write a function such that, for the input string that represents a road as described, returns the total number of photos that were taken by the cameras. The complexity should be strictly `O(N)` in order to pass all the tests.

```
For ">>." -> 2 photos were taken
For ".>>" -> 0 photos were taken
For ">.<." -> 3 photos were taken
For ".><.>>.<<" -> 11 photos were taken
```

### **_Examples_**

```
Input: count_photos(">.>..<") => Output: 8

Input: count_photos(".><.>>.<<") => Output: 11

Input: count_photos(".>>>") => Output: 0

Input: count_photos(">..<<.>.<.") => Output: 15

Input: count_photos(".<>>..><.<<<<<.") => Output: 34

Input: count_photos("<..>>..>>.><.<.><..<") => Output: 57

Input: count_photos("<<.") => Output: 0

Input: count_photos(">>><<<") => Output: 0

Input: count_photos("..<>.>>.><>>.<<<.<>>.>.>>>>>..><<.>.>>..>.>>><><>.") => Output: 248
```

#

<br />

# Challenge 293 Frog jumping

My solution -> *[293_frog_jumping](293_frog_jumping.py)*

## **_Task condition:_**

**Help the frog to find a way to freedom**

You have an array of integers and have a frog at the first position:

`[Frog, int, int, int, ..., int]`

The integer itself may tell you the length and the direction of the jump:

```
For instance:
 2 = jump two indices to the right
-3 = jump three indices to the left
 0 = stay at the same position
```

Your objective is to find how many jumps are needed to jump out of the array.

Return `-1` if Frog can't jump out of the array.

```
Example:
array = [1, 2, 1, 5]; 
jumps = 3  (1 -> 2 -> 5 -> <jump out>)
```

_All tests for this task are randomly generated._

### **_Examples_**

```
Input: solution([1, 2, 2, -1]) => Output: 4

Input: solution([1, 2, 1, 5]) => Output: 3

Input: solution([1, -1]) => Output: -1
```

#

<br />

# Challenge 294 String Shortener (shrink)

My solution -> *[294_string_shortener_shrink](294_string_shortener_shrink.py)*

## **_Task condition:_**

Write a function that shortens a string to a given length. Instead of cutting the string from the end, your function will shorten it from the middle like shrinking.

For example:

```
sentence = "The quick brown fox jumps over the lazy dog"
res = shorten(sentence, 27)

res === "The quick br...the lazy dog"
```

Your function should also accept an optional argument `glue` to get the parts together.

```
sentence = "The quick brown fox jumps over the lazy dog"
res = shorten(sentence, 27, '---')

res === "The quick br---the lazy dog"
```

**Rules are simple:**

- Result must always be equal to the given `length`.
- Only exception to above rule is, when string is already shorter than given length. In that case string should be returned untouched.
- If no `glue` is sent `...` should be used by default.
- If `glue` cannot go exactly in the `middle`, `second part` should be `longer`.
- If `glue` cannot fit in the shortened string, string should be shortened without shrinking.
   - meaning; `shorten('hello world', 5, '....')` should return `hello` because `4` char `glue` cannot fit in the shortened string.
   - `glue` must have at least `1` char on both ends. Example minimum `h...d`, results `....d` or `h....` are not excepted.
- You can assume you'll always receive a string as the sentence and the `glue`. And integer number for the length.
- Think about other possible edge cases, there are some surprises.

### **_Examples_**

```
Input: shorten("The quick brown fox jumps over the lazy dog", 27) => Output: "The quick br...the lazy dog"

Input: shorten("The quick brown fox jumps over the lazy dog", 27, "----") => Output: "The quick b----the lazy dog"
```

#

<br />

# Challenge 295 N smallest elements in original order

My solution -> *[295_n_smallest_elements_in_original_order](295_n_smallest_elements_in_original_order.py)*

## **_Task condition:_**

Your task is to write a function that does just what the title suggests (so, fair warning, be aware that you are not getting out of it just throwing a lame basic sorting method there) with a list of integers and the expected number `n` of smallest elements to return.

**Also:**

- the number of elements to be returned cannot be higher than the list length;
- elements can be duplicated;
- in case of duplicates, just return them according to the original order (see third example for more clarity).

Same examples and more in the test cases:

| Array              | N   | Expected     |
| :----------------- | :-- | :----------- |
| `[1, 2, 3, 4, 5]`  | `3` | `[1, 2, 3]`  |
| `[5, 4, 3, 2, 1]`  | `3` | `[3, 2, 1]`  |
| `[1, 2, 3, 4, 1]`  | `3` | `[1, 2, 1]`  |
| `[1, 2, 3, -4, 0]` | `3` | `[1, -4, 0]` |
| `[1, 2, 3, 4, 5]`  | `0` | `[]`         |

### **_Examples_**

```
Input: first_n_smallest([1, 2, 3, 4, 5], 3) => Output: [1, 2, 3]

Input: first_n_smallest([5, 4, 3, 2, 1], 3) => Output: [3, 2, 1]

Input: first_n_smallest([1, 2, 3, 1, 2], 3) => Output: [1, 2, 1]

Input: first_n_smallest([1, 2, 3, -4, 0], 3) => Output: [1, -4, 0]

Input: first_n_smallest([1, 2, 3, 4, 5], 0) => Output: []

Input: first_n_smallest([1, 2, 3, 4, 5], 5) => Output: [1, 2, 3, 4, 5]

Input: first_n_smallest([1, 2, 3, 4, 2], 4) => Output: [1, 2, 3, 2]

Input: first_n_smallest([2, 1, 2, 3, 4, 2], 2) => Output: [2, 1]

Input: first_n_smallest([2, 1, 2, 3, 4, 2], 3) => Output: [2, 1, 2]

Input: first_n_smallest([2, 1, 2, 3, 4, 2], 4) => Output: [2, 1, 2, 2]
```

#

<br />

# Challenge 296 Mix Fruit Juice

My solution -> *[296_mix_fruit_juice](296_mix_fruit_juice.py)*

## **_Task condition:_**

**Story**

Jumbo Juice makes a fresh juice out of fruits of your choice. Jumbo Juice charges `$5` for `regular fruits` and `$7` for `special ones`. `Regular fruits` are `Banana`, `Orange`, `Apple`, `Lemon` and `Grapes`. `Special ones` are `Avocado`, `Strawberry` and `Mango`. `Others fruits` that are not listed are also available upon request. Those `extra special fruits` cost `$9` per each. There is no limit on how many fruits she/he picks.The price of a cup of juice is the mean of price of chosen fruits. In case of decimal number (ex. `$5.99`), output should be the `nearest integer` (use the standard rounding function).

**Input**

The function will receive an array of strings, each with the name of a fruit. The recognition of `names` should be `case insensitive`. There is no case of an empty array input.

```
["Mango", "Banana", "Avocado"] //the price of this juice bottle is (7 + 5 + 7) / 3 = $6 ($6.333333...)
```

### **_Examples_**

```
Input: mix_fruit(["banana", "mango", "avocado"]) => Output: 6

Input: mix_fruit(["melon", "Mango", "kiwi"]) => Output: 8

Input: mix_fruit(["watermelon", "cherry", "avocado"]) => Output: 8

Input: mix_fruit(["watermelon", "lime", "tomato"]) => Output: 9

Input: mix_fruit(["blackBerry", "coconut", "avocado"]) => Output: 8

Input: mix_fruit(["waterMelon", "mango"]) => Output: 8

Input: mix_fruit(["watermelon", "pEach"]) => Output: 9

Input: mix_fruit(["watermelon", "Orange", "grapes"]) => Output: 6

Input: mix_fruit(["watermelon"]) => Output: 9

Input: mix_fruit(["BlACKbeRrY", "cOcONuT", "avoCaDo"]) => Output: 8
```

#

<br />

# Challenge 297 Basics 06: Reversing and Combining Text

My solution -> *[297_basics_06_reversing_and_combining_text](297_basics_06_reversing_and_combining_text.py)*

## **_Task condition:_**

Your task is to **_Reverse and Combine Words_**. It's not too difficult, but there are some things you have to consider...

**So what to do?**

**Input**: String containing different "words" separated by spaces

```
1. More than one word? Reverse each word and combine first with second, third with fourth and so on...
   (odd number of words => last one stays alone, but has to be reversed too)
2. Start it again until there's only one word without spaces
3. Return your result...
```

**Some easy examples**:

```
Input:  "abc def"
Output: "cbafed"

Input:  "abc def ghi 123"
Output: "defabc123ghi"

Input:  "abc def gh34 434ff 55_eri 123 343"
Output: "43hgff434cbafed343ire_55321"
```

I think it's clear?! First there are some static tests, later on random tests too...

**Hope you have fun! :-)**

### **_Examples_**

```
Input: reverse_and_combine_text("abc def") => Output: "cbafed"

Input: reverse_and_combine_text("abc def ghi jkl") => Output: "defabcjklghi"

Input: reverse_and_combine_text("dfghrtcbafed") => Output: "dfghrtcbafed"

Input: reverse_and_combine_text("234hh54 53455 sdfqwzrt rtteetrt hjhjh lllll12  44") => Output: "trzwqfdstrteettr45hh4325543544hjhjh21lllll"

Input: reverse_and_combine_text("sdfsdf wee sdffg 342234 ftt") => Output: "gffds432243fdsfdseewttf"
```

#

<br />

# Challenge 298 Odd-heavy Array

My solution -> *[298_odd_heavy_array](298_odd_heavy_array.py)*

## **_Task condition:_**

An array of integers is defined to be odd-heavy if it contains at least one odd element and every odd number in it is greater than any even number in it.

Write a function that accepts an integer array and returns whether the array is odd-heavy.

```
Array [11, 4, 9, 2, 8] is odd-heavy,
because its odd elements [11, 9] are greater than all the even elements [4, 2, 8]

Array [11, 4, 9, 2, 3, 10] is not odd-heavy,
because one of its even elements (10 from [4, 2, 10]) is greater than two of
its odd elements (9 and 3 from [11, 9, 3])

Array [] is not odd-heavy,
because it does not contain any odd numbers

Array [3] is odd-heavy,
because it does not contain any even numbers.
```

### **_Examples_**

```
Input: is_odd_heavy([0, 2, 19, 4, 4]) => Output: True

Input: is_odd_heavy([1, -2, -1, 2]) => Output: False

Input: is_odd_heavy([-3, 2, 1, 3, -1, -2]) => Output: False

Input: is_odd_heavy([3, 4, -2, -3, -2]) => Output: False

Input: is_odd_heavy([-1, 1, -2, 2, -2, -2, -4, 4]) => Output: False

Input: is_odd_heavy([-1, -2, 21]) => Output: True

Input: is_odd_heavy([0, 0, 0, 0]) => Output: False

Input: is_odd_heavy([0, -1, 1]) => Output: False

Input: is_odd_heavy([0, 2, 3]) => Output: True

Input: is_odd_heavy([0]) => Output: False

Input: is_odd_heavy([]) => Output: False

Input: is_odd_heavy([1]) => Output: True

Input: is_odd_heavy([0, 1, 2, 3, 4, 0, -2, -1, -4, -3]) => Output: False

Input: is_odd_heavy([1, -1, 3, -1]) => Output: True

Input: is_odd_heavy([1, -1, 2, -2, 3, -3, 0]) => Output: False

Input: is_odd_heavy([3]) => Output: True

Input: is_odd_heavy([2, 4, 6]) => Output: False

Input: is_odd_heavy([-2, -4, -6, -8, -11]) => Output: False
```

#

<br />

# Challenge 299 Find within array

My solution -> *[299_find_within_array](299_find_within_array.py)*

## **_Task condition:_**

We'll create a function that takes in two parameters:

- a sequence (length and types of items are irrelevant).
- a function (value, index) that will be called on members of the sequence and their index. The function will return either true or false.

Your function will iterate through the members of the sequence in order until the provided function returns `True`; at which point your function will return that item's `index`.

If the function given returns `False` for all members of the sequence, your function should return `-1`.

```
true_if_even = lambda value, index: value % 2 == 0
find_in_array([1, 3, 5, 6, 7], true_if_even) # --> 3
```

### **_Examples_**

```
def true_if_even(v, i): return v % 2 == 0

Input: find_in_array([], true_if_even) => Output: -1

Input: find_in_array([1, 3, 5, 6, 7], true_if_even) => Output: 3

Input: find_in_array([2, 4, 6, 8], true_if_even) => Output: 0

================================================================

def never_true(v, i): return False

Input: find_in_array([2, 4, 6, 8], never_true) => Output: -1

================================================================

def true_if_value_equals_index(v, i): return v == i

Input: find_in_array([13, 5, 3, 1, 4, 5], true_if_value_equals_index) => Output: 4

================================================================

def true_if_length_equals_index(v, i): return len(v) == i

Input: find_in_array(["one", "two", "three", "four", "five", "six"], true_if_length_equals_index) => Output: 4

Input: find_in_array(["bc", "af", "d", "e"], true_if_length_equals_index) => Output: -1
```

#

<br />