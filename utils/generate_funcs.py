from openai import OpenAI

from utils.db_getter import get_settings_string


async def generate_gpt_response(history):
    settings_string = await get_settings_string()

    openai_client = OpenAI(api_key=settings_string.gpt_token)
    gpt_prompt = f"{settings_string.gpt_prompt} {history}"
    messages = [
        {"role": "system", "content": gpt_prompt}
    ]
    try:
        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌Ошибка при генерации ответа GPT: {e}")
        return "⌛Извините, я не могу ответить прямо сейчас. GPT не доступен в этом регионе."