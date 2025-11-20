# import streamlit as st
# import subprocess

# st.title("Ping Pong Launcher")

# if st.button("Launch Game"):
#     subprocess.Popen(["python", "app.py"])


import streamlit as st
import subprocess
import sys
import os

st.set_page_config(page_title="Ping Pong Launcher", page_icon="🏓")

st.title("🏓 Full-Screen Ping Pong Game")
st.write(
    """
    Controls:
    - Player 1: W (Up), S (Down)  
    - Player 2: I (Up), K (Down)  
    - ESC: Exit game
    """
)

# Button to launch the game
if st.button("▶ Launch Ping Pong"):
    # Ensure the path to Python and game.py
    python_exe = sys.executable  # uses the current Python interpreter
    game_path = os.path.join(os.getcwd(), "app.py")
    
    if os.path.exists(game_path):
        subprocess.Popen([python_exe, game_path])
        st.success("Game launched in a separate window!")
    else:
        st.error("Cannot find 'game.py'. Make sure it is in the same folder as this app.")
