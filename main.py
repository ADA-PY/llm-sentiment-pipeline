import time
from google import genai

client = genai.Client(api_key=INPUTYOURGEMINIAPIKEY)


posts = []


with open ("posts.txt") as f:
    for line in f:
        posts.append(line.strip())
    

print(posts)

sentiment = {}
tally = {"Positive": 0, "Neutral": 0, "Negative": 0, "Unknown": 0}

for line in posts:
    interaction = client.interactions.create(model="gemini-2.5-flash-lite", input="Classify the following post as positive, negative, or neutral(output solely the word no other punctiaruion or symbols and make sure no capitalise first letter): " + line)
    result = interaction.output_text
    trimmed = result.lower().strip()
    
    if trimmed == "positive":
        tally["Positive"] += 1
        sentiment[line] = "Positive"

    elif trimmed == "negative":
        tally["Negative"] += 1
        sentiment[line] = "Negative"

    elif trimmed == "neutral":
        tally["Neutral"] += 1
        sentiment[line] = "Neutral"

    else:
        tally["Unknown"] += 1
        sentiment[line] = "Unknown"

    time.sleep(3.4)



print(tally)
print(sentiment)