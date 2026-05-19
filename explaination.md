Flask : This is the web framework that runs your local server, handles incoming web requests and sends back responses.

Google.generativeai : The official Google SDK used to communicate with Gemini AI models.

os and dotenv : python-dotenv loads the hidden variables stored in your .env file (like your api key) into environment. os allows your python code to read those variables securely so you don't have to hardcode your secret key directly in the script.

'''
app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")
'''

app = Flask(_name_) : This create your web server application.
genai.configure(....) : This logs you into the gemini api using the secret key loaded from your .env file.
model = .... : This creates the AI model you will be chatting with , we are using gemini 2.5 flash.

'''
PERSONA = """
You are a Data Structures and Algorithms mentor.
...
"""
'''
This multi-line string is your system prompt. Instead of Gemini acting like a generic AI, you are explicitly giving it a personality and a strict set of rules.
You are telling it to guide the user with hints rather than just splitting out code answers.

Global State = chat_history = []
This is a simple list used to store the ongoing conversation. Because AI models don't naturally remember past messages, you have to manually store the conversation history and send it back to the AI every time you ask a new question so it has context. (Because this is a global variable, if you deployed this to the real internet, all visitors to your site would accidently share the same chat history! But for local testing, it works perfectly fine)

The Web Routes : Routes are the specific URLs your web server listens to. 

The frontend Route : 

'''
@app.route("/")
def index():
    return send_file("index.html")
'''
@app.route("/") : This defines the root URL (the homepage) of your website. When a user types your website address (localhost:5000 in this case) into their browser, this route is triggered.
def index(): : This defines the function that runs when the root URL is accessed.
return send_file("index.html") : This tells Flask to find the "index.html" file in the same folder as your Python script and send it to the user's browser. This file contains all the HTML, CSS, and JavaScript for the chatbot interface.


'''
@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    # ... logic ...
    return jsonify({"reply": reply})
'''
@app.route("/chat", methods=["POST"]) : This defines a route that listens for POST requests. POST is used when submitting data (like your message).
def chat(): : This defines the function that runs when a POST request is sent to /chat.
request.json.get("message") : This extracts the message text from the JSON data sent by the frontend.
return jsonify({"reply": reply}) : This sends the AI's response back to the frontend as JSON data.


# 2. Build the context for the AI
full_prompt = PERSONA + "\n\nConversation:\n"

for msg in chat_history:
    role = "User" if msg["role"] == "user" else "Mentor"
    full_prompt += f"{role}: {msg['content']}\n"

full_prompt += f"User: {user_input}\nMentor:"

Here, you are stitching together a massive string of text to send to Gemini. It combines:

Your strict PERSONA instructions.
The entire past chat_history so the AI remembers what you were just talking about.
The brand new user_input at the very bottom.

# 3. Get the answer from Gemini
response = model.generate_content(full_prompt)
reply = response.text

# 4. Save the new messages into memory
chat_history.append({"role": "user", "content": user_input})
chat_history.append({"role": "assistant", "content": reply})

# 5. Send the text back to the webpage
return jsonify({"reply": reply})

Finally, it asks Gemini to generate a response based on that massive stitched-together prompt. Once Gemini replies, it saves both your question and Gemini's answer into the chat_history list, and sends the AI's reply back to the webpage so the JavaScript can display it on your screen.

if __name__ == "__main__":
    app.run(debug=True)

This simply says: "If I run this file directly from the terminal (python app.py), start the Flask web server." debug=True is a very helpful setting—it means if your code crashes, the web page will show you exactly which line of Python caused the error, and it will automatically restart your server whenever you save changes to app.py.

