import nltk

print("Downloading required NLTK data...")
nltk.download('averaged_perceptron_tagger_eng', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('cmudict', quiet=True)
print("NLTK data downloaded successfully!")
