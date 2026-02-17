#python app.py


from flask import Flask, render_template, request, jsonify
import openai
import os

app = Flask(__name__)

# 🔐 Add your OpenAI API key here
openai.api_key = "YOUR_OPENAI_API_KEY"  # Replace with your actual key

@app.route("/")
def home():
    """
    Renders the home page (index.html) where the user can chat with the AI assistant.
    """
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    """
    Handles POST requests to the /ask endpoint.
    Responds to user queries about Nipuni Kavindya using:
    1. Rule-based answers for keywords like skills, projects, education, or internship.
    2. OpenAI GPT response as a fallback for other queries.
    All replies end with 'Thank you!' for politeness.
    """
    # Get the user's message and convert it to lowercase for keyword matching
    user_message = request.json["message"].lower()
    
    # ---- Rule-based responses ----
    if "who" in user_message or "about" in user_message:
        reply = "Nipuni Kavindya is a third-year IT undergraduate at SLIIT specializing in full-stack development."

    elif "skill" in user_message:
        reply = "Her technical skills include React, JavaScript, TypeScript, Python, Node.js, MongoDB, MySQL, and Flask."

    elif "project" in user_message:
        reply = "She has developed a Book Store Web App, Financial Tracker Android App, Landslide Blog (ongoing), and an AI-powered portfolio."

    elif "education" in user_message:
        reply = "She is currently pursuing a BSc (Hons) in Information Technology at SLIIT, expected to graduate in 2027."

    elif "internship" in user_message:
        reply = "She is currently seeking an internship opportunity in frontend, backend, or full-stack development."

    else:
        # ---- Fallback to OpenAI GPT ----
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an AI assistant for Nipuni Kavindya's portfolio. "
                                   "Answer professionally about her skills, education, and projects."
                    },
                    {"role": "user", "content": user_message}
                ]
            )
            reply = response.choices[0].message.content

        except Exception as e:
            print("OpenAI API Error:", e)
            reply = "Sorry, something went wrong while fetching the answer!"

    # ---- Append polite ending ----
    reply = reply.strip()  # Remove extra spaces
    if not reply.endswith("Thank you!"):
        reply += " Thank you!"

    # Return the reply as JSON
    return jsonify({"reply": reply})

if __name__ == "__main__":
    # Run the Flask app in debug mode
    app.run(debug=True)

