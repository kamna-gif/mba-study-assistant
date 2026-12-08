# MBA Study Assistant — AI Capstone

**Student:** Kamna Pandey  
**Student ID:** 2026MBA23045  
**Registered email:** mba2026_kamna_pandey@aimt.ac.in

## What the app does
MBA Study Assistant helps students understand MBA subjects. It can:
- Explain a topic in simple language
- Prepare short revision notes
- Create a five-question quiz
- Draft an exam-style answer

The app uses Google Gemini through the official `google-genai` Python package and Streamlit for its interface.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

5. Enter your own Gemini API key in the app sidebar. The key is not included in this repository or ZIP.

## Deploy publicly with Streamlit Community Cloud
1. Create a public GitHub repository.
2. Upload `app.py`, `requirements.txt`, and `README.md`.
3. Open Streamlit Community Cloud and connect your GitHub account.
4. Create an app using the repository and `app.py` as the main file.
5. Deploy. Open the live URL and test several questions.
6. Do not commit an API key. For a public deployment, configure `GEMINI_API_KEY` in the app's Secrets settings. The app also allows a key to be entered in the sidebar for a session.

## Required submission screenshots
Take these screenshots from the live browser app, with the browser address bar visible:
- `screenshots/home.png` — app home page
- `screenshots/input.png` — app with an example question entered
- `screenshots/result.png` — generated AI answer

Do not use mock screenshots. Replace the instruction file in the screenshots folder with the three real screenshots before final submission.

## Before submitting
- Add the real live app URL and public GitHub repository URL to `Project_Report.pdf`.
- Confirm both links open.
- Confirm the public app can answer at least three example questions.
- Confirm no API key appears in code, README, report, screenshots, or repository.
- Create one ZIP named `AI_Capstone_Kamna_Pandey_2026MBA23045.zip`.

## Important
This starter package is prepared before deployment. The live app URL, GitHub URL, and live-app screenshots are pending and must be added after publishing and testing.
