import requests
import difflib
import re
import pandas as pd
import streamlit as st

# 1. தமிழ் விக்கிமூலம் API-லிருந்து பக்கத்தின் வரலாற்றைப் பெறுதல்
def fetch_page_revisions(page_title, lang="ta"):
    url = f"https://{lang}.wikisource.org/w/api.php"
    params = {
        "action": "query",
        "format": "json",
        "prop": "revisions",
        "titles": page_title,
        "rvprop": "ids|timestamp|user|content|comment",
        "rvlimit": "max",
        "rvdir": "newer"  # பழைய பதிப்பிலிருந்து புதிய பதிப்பு வரை வரிசைப்படுத்தல்
    }
    headers = {"User-Agent": "TamilWikisourceEffortTool/1.0 (Neyakkoo)"}
    response = requests.get(url, params=params, headers=headers).json()
    
    pages = response.get("query", {}).get("pages", {})
    for page_id, page_data in pages.items():
        if "revisions" in page_data:
            return page_data["revisions"]
    return []

# 2. இரு பதிப்புகளுக்கு இடையேயான உழைப்பைக் கணக்கிடும் சூத்திரம்
def evaluate_revision_effort(old_text, new_text):
    # விக்கிமூலத்தின் பக்க நிலை (ProofreadPage status) குறித்த குறியீடுகளை நீக்கி உரையை மட்டும் எடுத்தல்
    clean_old = re.sub(r'<noinclude>.*?</noinclude>', '', old_text, flags=re.DOTALL)
    clean_new = re.sub(r'<noinclude>.*?</noinclude>', '', new_text, flags=re.DOTALL)

    # அ) பிரிந்த தமிழ் சொற்களை இணைத்ததைக் கணக்கிடுதல் (உயர் மதிப்பெண்: 5 புள்ளிகள்)
    old_spaces = len(re.findall(r'[\u0B80-\u0BFF]\s+[\u0B80-\u0BFF]', clean_old))
    new_spaces = len(re.findall(r'[\u0B80-\u0BFF]\s+[\u0B80-\u0BFF]', clean_new))
    joined_words = max(0, old_spaces - new_spaces)

    # ஆ) விக்கி வடிவமைப்பு குறியீடுகள் (2 புள்ளிகள்)
    wiki_tags = ['==', '<poem>', '</poem>', '<center>', '{{', '}}', '<br', "'''", "''"]
    old_tags = sum(clean_old.count(t) for t in wiki_tags)
    new_tags = sum(clean_new.count(t) for t in wiki_tags)
    formatting_changes = max(0, new_tags - old_tags)

    # இ) எழுத்துப்பிழை மற்றும் OCR திருத்தங்கள் (1 புள்ளி / எழுத்து)
    matcher = difflib.SequenceMatcher(None, clean_old, clean_new)
    char_edits = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in ('replace', 'delete', 'insert'):
            segment = clean_new[j1:j2].strip()
            if segment:
                char_edits += max(i2 - i1, j2 - j1)

    # ஈ) பக்கத்தின் நிற மாற்றம் (Status Change: 3 = மஞ்சள், 4 = பச்சை)
    status_change = "இல்லை"
    status_bonus = 0
    if 'level="3"' in new_text and 'level="3"' not in old_text:
        status_change = "மஞ்சள் (Proofread)"
        status_bonus = 3
    elif 'level="4"' in new_text and 'level="4"' not in old_text:
        status_change = "பச்சை (Validated)"
        status_bonus = 5  # பச்சையாக மாற்றுவதற்கு மட்டும் நிலையான 5 புள்ளிகள்

    # மொத்த உழைப்புப் புள்ளிகள்
    total_points = (joined_words * 5) + (char_edits * 1) + (formatting_changes * 2) + status_bonus

    return {
        "இணைத்த சொற்கள்": joined_words,
        "எழுத்துத் திருத்தங்கள்": char_edits,
        "வடிவமைப்பு": formatting_changes,
        "நிற மாற்றம்": status_change,
        "மொத்த உழைப்புப் புள்ளிகள்": total_points
    }

# 3. Streamlit இணைய இடைமுகம்
st.set_page_config(page_title="விக்கிமூலம் உழைப்பு அளவீட்டுக் கருவி", layout="wide")
st.title("📊 தமிழ் விக்கிமூலம் - பங்களிப்பாளர் உழைப்பு அளவீட்டுக் கருவி")
st.markdown("நிற மாற்றத்தை மட்டும் அடிப்படையாகக் கொள்ளாமல், **பிரிந்த சொற்களை இணைத்தல், எழுத்துப்பிழை திருத்தம்** ஆகிய உண்மையான உழைப்பைக் கணக்கிடும் கருவி.")

page_input = st.text_input("விக்கிமூலப் பக்கத்தின் தலைப்பை உள்ளிடவும்:", "பக்கம்:திருக்குறள்_சொற்பொருள்_சுரபி.pdf/15")

if st.button("உழைப்பைக் கணக்கிடு"):
    with st.spinner("விக்கிமூலத்திலிருந்து தரவுகள் பெறப்படுகின்றன..."):
        revisions = fetch_page_revisions(page_input)
        
        if not revisions:
            st.error("பக்கம் கிடைக்கவில்லை அல்லது திருத்தங்கள் இல்லை. தலைப்பைச் சரிபார்க்கவும்.")
        else:
            results = []
            prev_text = ""
            for idx, rev in enumerate(revisions):
                user = rev.get("user", "அறியப்படாதவர்")
                timestamp = rev.get("timestamp", "")
                curr_text = rev.get("*", "")
                
                if idx == 0:
                    # முதல் பதிப்பு (OCR உரை பதிவேற்றம்)
                    results.append({
                        "பங்களிப்பாளர்": user,
                        "நேரம்": timestamp,
                        "இணைத்த சொற்கள்": 0,
                        "எழுத்துத் திருத்தங்கள்": 0,
                        "வடிவமைப்பு": 0,
                        "நிற மாற்றம்": "பக்க உருவாக்கம் (OCR)",
                        "மொத்த உழைப்புப் புள்ளிகள்": 2
                    })
                else:
                    metrics = evaluate_revision_effort(prev_text, curr_text)
                    row = {"பங்களிப்பாளர்": user, "நேரம்": timestamp}
                    row.update(metrics)
                    results.append(row)
                
                prev_text = curr_text

            df = pd.DataFrame(results)
            st.subheader("1. திருத்தங்கள் வாரியான பகுப்பாய்வு")
            st.dataframe(df, use_container_width=True)

            st.subheader("2. பங்களிப்பாளர் வாரியான மொத்த உழைப்பு (ஒப்பீடு)")
            summary_df = df.groupby("பங்களிப்பாளர்")[["இணைத்த சொற்கள்", "எழுத்துத் திருத்தங்கள்", "வடிவமைப்பு", "மொத்த உழைப்புப் புள்ளிகள்"]].sum().reset_index()
            summary_df = summary_df.sort_values(by="மொத்த உழைப்புப் புள்ளிகள்", ascending=False)
            st.dataframe(summary_df, use_container_width=True)
