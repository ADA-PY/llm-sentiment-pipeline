from google import genai

client = genai.Client(api_key="geminiapikey")

posts = [
    "Tesco's new pricing is brilliant",
    "Sainsbury's let me down again",
    "Love shopping at Tesco",
    "Tesco recall is a disaster",
    "Aldi prices beat everyone",
    "Why is Sainsbury's so slow",
    "Tesco and Aldi both impressed me",
]

pos = 0
neu = 0
neg = 0
unkn = 0

sentiment = {}
tally = {}

for line in posts:
    interaction = client.interactions.create(model="gemini-2.5-flash-lite", input="Classify the following post as positive, negative, or neutral(output solely the word no other punctiaruion or symbols and make sure capitalise first letter): " + line)
    result = interaction.output_text
    trimmed = result.lower().strip()
    if trimmed == "positive":
        pos = pos + 1
        sentiment[line] = "Positive"

    elif trimmed == "negative":
        neg = neg + 1
        sentiment[line] = "Negative"

    elif trimmed == "neutral":
        neu = neu + 1
        sentiment[line] = "Neutral"

    else:
        unkn = unkn + 1
        sentiment[line] = "Unknown"

    tally["Positive"] = pos
    tally["Neutral"] = neu
    tally["Negative"] = neg
    tally["Unknown"] = unkn


print(sentiment["Positive"])