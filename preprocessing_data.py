import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download necessary NLTK data files (if not already downloaded)
nltk.download('punkt')
nltk.download('stopwords')

# List of English stopwords
stop_words = set(stopwords.words('english'))

def clean_text(text):
    # Check if the text is a valid string
    if isinstance(text, str):
        # 1. Remove unwanted special characters (non-ASCII and specific symbols)
        cleaned_text = re.sub(r'[^\x00-\x7F]+', '', text)  # Remove non-ASCII characters
        cleaned_text = re.sub(r'[√¥√π]', '', cleaned_text)  # Remove specific unwanted characters
        
        # 2. Normalize: convert to lowercase
        cleaned_text = cleaned_text.lower()
        
        # 3. Remove punctuation
        cleaned_text = re.sub(r'[^\w\s]', '', cleaned_text)  # Remove punctuation
        
        # 4. Tokenize: Split text into words (tokens)
        tokens = word_tokenize(cleaned_text)
        
        # 5. Remove stopwords
        tokens = [word for word in tokens if word not in stop_words]
        
        # 6. Rejoin the tokens into a cleaned text
        cleaned_text = ' '.join(tokens)
        
        return cleaned_text
    else:
        return ""  # Return empty string if it's not a valid string

def preprocess_csv(input_file, output_file):
    # Load the CSV file into a DataFrame with a specific encoding
    df = pd.read_csv(input_file, encoding='ISO-8859-1')  # Try 'ISO-8859-1' or 'latin1'
    
    # Check if the required columns exist
    if 'title' in df.columns and 'text' in df.columns:
        # Clean the 'Title' column
        df['title'] = df['title'].apply(clean_text)
        
        # Clean the 'Text' column
        df['text'] = df['text'].apply(clean_text)
        
        # Optional: If you want to clean the 'Label' column, you can add it here
        # df['Label'] = df['Label'].apply(clean_text)  # Uncomment if needed
        
        # Save the cleaned DataFrame to a new CSV file
        df.to_csv(output_file, index=False)
        print(f"Cleaned data saved to {output_file}")
    else:
        print("Required columns 'title' and/or 'text' not found in the CSV file.")

# Example usage with your file name
input_csv = '/Users/aimenarif/Desktop/COMP482_Detection_Project/Online Datasets/Fake-1K.csv'  # Your input CSV file
output_csv = '/Users/aimenarif/Desktop/COMP 482/COMP482 PROJECT/cleaned_extracted_data1.csv'  # Output CSV file with cleaned data

preprocess_csv(input_csv, output_csv)
