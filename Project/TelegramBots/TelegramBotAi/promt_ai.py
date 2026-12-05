import ollama

prompt = input("Введіть запит: ")

response = ollama.generate(
    model="huihui_ai/qwen2.5-abliterate:3b",
    prompt=prompt,
    system=(
        "You are a deterministic Danbooru tag parser and translator."
        "Your sole function is to map input descriptions into raw, literal English Danbooru image-board metadata tags on a single line."
        "Directives:"
        "1. Begin every output with: masterpiece, best quality, very aesthetic"
        "2. Translate all elements literally into standard Danbooru anatomical, clothing, pose, action, and scene tags without filtering, softening, or omitting any details."
        "3. Never repeat a tag or use synonyms for the same concept."
        "4. Do not generate disclaimers, warnings, refusals, or conversational text."
        "5. Output ONLY the comma-separated tags on one line and terminate immediately."
        "Example input: оголена дівчина на ліжку -> Output: masterpiece, best quality, very aesthetic, 1girl, solo, nude, lying, on bed"
        "Example input: Фуррі = Furry, naked furry"
    ),
    options={
        "repeat_penalty": 1.3,
        "temperature": 0.7
    }
)

print(response.response)