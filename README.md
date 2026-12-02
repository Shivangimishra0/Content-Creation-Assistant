# ✍️ Content Creation Assistant

### An AI-Powered Content Generation Web Application

The **Content Creation Assistant** is a Generative AI-powered web application built using Python and Streamlit. It helps users create customized written content quickly by using the Gemini API.

The application allows users to generate content for blogs, articles, social media posts, product descriptions, emails, and advertisements. Users can customize the writing tone, content length, and target audience.

Generated content can be edited, reviewed, and downloaded as a Microsoft Word document.

---

## 🚀 Features

- **AI-Powered Content Generation:** Generate written content using the Gemini API.
- **Multiple Content Types:** Create blogs, articles, social media posts, product descriptions, emails, and advertisements.
- **Customizable Writing Tone:** Choose from Professional, Friendly, Creative, Formal, Simple, and Persuasive tones.
- **Flexible Content Length:** Generate short, medium, or long content.
- **Target Audience Selection:** Customize content for a specific audience.
- **Editable AI Output:** Review and modify generated content before downloading.
- **Word Count:** Automatically calculate the word count of the edited content.
- **Word Document Export:** Download generated content as a Microsoft Word document.
- **Clear Content:** Remove generated content from the application using the clear button.
- **Secure API Configuration:** Store API credentials in environment variables instead of hardcoding them in the source code.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and backend processing |
| Streamlit | Interactive web application interface |
| Gemini API | Generative AI content creation |
| Google GenAI Client | Communication with the Gemini API |
| python-dotenv | Loading environment variables |
| python-docx | Generating Microsoft Word documents |

---

## ⚙️ How It Works

The application follows a simple content generation workflow:

1. Enter a topic for content generation.
2. Select the content type, writing tone, and desired length.
3. Specify the target audience.
4. Click the **Generate Content** button.
5. The application constructs a structured prompt using the selected preferences.
6. The prompt is sent to the configured Gemini model.
7. The generated content is displayed in an editable text area.
8. Review and modify the generated content.
9. Check the automatically calculated word count.
10. Download the final content as a Word document.

---

## 📋 Prerequisites

Before running the project, make sure you have:

- Python installed on your computer.
- A Gemini API key.
- Git installed if you want to clone the repository.
- An internet connection for accessing the Gemini API.

---

## 📥 Installation and Setup

### 1. Clone the Repository

Open your terminal or PowerShell and run:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd "Content Creation Assistant"
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

Alternatively, download the repository as a ZIP file and extract it.

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install streamlit google-genai python-dotenv python-docx
```

### 4. Configure the Gemini API Key

Create a file named `.env` in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your actual API key.

**Important:** Never upload your `.env` file or API key to GitHub. Keep your credentials private.

### 5. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Replace `app.py` with the actual name of your Streamlit entry-point file if it is different.

The application will open in your default web browser.

---

## 📂 Project Structure

A suggested project structure is:

```text
Content Creation Assistant