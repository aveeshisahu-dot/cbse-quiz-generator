import wikipediaapi

def fetch_study_material(topic):
    # Initializes the Wikipedia scraper (required user-agent string)
    wiki = wikipediaapi.Wikipedia(user_agent="CBSE_Study_Bot/1.0", language="en")
    page = wiki.page(topic)
    
    if not page.exists():
        print("Topic not found. Try something like 'Photosynthesis' or 'Force'.")
        return None
    
    # Return sentences from the summary to use for questions
    sentences = page.summary.split('.')
    return [s.strip() for s in sentences if len(s) > 20]

def generate_quiz(sentences):
    score = 0
    total_questions = 0
    
    print("\n--- CBSE SELF-ASSESSMENT QUIZ ---")
    for sentence in sentences[:3]: # Let's generate 3 questions
        # Simple logic: Hide a key word to create a "fill in the blank"
        words = sentence.split()
        if len(words) < 5:
            continue
            
        # Target a word in the middle to blank out
        target_index = len(words) // 2
        correct_answer = words[target_index].strip(",.()").lower()
        
        # Replace the word with blanks
        words[target_index] = "_______"
        question = " ".join(words)
        
        print(f"\nQuestion: {question}.")
        user_answer = input("Fill in the blank: ").strip().lower()
        
        if user_answer == correct_answer:
            print("Correct! Excellent job.")
            score += 1
        else:
            print(f"Incorrect. The correct word was: '{correct_answer}'")
        total_questions += 1
        
    print(f"\nQuiz Finished! Your Final Score: {score}/{total_questions}")

# Main execution loop
if __name__ == "__main__":
    print("Welcome to the AI Study Assistant!")
    topic_input = input("Enter a CBSE Science/History topic to study: ")
    material = fetch_study_material(topic_input)
    
    if material:
        generate_quiz(material)