from openai import OpenAI
client = OpenAI(
    api_key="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"
)



response = client.responses.create(
    model="gpt-5",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)