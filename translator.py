
import requests

API_URL = "https://api.mymemory.translated.net/get"


def translate_text(text, source_lang, target_lang):
    response = requests.get(
        API_URL,
        params={
            "q": text,
            "langpair": f"{source_lang}|{target_lang}",
        },
        timeout=(20, 90),
    )

    response.raise_for_status()
    data = response.json()

    if data.get("responseStatus") != 200:
        raise RuntimeError(
            data.get("responseDetails", "Translation service error")
        )

    result = data.get("responseData", {}).get("translatedText", "")

    if not result:
        raise RuntimeError("The API returned an empty translation.")

    return result
