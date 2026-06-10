# College FAQ Chatbot (TF-IDF + Cosine Similarity)

## 📌 Project Overview
This project serves as an intelligent automated assistant for answering college-related queries. It uses **Natural Language Processing (NLP)** techniques—specifically **TF-IDF (Term Frequency-Inverse Document Frequency)** and **Cosine Similarity**—to retrieve precise answers from a predefined FAQ dataset.

The system is designed to handle queries related to **Admissions, Courses, Fees, Scholarships, Hostels, and Contact details**, ensuring that users get instant, accurate responses without needing manual intervention.

---

## 🏗️ System Architecture

1.  **User Interface (Frontend)**:
    *   A responsive, glassmorphism-styled web page (`static/index.html`).
    *   Accepts natural language input from the user.
    *   Displays intelligent chat responses and suggested topics.

2.  **API Layer (Backend)**:
    *   Built with **FastAPI** (`app/main.py`).
    *   Exposes a REST endpoint `/ask` to handle user queries.
    *   Serves static assets and the frontend.

3.  **NLP Logic (The "Brain")**:
    *   **Preprocessing**: Converts queries to lowercase and removes punctuation.
    *   **Vectorization**: Uses `TfidfVectorizer` (from `scikit-learn`) to convert text into numerical vectors.
    *   **Retrieval**: Calculates the **Cosine Similarity** between the user's query vector and stored FAQ vectors.
    *   **Decision**: Returns the answer with the highest similarity score. If the score is below a strict threshold (0.5), it returns a standard fallback message.

---

## 🚀 Chatbot Working Logic (Step-by-Step)

1.  **Input**: User types: *"What is the fee structure?"*
2.  **Preprocessing**: Text is cleaned -> `"what is the fee structure"`
3.  **Vectorization**:
    *   The system has already converted all standard FAQ questions into vectors on startup.
    *   The user's input is converted into a vector using the same vocabulary.
4.  **Similarity Check**:
    *   The system compares the input vector with every FAQ vector.
    *   Example Score:
        *   vs "What is the fee structure?": **0.95** (High Match)
        *   vs "Where is the hostel?": **0.05** (Low Match)
5.  **Validation**:
    *   Is the best score (0.95) > Threshold (0.5)? **YES**.
6.  **Response**: Returns the answer associated with the best match.
    *   *System Response*: "Fee structure for each program is published in the official fee schedule..."

---

## 💻 Technical Stack

-   **Language**: Python 3.8+
-   **Backend**: FastAPI
-   **ML/NLP**: scikit-learn (TF-IDF, Cosine Similarity)
-   **Frontend**: Vanilla HTML5, CSS3, JavaScript
-   **Dataset**: JSON (`faq.json`)

---

## 📂 Project Structure

```
FAQ_BOT/
├── app/
│   ├── main.py          # FastAPI application & endpoints
│   ├── nlp.py           # NLP Logic (Vectorization & Search)
│   └── data_loader.py   # Utility to load JSON dataset
├── static/
│   └── index.html       # User Interface
├── faq.json             # Knowledge Base (Admissions, Fees, etc.)
├── requirements.txt     # Python dependencies
└── README.md            # Documentation
```

---

## 🛠️ How to Run

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Server**:
    ```bash
    python -m uvicorn app.main:app --reload
    ```

3.  **Access the Bot**:
    Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

---

## 📝 Authors
Developed for College Submission / Internship Project.
**Strict Adherence to Quality & Plagiarism-Free Standards.**
project demo link : 
https://www.linkedin.com/posts/sri-shanmathi-anbalagan_im-excited-to-present-one-of-my-projects-activity-7466165791495802881-brjs?utm_medium=ios_app&rcm=ACoAAEtB3lgBloV0rK06v9f0fitbo_wmbRvoo6M&utm_source=social_share_send&utm_campaign=share_via
