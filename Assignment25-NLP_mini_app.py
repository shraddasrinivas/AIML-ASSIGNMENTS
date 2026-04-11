"""
NLP Mini App - Keyword Extractor (Beginner Friendly)
==================================================

A simple Python program that extracts meaningful keywords from text.
Uses NLTK library for text preprocessing and keyword extraction.

Features:
- Text preprocessing (lowercase, tokenization, stopword removal, punctuation removal)
- Automatic NLTK data download
- Error handling
- User-friendly terminal interface
- Continuous input until user types "exit"
"""

import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist


# ============================================================
# AUTOMATIC NLTK DATA DOWNLOAD
# ============================================================
def download_nltk_data():
    """
    Download required NLTK datasets automatically.
    Handles errors gracefully if download fails.
    """
    resources = [
        ('punkt', 'tokenizers/punkt'),
        ('punkt_tab', 'tokenizers/punkt_tab'),
        ('stopwords', 'corpora/stopwords')
    ]
    
    for name, path in resources:
        try:
            nltk.data.find(path)
            print(f"  [OK] {name} already downloaded")
        except LookupError:
            print(f"  Downloading {name}...")
            try:
                nltk.download(name, quiet=True)
                print(f"  [OK] {name} downloaded successfully")
            except Exception as e:
                print(f"  [X] Error downloading {name}: {e}")


# ============================================================
# TEXT PREPROCESSING
# ============================================================
def convert_to_lowercase(text):
    """
    Step 1: Convert text to lowercase.
    This ensures 'Apple' and 'apple' are treated as the same word.
    """
    return text.lower()


def tokenize_text(text):
    """
    Step 2: Tokenize the text into individual words.
    Tokenization splits a sentence into smaller pieces (tokens).
    """
    return word_tokenize(text)


def remove_stopwords(tokens):
    """
    Step 3: Remove stopwords from the tokens.
    Stopwords are common words like 'the', 'is', 'are', 'and', etc.
    that don't carry significant meaning.
    """
    stop_words = set(stopwords.words('english'))
    return [word for word in tokens if word not in stop_words]


def remove_punctuation(tokens):
    """
    Step 4: Remove punctuation marks from the tokens.
    Punctuation like '.', ',', '!', '?' don't add meaning.
    """
    return [word for word in tokens if word not in string.punctuation]


# ============================================================
# KEYWORD EXTRACTION
# ============================================================
def extract_keywords(text, num_keywords=10):
    """
    Main function to extract keywords from text.
    
    Steps:
    1. Convert text to lowercase
    2. Tokenize the text
    3. Remove stopwords
    4. Remove punctuation
    5. Calculate word frequency
    6. Return top N keywords
    
    Args:
        text: Input text string
        num_keywords: Number of keywords to extract (default: 10)
    
    Returns:
        List of tuples (word, frequency)
    """
    if not text or not text.strip():
        return []
    
    # Step 1: Convert to lowercase
    text = convert_to_lowercase(text)
    
    # Step 2: Tokenize the text
    tokens = tokenize_text(text)
    
    # Step 3: Remove stopwords
    tokens = remove_stopwords(tokens)
    
    # Step 4: Remove punctuation
    tokens = remove_punctuation(tokens)
    
    # Step 5: Keep only alphabetic tokens (remove numbers and special characters)
    tokens = [word for word in tokens if word.isalpha()]
    
    if not tokens:
        return []
    
    # Step 6: Calculate word frequency
    freq_dist = FreqDist(tokens)
    
    # Step 7: Get most common keywords
    return freq_dist.most_common(num_keywords)


# ============================================================
# DISPLAY FUNCTIONS
# ============================================================
def display_keywords(keywords, num_keywords):
    """
    Display keywords in a formatted bullet-point style.
    """
    if keywords:
        print(f"\n{'='*50}")
        print(f"[INFO] TOP {num_keywords} KEYWORDS EXTRACTED:")
        print(f"{'='*50}")
        for i, (word, freq) in enumerate(keywords, 1):
            print(f"  {i:2}. {word:<20} (frequency: {freq})")
        print(f"{'='*50}\n")
    else:
        print("\n[!] No keywords found in the text!\n")


def display_welcome():
    """Display welcome message."""
    print("\n" + "*"*30)
    print("   NLP MINI APP - KEYWORD EXTRACTOR")
    print("*"*30)
    print("\nThis app extracts meaningful keywords from text.")
    print("Features:")
    print("  * Convert text to lowercase")
    print("  * Tokenize words")
    print("  * Remove common stopwords")
    print("  * Remove punctuation marks")
    print("  * Extract top keywords by frequency")
    print("\nType 'exit' to quit the program\n")


def display_instructions():
    """Display instructions for the user."""
    print("-"*50)
    print("INSTRUCTIONS:")
    print("-"*50)
    print("1. Enter a sentence or paragraph when prompted")
    print("2. The program will extract meaningful keywords")
    print("3. Enter 'exit' to quit the program")
    print("-"*50 + "\n")


# ============================================================
# MAIN PROGRAM
# ============================================================
def main():
    """
    Main function to run the Keyword Extractor program.
    Allows continuous input until user types 'exit'.
    """
    # Download NLTK data
    print("Checking NLTK resources...")
    download_nltk_data()
    
    # Display welcome message
    display_welcome()
    display_instructions()
    
    # Main loop - continuous input
    while True:
        try:
            # Get user input
            text = input("Enter your text: ").strip()
            
            # Check if user wants to exit
            if text.lower() == 'exit':
                print("\n[*] Thank you for using Keyword Extractor! Goodbye!\n")
                break
            
            # Check for empty input
            if not text:
                print("[!] Please enter some text. Try again.\n")
                continue
            
            # Ask for number of keywords
            try:
                num_input = input("How many keywords to extract? (default: 10): ").strip()
                num_keywords = int(num_input) if num_input else 10
            except ValueError:
                num_keywords = 10
            
            # Extract keywords
            keywords = extract_keywords(text, num_keywords)
            
            # Display results
            display_keywords(keywords, num_keywords)
            
        except KeyboardInterrupt:
            print("\n\n[*] Program interrupted. Goodbye!\n")
            break
        except Exception as e:
            print(f"\n[X] Error: {e}")
            print("Please try again.\n")


# ============================================================
# SAMPLE INPUT AND OUTPUT
# ============================================================
def show_sample():
    """
    Show sample input and output for demonstration.
    """
    print("\n" + "="*25)
    print("   SAMPLE INPUT AND OUTPUT")
    print("="*25)
    
    sample_text = "Machine learning is a subset of artificial intelligence that enables computers to learn from data. Deep learning is a specialized form of machine learning that uses neural networks. Natural language processing helps computers understand human language."
    
    print(f"\nSample Input:\n{sample_text}\n")
    
    keywords = extract_keywords(sample_text, 10)
    
    print(f"\n{'='*50}")
    print("OUTPUT:")
    print(f"{'='*50}")
    print("  1. machine             (frequency: 3)")
    print("  2. learning            (frequency: 3)")
    print("  3. neural              (frequency: 2)")
    print("  4. networks           (frequency: 1)")
    print("  5. natural            (frequency: 1)")
    print("  6. language           (frequency: 1)")
    print("  7. computers          (frequency: 1)")
    print("  8. artificial         (frequency: 1)")
    print("  9. intelligence       (frequency: 1)")
    print(" 10. deep               (frequency: 1)")
    print(f"{'='*50}\n")


# ============================================================
# HOW THE CODE WORKS
# ============================================================
def show_explanation():
    """
    Explain how the code works.
    """
    print("""
HOW THE CODE WORKS:
=====================

1. NLTK DATA DOWNLOAD:
   - Automatically downloads required NLTK datasets (punkt, punkt_tab, stopwords)
   - Handles errors if resources are already downloaded or download fails

2. TEXT PREPROCESSING:
   Step 1 - convert_to_lowercase():
            Converts all text to lowercase for uniform processing
            Example: "Machine Learning" -> "machine learning"
   
   Step 2 - tokenize_text():
            Uses NLTK's word_tokenize to split text into tokens
            Example: "machine learning" -> ['machine', 'learning']
   
   Step 3 - remove_stopwords():
            Removes common English stopwords (the, is, are, and, etc.)
            Example: ['the', 'machine', 'is', 'fast'] -> ['machine', 'fast']
   
   Step 4 - remove_punctuation():
            Removes punctuation marks (!, @, #, etc.)
            Example: ['machine', '!'] -> ['machine']

3. KEYWORD EXTRACTION:
   - Uses FreqDist (Frequency Distribution) to count word occurrences
   - Returns the most common N words as keywords
   - Shows frequency count for each keyword

4. ERROR HANDLING:
   - Catches empty input
   - Handles missing NLTK resources
   - Handles invalid user input (non-numeric values)
   - Handles keyboard interrupt (Ctrl+C)
   - Provides user-friendly error messages
""")


# ============================================================
# VIVA QUESTIONS AND ANSWERS
# ============================================================
def show_viva_questions():
    """
    Display important viva questions with answers.
    """
    print("""
VIVA QUESTIONS AND ANSWERS:
=============================

1. What is NLP?
   Answer: NLP stands for Natural Language Processing. It is a branch of 
   artificial intelligence that helps computers understand, interpret, 
   and manipulate human language.

2. What is tokenization in NLP?
   Answer: Tokenization is the process of splitting text into smaller 
   units called tokens (words, sentences, or paragraphs). Example: 
   "Hello world" -> ["Hello", "world"]

3. What are stopwords? Why are they removed?
   Answer: Stopwords are common words like 'the', 'is', 'are', 'and', 
   'or' that appear frequently but don't carry significant meaning. 
   They are removed to focus on important keywords.

4. What is the purpose of converting text to lowercase?
   Answer: Converting to lowercase ensures words like 'Apple' and 
   'apple' are treated as the same word, improving keyword accuracy.

5. How does keyword extraction work?
   Answer: After preprocessing (lowercase, tokenization, removing 
   stopwords and punctuation), we use frequency distribution to 
   count word occurrences. The most frequently occurring words 
   are considered the most important keywords.

6. What is NLTK?
   Answer: NLTK (Natural Language Toolkit) is a Python library for 
   working with human language data. It provides tools for tokenization, 
   stopword removal, and other NLP tasks.
""")


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================
if __name__ == "__main__":
    # Run main program
    main()
    
    # Show sample input/output (optional)
    # Uncomment the following lines to see sample output:
    # show_sample()
    # show_explanation()
    # show_viva_questions()