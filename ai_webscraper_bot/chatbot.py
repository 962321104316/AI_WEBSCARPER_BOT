# chatbot.py
# -------------------------------------
# Smart AI WebScraper Chatbot
# -------------------------------------

import requests
import random

# Helper: scrape data using your Flask API
def scrape_site(selector):
    try:
        payload = {"url": "http://quotes.toscrape.com/", "selector": selector}
        response = requests.post("http://127.0.0.1:5000/scrape", json=payload)
        if response.status_code == 200:
            data = response.json()
            return data.get("data", [])
        else:
            return []
    except Exception:
        return []

def smart_chatbot(message):
    msg = message.lower().strip()

    # --- Greetings ---
    if any(word in msg for word in ["hi", "hello", "hey"]):
        return "👋 Hello! I'm your Smart Bot. You can ask me about quotes, authors, or tags from the Quotes website."

    if "help" in msg:
        return (
            "🧠 I can scrape and explain quotes from http://quotes.toscrape.com/\n"
            "Try asking:\n"
            "• Show me some quotes\n"
            "• Who wrote those quotes?\n"
            "• Tell me the top authors\n"
            "• What are the tags?\n"
            "• Explain this quote"
        )

    if "bye" in msg:
        return "👋 Goodbye! Keep reading great quotes!"

    # --- Handle Quotes ---
    if "quote" in msg or "quotes" in msg:
        quotes = scrape_site("span.text")
        if not quotes:
            return "⚠️ Sorry, I couldn’t find any quotes right now."

        sample_quotes = random.sample(quotes, min(3, len(quotes)))
        return "💬 Here are some quotes:\n" + "\n".join(f"• {q}" for q in sample_quotes)

    # --- Handle Authors ---
    if "who wrote" in msg or "author" in msg or "authors" in msg:
        authors = scrape_site("small.author")
        if not authors:
            return "⚠️ I couldn’t find author names at the moment."

        unique_authors = list(set(authors))
        sample_authors = random.sample(unique_authors, min(5, len(unique_authors)))
        return "🖋️ The authors of these quotes are:\n" + ", ".join(sample_authors)

    # --- Handle Tags ---
    if "tag" in msg or "topic" in msg:
        tags = scrape_site("div.tags a.tag")
        if not tags:
            return "⚠️ No tags found!"
        return "🏷️ Some popular quote tags are:\n" + ", ".join(list(set(tags))[:10])

    # --- Explain Quotes (AI-like behavior) ---
    if "explain" in msg or "meaning" in msg:
        return (
            "🧘‍♂️ Every quote teaches a lesson — about life, love, or wisdom.\n"
            "Try asking: 'Explain this quote: Life is what happens when you’re busy making other plans.'"
        )

    # --- Fallback ---
    return "🤖 I'm still learning! Try asking about quotes, authors, or tags — or type 'help'."
