import re

def extract_yt_term(command):
    #define a reguler expression pattern to capture the song name
    pattern = r'play\s+(.*?)\s+on\s+youtube'
    #the re.search to find the match is command
    match = re.search(pattern, command, re.IGNORECASE)
    #if a match is found, return the extracted song name; otherwise return none
    return match.group(1) if match else None


#### 6. Make Helper Function to remove unwanted words from query

def remove_words(input_string, words_to_remove):
    # Split the input string into words
    words = input_string.split()

    # Remove unwanted words
    filtered_words = [word for word in words if word.lower() not in words_to_remove]

    # Join the remaining words back into a string
    result_string = ' '.join(filtered_words)

    return result_string

# #### 7. Example of Helper Function    #(He fakt Demo sathi hot)
# #Example usage
# input_string = "make a phone call to Tushar kumbhar(Amg)"
# words_to_remove = ['make', 'a', 'to', 'phone', 'call', 'send', 'message', 'wahtsapp', '']

# result = remove_words(input_string, words_to_remove)
# print(result)
