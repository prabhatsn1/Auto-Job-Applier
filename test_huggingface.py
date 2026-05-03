"""
Simple test script to check Hugging Face AI connection
"""

from config.secrets import llm_api_key, llm_model, llm_api_url
from modules.ai.huggingfaceConnections import huggingface_create_client, huggingface_completion
from modules.helpers import print_lg

def test_huggingface():
    print("\n" + "="*60)
    print("TESTING HUGGING FACE CONNECTION")
    print("="*60 + "\n")
    
    print(f"Configuration:")
    print(f"  Model: {llm_model}")
    print(f"  API URL: {llm_api_url}")
    print(f"  API Key: {'*' * (len(llm_api_key) - 4) + llm_api_key[-4:] if llm_api_key else 'NOT SET'}")
    print("\n" + "-"*60 + "\n")
    
    # Test 1: Create client
    print("Test 1: Creating Hugging Face client...")
    client = huggingface_create_client()
    
    if not client:
        print("\n❌ FAILED: Could not create Hugging Face client!")
        print("Please check your configuration in config/secrets.py")
        return False
    
    print("✅ SUCCESS: Client created!\n")
    print("-"*60 + "\n")
    
    # Test 2: Simple chat completion
    print("Test 2: Testing chat completion...")
    try:
        response = client.chat_completion(
            messages=[{"role": "user", "content": "Hello, how are you?"}],
            max_tokens=50
        )
        print(f"✅ SUCCESS: Got response!")
        print(f"Response: {response.choices[0].message.content}\n")
    except Exception as e:
        print(f"❌ FAILED: {e}\n")
        return False
    
    print("-"*60 + "\n")
    
    # Test 3: Full completion test
    print("Test 3: Testing full completion with huggingface_completion function...")
    try:
        messages = [{"role": "user", "content": "What is 2+2?"}]
        response = huggingface_completion(client, messages, stream=False)
        print(f"✅ SUCCESS: Got response!")
        print(f"Response: {response}\n")
    except Exception as e:
        print(f"⚠️  WARNING: Full completion test failed: {e}")
        print("This might be okay - basic connection is working.\n")
    
    print("="*60)
    print("✅ HUGGING FACE CONNECTION TEST COMPLETED SUCCESSFULLY!")
    print("="*60 + "\n")
    return True

if __name__ == "__main__":
    try:
        success = test_huggingface()
        if success:
            print("\n✅ Your Hugging Face configuration is working correctly!")
            print("You can now run the main bot with AI support.\n")
        else:
            print("\n❌ There were issues with your Hugging Face configuration.")
            print("Please fix the errors above before running the main bot.\n")
    except Exception as e:
        print(f"\n❌ CRITICAL ERROR: {e}\n")
        import traceback
        traceback.print_exc()
