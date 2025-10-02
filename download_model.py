from transformers import AutoTokenizer, AutoModelForCausalLM

model_name = "openai-community/gpt2"  # Ya "distilgpt2" agar fast chahiye (chhota model)

# Load aur download auto ho jayega
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Save local folder mein (folder pehle bana lo, jaise "my_gpt2")
save_dir = "./my_gpt2"  # Ye path change kar sakte ho
tokenizer.save_pretrained(save_dir)
model.save_pretrained(save_dir)

print("Download aur save ho gaya! Folder check karo:", save_dir)
