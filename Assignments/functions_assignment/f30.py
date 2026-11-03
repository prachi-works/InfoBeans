
# 30. Find the longest common prefix among a list of strings.
# Example: ["flower", "flow", "flight"] → "fl"

def longest_prefix(s):

    if not s:  # Check if the list is empty
        return ''

    first = s[0]  # Take the first word as a reference ("flower")
    res = ''  # Store the common prefix

    for i in range(len(first)):  # Check each character of the first word

        for word in s:  # Check every word in the list

            # Stop if the word ends or the character does not match
            # the character at the same index in the first word
            if i >= len(word) or word[i] != first[i]:
                return res  # Return the prefix found so far

        res += first[i]  # Add the character if all words match

    return res  # Return the final common prefix


s = ['flower', 'flow', 'flight']
print(longest_prefix(s))  # Output: fl
