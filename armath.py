
# import streamlit as st
# import requests

# # ---------------- CONFIG ----------------

# st.set_page_config(
#     page_title="Cyber Security",
#     page_icon="🔐",
#     layout="wide"
# )

# OLLAMA_URL = "http://localhost:11434/api/generate"
# MODEL = "llama3.2:1b"

# # ---------------- SESSION STATE ----------------

# if "page" not in st.session_state:
#     st.session_state.page = "Home"

# def change_page(page):
#     st.session_state.page = page

# # ---------------- CSS ----------------

# st.markdown(
#     """
#     <style>
#     .stButton > button {
#         background-color: #FCAD91;
#         color: black;
#         border-radius: 123px;
#         border: none;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # ---------------- NAVIGATION ----------------

# with st.container(border=True):
#     nav1, nav2, nav3, nav4 = st.columns(4)

#     with nav1:
#         st.button(
#             "Home",
#             use_container_width=True,
#             on_click=change_page,
#             args=("Home",)
#         )

#     with nav2:
#         st.button(
#             "About Us",
#             use_container_width=True,
#             on_click=change_page,
#             args=("About Us",)
#         )

#     with nav3:
#         st.button(
#             "Settings",
#             use_container_width=True,
#             on_click=change_page,
#             args=("Settings",)
#         )

#     with nav4:
#         st.button(
#             "Messages",
#             use_container_width=True,
#             on_click=change_page,
#             args=("Messages",)
#         )

# # ---------------- HOME PAGE ----------------

# if st.session_state.page == "Home":

#     st.title("Home Page")

#     st.image(
#         "https://businessdesign.scene7.com/is/image/businessdesign/column-security-05-hero?ts=1768361084888&dpr=off",
#         use_container_width=True
#     )

#     st.subheader("Text Security Checker")

#     text_check = st.text_area(
#         "Enter text for checking"
#     )

#     sensitive_words = [
#         "cvv",
#         "password",
#         "login",
#         "gmail"
#     ]

#     if st.button("Check Text"):

#         matches = [
#             word for word in sensitive_words
#             if word in text_check.casefold()
#         ]

#         if matches:
#             st.warning("Potentially sensitive words detected:")

#             for word in matches:
#                 st.write(f"⚠️ {word}")

#         else:
#             st.success("No listed keywords detected.")

#         st.write(f"Total matches: {len(matches)}")

# # ---------------- MESSAGES PAGE ----------------

# elif st.session_state.page == "Messages":

#     st.title("AI Cybersecurity Assistant")

#     message = st.text_input("Your message")

#     if st.button("Send"):

#         if not message.strip():
#             st.warning("Please enter a message.")

#         else:
#             prompt = (
#                 "You are a cybersecurity expert. "
#                 "Answer the following question accurately "
#                 "and explain technical terms simply:\n"
#                 f"{message}"
#             )

#             try:
#                 with st.spinner("AI is thinking..."):

#                     response = requests.post(
#                         OLLAMA_URL,
#                         json={
#                             "model": MODEL,
#                             "prompt": prompt,
#                             "stream": False
#                         },
#                         timeout=60
#                     )

#                     response.raise_for_status()

#                     data = response.json()

#                     answer = data.get("response")

#                     if answer:
#                         st.markdown("### AI Answer")
#                         st.write(answer)
#                     else:
#                         st.error("Ollama returned an empty answer.")

#             except requests.exceptions.ConnectionError:
#                 st.error(
#                     "Cannot connect to Ollama. "
#                     "Make sure Ollama is running."
#                 )

#             except requests.exceptions.Timeout:
#                 st.error("Request timed out. Try again.")

#             except requests.exceptions.HTTPError as e:
#                 st.error(f"HTTP error: {e}")

#             except (ValueError, requests.exceptions.RequestException) as e:
#                 st.error(f"Something went wrong: {e}")

# # ---------------- ABOUT US PAGE ----------------

# elif st.session_state.page == "About Us":

#     st.title("About Us")

#     st.write(
#         "Our project focuses on cybersecurity "
#         "and helping people understand online security."
#     )

# # ---------------- SETTINGS PAGE ----------------

# elif st.session_state.page == "Settings":

#     st.title("Settings")

#     st.write("Application settings will be available here.")

# # ---------------- EMAIL SECTION ----------------

# st.subheader("Email Greeting")

# a = st.text_input("Email:")

# if st.button("Email"):
#     if a.strip():
#         if "@" in a and "." in a.split("@")[-1]:
#             st.success("Hello " + a)
#         else:
#             st.error("Please enter a valid email address.")
#     else:
#         st.warning("Please enter your email.")


# st.subheader("password")
# a = st.text_input("password:")
# if st.button("password with numbers "):
#     if a.strip():
#             if 1 or 2 or 3 or 4 or 5 or 6 or 7 or 8 or 9 in a.split("@")[-1]:
#                 st.success(a+"is correct")
#             else:
#                 st.error("password")
#     else:
#         st.warning("whrite your password.")
    

import streamlit as st
import requests

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Cyber Security AI",
    page_icon="🔐",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "Home"

if "email_input" not in st.session_state:
    st.session_state.email_input = ""


# ---------------- NAVIGATION FUNCTION ----------------
def change_page(page):
    st.session_state.page = page

    # Clear email when leaving Home
    if page != "Home":
        st.session_state.email_input = ""


# ---------------- CSS DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #101820;
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton > button {
    background-color: #00ADB5;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #007F86;
    color: white;
}

textarea, input {
    background-color: #eeeeee !important;
    color: black !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.title("🔐 Cyber Security AI")
st.caption("Your personal cybersecurity assistant")

# ---------------- NAVIGATION ----------------
nav1, nav2, nav3 = st.columns(3)

with nav1:
    st.button(
        "🏠 Home",
        use_container_width=True,
        on_click=change_page,
        args=("Home",)
    )

with nav2:
    st.button(
        "💬 Messages",
        use_container_width=True,
        on_click=change_page,
        args=("Messages",)
    )

with nav3:
    st.button(
        "ℹ️ About",
        use_container_width=True,
        on_click=change_page,
        args=("About",)
    )

st.divider()


# ---------------- HOME PAGE ----------------w
if st.session_state.page == "Home":

    st.header("Welcome to Cyber Security AI")

    st.write(
        "This application helps you understand cybersecurity "
        "and identify potentially dangerous messages."
    )

    # EMAIL SECTION - ONLY ON HOME
    st.subheader("📧 Email")

    email = st.text_input(
        "Enter your email:",
        key="email_input",
        placeholder="example@gmail.com"
    )
    password = st.text_input(
            "Enter your password:",
            key="password_input",
            placeholder="123456"
    )
    
    name = st.text_input(
        "Enter your name:",
        key="name_input",
        placeholder="John Doe"
    )
    age = st.text_input(
        "Enter your age:",
        key="age_input",
        placeholder="25"
    )

    if st.button("Submit"):
        if "@" in email and "." in email and age.isdigit() and int(age) > 16:
            st.success("Information entered successfully!")
        else:
            st.error("Please enter valid information.")

    st.divider()

    # TEXT SECURITY CHECKER
    st.subheader("🛡️ Security Text Checker")

    user_text = st.text_area(
        "Enter a message to check:",
        placeholder="Write your message here..."
    )

    dangerous_words = [
        "cvv",
        "password",
        "login",
        "gmail"
    ]

    if st.button("Check Text"):
        text_lower = user_text.lower()

        found_words = [
            word for word in dangerous_words
            if word in text_lower
        ]

        if found_words:
            st.warning(
                "⚠️ Potentially sensitive words found: "
                + ", ".join(found_words)
            )
        else:
            st.success("No listed keywords found.")

    st.divider()

    # AI SECTION - OLLAMA
    st.subheader("🤖 Ask Cyber Security AI")

    prompt = st.text_area(
        "Ask your cybersecurity question:",
        placeholder="How can I protect my password?"
    )

    if st.button("Ask AI"):
        if prompt.strip():
            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "llama3.2:1b",
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=120
                )

                if response.status_code == 200:
                    answer = response.json().get(
                        "response",
                        "No answer received."
                    )
                    st.success("AI Response:")
                    st.write(answer)
                else:
                    st.error("AI server returned an error.")

            except requests.exceptions.RequestException:
                st.error(
                    "Cannot connect to Ollama. "
                    "Make sure Ollama is running."
                )
        else:
            st.warning("Please enter a question.")


# ---------------- MESSAGES PAGE ----------------
elif st.session_state.page == "Messages":

    st.header("💬 Messages")

    st.write("Welcome to the Messages page!")

    st.info(
        "This page is for future messages and notifications."
    )


# ---------------- ABOUT PAGE ----------------
elif st.session_state.page == "About":

    st.header("ℹ️ About Cyber Security AI")

    st.write("""
    Cyber Security AI is a project designed to help users
    understand online security.

    Features:
    - Email input
    - Security text checker
    - AI cybersecurity assistant
    - Dangerous keyword detection
    """)

    st.success("Stay safe online! 🔐")


# ---------------- TERMINAL COMMANDS ----------------

# py -3.14 -m pip install streamlit requests
# py -3.14 -m streamlit run "......\\...py"
