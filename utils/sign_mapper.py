import os

BASE_PATH = "static/signs"

def map_words_to_signs(words):
    result = []

    for word in words:
        word = word.strip().lower()

        # 1️⃣ Try word GIF
        word_gif = f"words/{word}.gif"
        word_path = os.path.join(BASE_PATH, word_gif)

        if os.path.exists(word_path):
            result.append(word_gif)
            continue  # IMPORTANT: move to next word

        # 2️⃣ Fallback to alphabets ONLY for this word
        for ch in word:
            if ch.isalpha():
                char_img = f"alphabets/{ch}.png"
                char_path = os.path.join(BASE_PATH, char_img)

                if os.path.exists(char_path):
                    result.append(char_img)

    return result

