"""
Shared data for the Mood Machine lab.

This file defines:
  - POSITIVE_WORDS: starter list of positive words
  - NEGATIVE_WORDS: starter list of negative words
  - SAMPLE_POSTS: short example posts for evaluation and training
  - TRUE_LABELS: human labels for each post in SAMPLE_POSTS
"""

# ---------------------------------------------------------------------
# Starter word lists
# ---------------------------------------------------------------------

POSITIVE_WORDS = [
    "happy",
    "great",
    "good",
    "love",
    "excited",
    "awesome",
    "fun",
    "chill",
    "relaxed",
    "amazing",
]

NEGATIVE_WORDS = [
    "sad",
    "bad",
    "terrible",
    "awful",
    "angry",
    "upset",
    "tired",
    "stressed",
    "hate",
    "boring",
]

# ---------------------------------------------------------------------
# Starter labeled dataset
# ---------------------------------------------------------------------

# Short example posts written as if they were social media updates or messages.
SAMPLE_POSTS = [
    "I love this class so much",
    "Today was a terrible day",
    "Feeling tired but kind of hopeful",
    "This is fine",
    "So excited for the weekend",
    "I am not happy about this",
]

# Human labels for each post above.
# Allowed labels in the starter:
#   - "positive"
#   - "negative"
#   - "neutral"
#   - "mixed"
TRUE_LABELS: list[str] = [
    "positive",  # "I love this class so much"
    "negative",  # "Today was a terrible day"
    "mixed",     # "Feeling tired but kind of hopeful"
    "neutral",   # "This is fine"
    "positive",  # "So excited for the weekend"
    "negative",  # "I am not happy about this"
]

# TODO: Add 5-10 more posts and labels.
SAMPLE_POSTS.append("Lowkey thought today would be a flop but it kinda turned around 🙂")
TRUE_LABELS.append("positive")

SAMPLE_POSTS.append("Highkey over everything right now lol 💀")
TRUE_LABELS.append("negative")

SAMPLE_POSTS.append("No cap, I’m proud of myself but also exhausted")
TRUE_LABELS.append("mixed")

SAMPLE_POSTS.append("I absolutely love when my plans fall apart at the last second 🙃")
TRUE_LABELS.append("negative")  # sarcasm

SAMPLE_POSTS.append("Feeling grateful but also weirdly sad today 🥲")
TRUE_LABELS.append("mixed")

SAMPLE_POSTS.append("That meal was mid but the vibes were immaculate")
TRUE_LABELS.append("mixed")

SAMPLE_POSTS.append("Honestly just trying to keep it together rn")
TRUE_LABELS.append("neutral")

SAMPLE_POSTS.append("The weather was trash but hanging out with friends saved the day 😂")
TRUE_LABELS.append("mixed")

SAMPLE_POSTS.append("This dress I made looks so cool, I ate")
TRUE_LABELS.append("positive")

SAMPLE_POSTS.append("Bro… why is life like this 😩")

SAMPLE_POSTS.append("I'm thrilled but a bit nervous")
TRUE_LABELS.append("mixed")

SAMPLE_POSTS.append("This sucks")
TRUE_LABELS.append("negative")

SAMPLE_POSTS.append("Okay, I guess")
TRUE_LABELS.append("neutral")
TRUE_LABELS.append("negative")

#
# Requirements:
#   - For every new post you add to SAMPLE_POSTS, you must add one
#     matching label to TRUE_LABELS.
#   - SAMPLE_POSTS and TRUE_LABELS must always have the same length.
#   - Include a variety of language styles, such as:
#       * Slang ("lowkey", "highkey", "no cap")
#       * Emojis (":)", ":(", "🥲", "😂", "💀")
#       * Sarcasm ("I absolutely love getting stuck in traffic")
#       * Ambiguous or mixed feelings
#
# Tips:
#   - Try to create some examples that are hard to label even for you.
#   - Make a note of any examples that you and a friend might disagree on.
#     Those "edge cases" are interesting to inspect for both the rule based
#     and ML models.
#
# Example of how you might extend the lists:
#
# SAMPLE_POSTS.append("Lowkey stressed but kind of proud of myself")
# TRUE_LABELS.append("mixed")
#
# Remember to keep them aligned:
#   len(SAMPLE_POSTS) == len(TRUE_LABELS)
