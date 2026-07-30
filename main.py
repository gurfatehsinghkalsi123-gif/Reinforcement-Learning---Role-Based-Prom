from hf import generate_response

def reinforcement_learning_activity():
    print("\n=== REINFORCEMENT LEARNING ACTIVITY ===\n")
    prompt = input("enter a prompt for the AI model").strip()
    if not prompt:
        print("Please enter a prompt to run the activity")
        return
    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"\n initial AI Response: {initial_response}")

    try:
        rating = int(input("rate the response fron 1 - 5 ").strip)
        if rating < 1 or rating >5:
            print("Invalid ratting. using 3")
            rating =3
    except ValueError:
        print("Invalid Rating, using 3.")
        rating = 3

    feedback = input("Provide feedback for improvement:  ").strip()

    modifiedprompt = f"Improve the following response based on the feed back:  '{feedback}'. Original Response: '{initial_response}'"
    improved_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"\n improved AI Response: {initial_response}")
def role_based_prompt_activity():
    print("\n=== ROLE BASED PROMPT ACTIVITY ===\n")
    category = input("ENTER a category : ").strip()
    item = input(f"Enter a specific {category} topic (e.g., 'photosynthesis' for science): ").strip()

    if not category or not item:
        print("Please fill in both fields to run the activity.")
        return
    teacher_prompt = f"You are a teacher. explain {item} in simple terms"
    expert_prompt = f"You are an expert in {category}. Explain {item} in a detailed, technical manner"

    teacher_response = generate_response(teacher_prompt, temperature=0.3, max_tokens=1024)
    expert_response = generate_response(expert_prompt, temperature=0.3, max_tokens=1024)

    print(f"\n--- Teacher's perspective ---\n{teacher_response}")
    print(f"\n--- expert's perspective ---\n{expert_response}")

    print("\nReflection:")
    print("1. How did the AI's response differ between the teacher's and expert's perspectives?")
    print("2. How can role-based prompts help tailor AI responses")

def run_activity():
    print("\n=== AI learning Activity ===")
    print("choose an activity: ")
    print("1) reinforcement learning")
    print("2) Role-Based Prompts")
    choice = input("> ").strip()

    if choice == "1":
        reinforcement_learning_activity()
    elif choice == "2":
        role_based_prompt_activity()
    else:
        print("invalid choice. please choose 1 or 2")

if __name__ == "__main__":
    run_activity()