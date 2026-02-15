from googletrans import Translator

translator = Translator()

def tamil_to_english(text):
    try:
        return translator.translate(text, src="ta", dest="en").text
    except:
        return text

def english_to_tamil(text):
    try:
        return translator.translate(text, src="en", dest="ta").text
    except:
        return text
