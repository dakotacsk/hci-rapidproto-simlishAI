
import streamlit as st

def to_simlish(text):
    """Converts English text to Simlish."""
    simlish_mapping = {
        'a': 'o', 'b': 'b', 'c': 's', 'd': 'd', 'e': 'e', 'f': 'f', 'g': 'g', 'h': 'h',
        'i': 'i', 'j': 'j', 'k': 'k', 'l': 'l', 'm': 'm', 'n': 'n', 'o': 'a', 'p': 'p',
        'q': 'q', 'r': 'r', 's': 'c', 't': 't', 'u': 'u', 'v': 'v', 'w': 'w', 'x': 'x',
        'y': 'y', 'z': 'z',
        'A': 'O', 'B': 'B', 'C': 'S', 'D': 'D', 'E': 'E', 'F': 'F', 'G': 'G', 'H': 'H',
        'I': 'I', 'J': 'J', 'K': 'K', 'L': 'L', 'M': 'M', 'N': 'N', 'O': 'A', 'P': 'P',
        'Q': 'Q', 'R': 'R', 'S': 'C', 'T': 'T', 'U': 'U', 'V': 'V', 'W': 'W', 'X': 'X',
        'Y': 'Y', 'Z': 'Z',
        'hello': 'sul sul',
        'world': 'wumple',
        'yes': 'yibs',
        'no': 'neeb',
        'love': 'nooboo',
        'friend': 'chumcha'
    }
    
    words = text.lower().split()
    simlish_words = [simlish_mapping.get(word, ''.join(simlish_mapping.get(char, char) for char in word)) for word in words]
    return ' '.join(simlish_words).capitalize()

st.title("Simlish Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is up?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        simlish_response = to_simlish(prompt)
        st.markdown(simlish_response)
    st.session_state.messages.append({"role": "assistant", "content": simlish_response})
