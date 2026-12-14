
import difflib
import re

faq_data = {
    "What is Python?": "Python is a high-level programming language.",
    "What is AI?": "AI stands for Artificial Intelligence.",
    "What is machine learning?": "Machine learning allows computers to learn from data.",
    "What is deep learning?": "Deep learning uses neural networks to learn complex patterns.",
    "What is HTML?": "HTML is used to create web pages.",
    "What is CSS?": "CSS is used to style web pages.",
    "What is Java?": "Java is an object-oriented programming language.",
    "What is C?": "C is a general-purpose programming language.",
    "What is C++?": "C++ is an object-oriented programming language.",
    "What is SQL?": "SQL is used to manage data in databases.",
    "What is DBMS?": "DBMS is software used to store and manage databases.",
    "What is a database?": "A database is an organized collection of information.",
    "What is an algorithm?": "An algorithm is a step-by-step procedure to solve a problem.",
    "What is a variable?": "A variable stores data in a program.",
    "What is a function?": "A function is a reusable block of code.",
    "What is a loop?": "A loop repeats a set of instructions.",
    "What is an operating system?": "An operating system manages computer hardware and software.",
    "What is the internet?": "The internet is a global network of connected computers.",
    "What is cloud computing?": "Cloud computing provides computing services over the internet.",
    "What is cybersecurity?": "Cybersecurity protects computers and data from digital threats.",
    "What is data science?": "Data science is the process of analyzing data to find useful information.",
    "What is a computer?": "A computer is an electronic device that processes data.",
    "What is RAM?": "RAM is temporary memory used by a computer.",
    "What is an API?": "An API allows different software applications to communicate.",
    "What is a compiler?": "A compiler converts source code into machine code."
}


def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text


def get_answer(user_question):
    cleaned_question = clean_text(user_question)

    questions = {
        clean_text(question): question
        for question in faq_data
    }

    matches = difflib.get_close_matches(
        cleaned_question,
        list(questions.keys()),
        n=1,
        cutoff=0.3
    )

    if matches:
        matched_question = questions[matches[0]]
        return faq_data[matched_question]

    return "Sorry, I don't know the answer to that question."


def start_chatbot():
    print("\n========== FAQ CHATBOT ==========")
    print("Ask me a question.")
    print("Type 'exit' to close the chatbot.")

    while True:
        user_question = input("\nYou: ").strip()

        if user_question.lower() == "exit":
            print("Chatbot: Thank you for chatting. Goodbye!")
            break

        if not user_question:
            print("Chatbot: Please enter a question.")
            continue

        answer = get_answer(user_question)
        print("Chatbot:", answer)


start_chatbot()
