# 31. Find the longest substring without repeating characters.
# Example: "abcabcbb" → 3 ("abc")

def longest_substring(s):
    bucket = set()  # Store characters without repetition
    max_len = 0     # Store the maximum substring length
    left = 0        # Starting index of the substring

    for right in range(len(s)):  # Move through the string
        ch = s[right]  # Get the current character

        # If the character is already present in the set
        if ch in bucket:

            # Remove characters from the left until the
            # repeated character is removed
            while s[right] in bucket:
                bucket.remove(s[left])
                left += 1

        bucket.add(s[right])  # Add the current character to the set

        # Calculate the current substring length
        if (right - left + 1) > max_len:
            max_len = right - left + 1

    return max_len  # Return the longest substring length


s = 'abcabcbb'
print(longest_substring(s))  # Output: 3


