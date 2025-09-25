walker ask_question {
    has question: str;
    has answer: str;

    with entry {
        http.post(
            url="https://api-inference.huggingface.co/models/google/gemma-2b-it",
            headers={
                "Authorization": "Bearer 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",
                "Content-Type": "application/json"
            },
            body={
                "inputs": "{question}",
                "parameters": {
                    "return_full_text": false,
                    "max_new_tokens": 100
                }
            }
        );

        answer = http.response[0].generated_text;
        report {
            "question": question,
            "answer": answer
        };
    }
}