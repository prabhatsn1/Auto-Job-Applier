from config.secrets import *
from config.settings import showAiErrorAlerts
from modules.helpers import print_lg, critical_error_log, convert_to_json
from modules.ai.prompts import *

from pyautogui import confirm
from huggingface_hub import InferenceClient
from typing import Literal


def huggingface_create_client() -> InferenceClient | None:
    """
    Configures the Hugging Face client.
    * Returns a configured `InferenceClient` or None if an error occurs.
    """
    global showAiErrorAlerts
    try:
        print_lg("Configuring Hugging Face client...")
        if not use_AI:
            raise ValueError("AI is not enabled! Please enable it by setting `use_AI = True` in `config/secrets.py`.")
        if not llm_api_key or llm_api_key == "not-needed" or "YOUR_API_KEY" in llm_api_key:
            raise ValueError("Hugging Face API key is not set. Please set a valid token in `config/secrets.py`.")

        client_kwargs = {
            "token": llm_api_key,
            "timeout": 30,
        }

        normalized_api_url = llm_api_url.strip().rstrip("/")
        use_custom_endpoint = normalized_api_url and normalized_api_url.startswith("http") and "api-inference.huggingface.co" not in normalized_api_url

        if use_custom_endpoint:
            client_kwargs["base_url"] = normalized_api_url
            client = InferenceClient(**client_kwargs)
        else:
            # For hosted Hugging Face Inference API, use model-specific client
            client = InferenceClient(model=llm_model, token=llm_api_key, timeout=30)
        
        # Test connection with a simple prompt
        print_lg("Testing Hugging Face AI connection...")
        try:
            # Try conversational API first (for chat models)
            test_response = client.chat_completion(
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=10
            )
            if not test_response or not test_response.choices:
                raise ValueError("Hugging Face connection test failed. Unable to get valid response.")
            print_lg(f"Test response: {test_response.choices[0].message.content}")
        except Exception as test_error:
            # If conversational fails, try text generation
            try:
                print_lg(f"Conversational API failed, trying text generation: {test_error}")
                test_response = client.text_generation("Hello", max_new_tokens=10)
                if not test_response:
                    raise ValueError("Hugging Face connection test failed. Unable to get valid response.")
                print_lg(f"Test response: {test_response}")
            except Exception as text_gen_error:
                print_lg(f"Both APIs failed. Conversational: {test_error}, Text generation: {text_gen_error}")
                raise ValueError(f"Hugging Face connection test failed: {text_gen_error}")

        print_lg("---- SUCCESSFULLY CONFIGURED HUGGING FACE CLIENT! ----")
        if use_custom_endpoint:
            print_lg(f"Using Base URL: {normalized_api_url}")
        else:
            print_lg("Using Provider: Hugging Face Hosted Inference API")
        print_lg(f"Using Model: {llm_model}")
        print_lg("Check './config/secrets.py' for more details.\n")
        print_lg("------------------------------------------------------")

        return client
    except Exception as e:
        error_message = "Error occurred while configuring Hugging Face client. Make sure your token, model name, and optional endpoint are correct."
        critical_error_log(error_message, e)
        if showAiErrorAlerts:
            if "Pause AI error alerts" == confirm(f"{error_message}\n{str(e)}", "Hugging Face Connection Error", ["Pause AI error alerts", "Okay Continue"]):
                showAiErrorAlerts = False
        return None


def huggingface_close_client(client: InferenceClient) -> None:
    """
    Closes the Hugging Face client if it exposes a close method.
    """
    try:
        if client and hasattr(client, "close"):
            client.close()
    except Exception as e:
        critical_error_log("Error occurred while closing Hugging Face client!", e)


def huggingface_completion(client: InferenceClient, messages: list[dict], response_format: dict = None, temperature: float = 0, stream: bool = stream_output) -> dict | str:
    """
    Generates a chat completion using Hugging Face InferenceClient.
    """
    if not client:
        raise ValueError("Hugging Face client is not available!")

    try:
        print_lg("Calling Hugging Face API for completion...")
        
        # Try chat_completion for conversational models
        try:
            params = {
                "messages": messages,
                "max_tokens": 500,
            }
            if temperature > 0:
                params["temperature"] = temperature
            
            completion = client.chat_completion(**params)
            result = completion.choices[0].message.content
            
        except Exception as chat_error:
            # Fallback to text generation
            print_lg(f"Chat completion failed, using text generation: {chat_error}")
            prompt = messages[-1]["content"] if messages else ""
            result = client.text_generation(
                prompt,
                max_new_tokens=500,
                temperature=temperature if temperature > 0 else 0.1,
                return_full_text=False
            )

        if response_format:
            result = convert_to_json(result)

        print_lg("\nHugging Face Answer:\n")
        print_lg(result, pretty=response_format is not None)
        return result
    except Exception as e:
        critical_error_log("Error occurred while getting Hugging Face completion!", e)
        return {"error": str(e)}


def huggingface_extract_skills(client: InferenceClient, job_description: str) -> dict | str:
    """
    Extracts skills from a job description using Hugging Face.
    """
    try:
        print_lg("Extracting skills from job description using Hugging Face...")
        prompt = extract_skills_prompt.format(job_description)
        messages = [{"role": "user", "content": prompt}]
        return huggingface_completion(client, messages, response_format=extract_skills_response_format, stream=stream_output)
    except Exception as e:
        critical_error_log("Error occurred while extracting skills with Hugging Face!", e)
        return {"error": str(e)}


def huggingface_answer_question(
    client: InferenceClient,
    question: str,
    options: list[str] | None = None,
    question_type: Literal['text', 'textarea', 'single_select', 'multiple_select'] = 'text',
    job_description: str = None,
    about_company: str = None,
    user_information_all: str = None
) -> dict | str:
    """
    Answers a question using Hugging Face.
    """
    try:
        print_lg(f"Answering question using Hugging Face AI: {question}")
        user_info = user_information_all or ""
        prompt = ai_answer_prompt.format(user_info, question)

        if options and question_type in ['single_select', 'multiple_select']:
            options_str = "OPTIONS:\n" + "\n".join([f"- {option}" for option in options])
            prompt += f"\n\n{options_str}"
            if question_type == 'single_select':
                prompt += "\n\nPlease select exactly ONE option from the list above."
            else:
                prompt += "\n\nYou may select MULTIPLE options from the list above if appropriate."

        if job_description:
            prompt += f"\n\nJOB DESCRIPTION:\n{job_description}"

        if about_company:
            prompt += f"\n\nABOUT COMPANY:\n{about_company}"

        messages = [{"role": "user", "content": prompt}]
        return huggingface_completion(client, messages, stream=stream_output)
    except Exception as e:
        critical_error_log("Error occurred while answering question with Hugging Face!", e)
        return {"error": str(e)}
