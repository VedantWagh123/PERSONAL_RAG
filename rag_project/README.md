# 📚 My AI Study Buddy

This is a simple AI tool that helps you study. It only looks at the notes you give it, so it does not make mistakes or talk about things that are not in your notes.

## 🧠 Simple Explanation
This project works by first searching your notes for relevant information and then using AI to generate an answer based only on that data.

It ensures:
- **No hallucination**: It never makes up information.
- **Accurate answers**: Every answer comes directly from your files.
- **Exam-focused**: Get accurate, exam-ready answers from your own notes.

---


## 🌟 What does it do?
- **Only uses your notes**: It will only answer questions from the files you put in the `data` folder.
- **Easy to read**: It gives answers with small paragraphs and bullet points so you can learn quickly.
- **No errors**: It automatically finds the best AI model to use so it does not crash.

---

## 🛠️ What tools did I use?
- **Python**: The main language used to build this.
- **Streamlit**: Used to make the simple website for the tool.
- **Gemini**: The "brain" of the AI.
- **FAISS**: Used to help the AI search through your notes very fast.

---

## 🚀 How does it work?
1. **Reading**: It reads your text files.
2. **Cutting**: It cuts long notes into small pieces.
3. **Saving**: It saves those pieces in a special "search box" (FAISS).
4. **Answering**: When you ask a question, it finds the right piece from your notes and tells you the answer.

---

## ⚡ How to run it?

### 1. Prepare
Make sure you have Python installed. Then run these commands in your terminal:
```bash
# Install the needed tools
pip install -r requirements.txt
```

### 2. Set API Key
Create a file named `.env` and put your Google API key inside:
```env
GOOGLE_API_KEY=your_key_here
```

### 3. Load Notes
Put your study notes in the `data` folder. Then run:
```bash
python main.py
```

### 4. Start the App
Run this command to open the study tool:
```bash
streamlit run app.py
```

---
*That's it! Now you can ask the AI anything from your notes.*

## 🧪 Sample Input & Output

**Input:**
What is deadlock?

**Output:**
Deadlock is a situation in Operating Systems where processes are unable to proceed because each is waiting for resources held by others.

Key Points:
- Occurs when processes are stuck indefinitely
- Requires 4 conditions:
  - Mutual exclusion
  - Hold and wait
  - No preemption
  - Circular wait

Summary:
Deadlock prevents processes from executing further due to resource dependency.

