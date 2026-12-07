word_limitation = input().strip().lower()
word_compulsory = input().strip().lower()
word_count = int(input())
total_point = 0
for _ in range(word_count):
  word_play = input()
  wp_lower = word_play.lower()
  point = 0
  if len(wp_lower) == 4 and (word_compulsory in wp_lower) and all(i in word_limitation for i in wp_lower):
    point += 1
  elif len(wp_lower) > 4 and (word_compulsory in wp_lower) and all(i in word_limitation for i in wp_lower):
    point = len(wp_lower)
    if set(wp_lower) == set(word_limitation):
      point += 7
  else:
    point = 0
  print(f"{word_play} {point}")
  total_point += point
print(f"Total: {total_point}")
  
    
  

