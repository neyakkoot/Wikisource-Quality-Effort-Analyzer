import difflib
import re

def calculate_wikisource_effort(old_text, new_text, status_changed_to_green=False):
    scores = {
        "joined_words": 0,
        "char_corrections": 0,
        "formatting_tags": 0,
        "validation_bonus": 0
    }
    
    # 1. பிரிந்த தமிழ் சொற்களை இணைத்ததைக் கணக்கிடுதல் (Word Joining)
    # இரு தமிழ் எழுத்துக்களுக்கு இடையே இருந்த இடைவெளி நீக்கப்பட்ட இடங்களைக் கண்டறிதல்
    old_spaces = len(re.findall(r'[\u0B80-\u0BFF]\s+[\u0B80-\u0BFF]', old_text))
    new_spaces = len(re.findall(r'[\u0B80-\u0BFF]\s+[\u0B80-\u0BFF]', new_text))
    if old_spaces > new_spaces:
        scores["joined_words"] = (old_spaces - new_spaces) * 5  # ஒரு இணைப்பிற்கு 5 புள்ளிகள்

    # 2. விக்கி வடிவமைப்பு குறியீடுகளைக் கணக்கிடுதல் (Formatting Tags)
    wiki_tags = ['==', '<poem>', '</poem>', '<center>', '{{', '}}', '<br']
    old_tag_count = sum(old_text.count(tag) for tag in wiki_tags)
    new_tag_count = sum(new_text.count(tag) for tag in wiki_tags)
    if new_tag_count > old_tag_count:
        scores["formatting_tags"] = (new_tag_count - old_tag_count) * 2  # ஒரு குறியீட்டிற்கு 2 புள்ளிகள்

    # 3. எழுத்துப்பிழை மற்றும் OCR திருத்தங்களைக் கணக்கிடுதல் (Character-level Diff)
    matcher = difflib.SequenceMatcher(None, old_text, new_text)
    char_changes = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in ('replace', 'delete', 'insert'):
            # இடைவெளி மற்றும் குறியீடுகள் தவிர்த்த எழுத்து மாற்றங்கள்
            changed_segment = new_text[j1:j2].strip()
            if changed_segment and not any(t in changed_segment for t in wiki_tags):
                char_changes += max(i2 - i1, j2 - j1)
                
    scores["char_corrections"] = char_changes * 1  # ஒரு எழுத்து மாற்றத்திற்கு 1 புள்ளி

    # 4. பச்சை நிறத்திற்கு மாற்றியதற்கான அடிப்படைப் புள்ளி
    if status_changed_to_green:
        scores["validation_bonus"] = 5

    total_score = sum(scores.values())
    return total_score, scores

# --- சோதனை ஓட்டம் (Example Test) ---
ocr_text = "அவர் கள் ஊருக்குச் சென் றார்கள். இது ஒரு பிழையான பக்கம்."
proofread_text = "== அத்தியாயம் 1 ==\nஅவர்கள் ஊருக்குச் சென்றார்கள். இது ஒரு சரியான பக்கம்."

total, breakdown = calculate_wikisource_effort(ocr_text, proofread_text, status_changed_to_green=False)
print(f"மொத்த உழைப்புப் புள்ளிகள்: {total}")
print(f"விவரம்: {breakdown}")
