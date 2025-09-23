from typing import Dict, Optional


def _openai_generate(prompt: str, api_key: Optional[str]) -> Optional[str]:
    if not api_key:
        return None
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a financial analyst who writes concise, data-grounded summaries."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
            max_tokens=600,
        )
        return resp.choices[0].message.content.strip()
    except Exception:
        return None


def _hf_generate(prompt: str, api_key: Optional[str], model: Optional[str]) -> Optional[str]:
    if not api_key:
        return None
    try:
        import requests
        headers = {"Authorization": f"Bearer {api_key}"}
        payload = {"inputs": prompt, "parameters": {"max_new_tokens": 600, "temperature": 0.4}}
        model_id = model or "mistralai/Mixtral-8x7B-Instruct-v0.1"
        url = f"https://api-inference.huggingface.co/models/{model_id}"
        r = requests.post(url, headers=headers, json=payload, timeout=60)
        r.raise_for_status()
        out = r.json()
        if isinstance(out, list) and out and isinstance(out[0], dict) and 'generated_text' in out[0]:
            return out[0]['generated_text']
        # some HF models return dict with 'generated_text'
        if isinstance(out, dict) and 'generated_text' in out:
            return out['generated_text']
        # fallback join
        return str(out)
    except Exception:
        return None


def generate_financial_summary(user_prompt: str, context: Optional[str], api_keys: Dict[str, Optional[str]]) -> str:
    prompt = user_prompt
    if context:
        prompt = f"Context data (may be partial and recent):\n{context}\n\nTask: {user_prompt}\nProvide a concise, professional financial summary grounded in the context when relevant."

    text = _openai_generate(prompt, api_keys.get("openai"))
    if text:
        return text
    text = _hf_generate(prompt, api_keys.get("hf"), api_keys.get("hf_model"))
    if text:
        return text
    # Final offline fallback
    return (
        "[Offline fallback] Unable to reach LLM APIs. Based on the provided context, summarize key trends: "
        + (context or "No context available.")
    )


