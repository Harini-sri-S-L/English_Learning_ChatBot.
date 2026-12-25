import re


def get_response(user_message: str) -> str:
    """Return a friendly reply using a few clear, beginner-level rules."""
    message = user_message.strip().casefold()
    if not message:
        return "Write a short English sentence, and we can practise together."

    words = set(re.findall(r"[a-z']+", message))

    if words.intersection({"hello", "hi", "hey"}) or any(
        greeting in message for greeting in ("good morning", "good afternoon", "good evening")
    ):
        return "Hello! I'm happy to practise English with you. How are you today?"

    if "how are you" in message or "how do you feel" in message:
        return "I'm doing well, thank you! What is one good thing about your day?"

    if "your name" in message:
        return (
            "I'm your English practice chatbot. I use simple conversation rules, "
            "and I'm here to help you practise."
        )

    if words.intersection({"thank", "thanks"}):
        return "You're welcome! You are doing a great job practising English."

    if words.intersection({"goodbye", "bye"}) or "see you" in message:
        return "Goodbye! Keep practising, and have a lovely day."

    if words.intersection({"happy", "excited", "great"}):
        return "That sounds wonderful! What made you feel happy today?"

    if words.intersection({"sad", "worried", "tired"}):
        return "I'm sorry you feel that way. Would you like to tell me a little more?"

    if "weather" in words:
        return "Weather is a useful topic to practise. Is it sunny, rainy, or cloudy today?"

    if words.intersection({"food", "cook", "cooking", "eat"}):
        return "Food is fun to talk about! What is your favourite meal?"

    if words.intersection({"hobby", "hobbies"}) or "free time" in message:
        return "That sounds interesting! What do you like to do in your free time?"

    if words.intersection({"school", "class", "study", "student"}):
        return "What is your favourite thing to learn at school?"

    if words.intersection({"work", "job", "office"}):
        return "Tell me about your work. What do you enjoy doing there?"

    if words.intersection({"travel", "trip", "holiday", "vacation"}):
        return "Travelling can be exciting! Where would you like to visit?"

    if words.intersection({"shopping", "shop", "buy"}):
        return "Let's practise shopping English! What would you like to buy?"

    return (
        "Thanks for sharing! I use simple rules, so I may not understand every sentence. "
        "Could you tell me one more detail?"
    )
