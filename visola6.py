  # def anagram(words1, words2):
  #     if len(words1) == len(words2):
  #
  #         print(f"{words1} -> {words2}")
  #         return True
  #     else
  #         return False

def is_anagram(word1, word2):
      # Normalize words (remove spaces & lowercase)
      word1 = word1.replace(" ", "").lower()
      word2 = word2.replace(" ", "").lower()

      # Compare sorted characters
      return sorted(word1) == sorted(word2)



  # Example usage:
print(is_anagram("police", "silent"))  # True
print(is_anagram("hello", "world"))  # False

