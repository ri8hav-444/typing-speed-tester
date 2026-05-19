import time

print(">>>> TYPING SPEED TESTER <<<<")

sentence="Python is a popular high-level programming language known for its simple and readable syntax. It is widely used in " \
"web development,artificial intelligence, data science, automation and software development."

print("\n > TYPE THIS SENTENCE EXACTLY\n\n")

print(sentence)

input("\n > Press enter when you are ready")

start_time=time.time()

typing= input("\n START TYPING...:")

end_time=time.time()

time_taken=end_time-start_time

words= len(sentence.split())

wpm= (words/time_taken)*60

print("\n>>> RESULT <<<")

print(f"Time taken: {round(time_taken,2)} seconds\n")

print(f"Typing speed: {round(wpm,2)} words per minute\n")

if typing== sentence:

    print("accuracy: 100%")

else:
    
    print("accuracy: Incorrect typing")
