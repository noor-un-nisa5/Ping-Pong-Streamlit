
import streamlit as st
import streamlit.components.v1 as components

# Page setup
st.set_page_config(page_title="Ping Pong Game", layout="wide")
st.title("🏓 Ping Pong Game")

st.markdown("""
**Controls:**  
- Player 1 (Left Paddle): Use slider  
- Player 2 (Right Paddle): Use slider
""")

# Canvas size
WIDTH = 800
HEIGHT = 500

# Slider controls for paddles
p1_y = st.slider("Player 1 Paddle (Left)", 0, HEIGHT-100, HEIGHT//2 - 50)
p2_y = st.slider("Player 2 Paddle (Right)", 0, HEIGHT-100, HEIGHT//2 - 50)

# JS + HTML Pong game (sliders control paddles)
html_code = f"""
<canvas id="gameCanvas" width="{WIDTH}" height="{HEIGHT}" style="border:2px solid white; background:black;"></canvas>
<script>
var canvas = document.getElementById("gameCanvas");
var ctx = canvas.getContext("2d");

// Paddle and ball setup
var paddleWidth = 15, paddleHeight = 100;
var ballSize = 20, ballX = {WIDTH/2}, ballY = {HEIGHT/2};
var ballDX = 5, ballDY = 4;
var p1Y = {p1_y}, p2Y = {p2_y};
var score1 = 0, score2 = 0;

function draw() {{
    ctx.clearRect(0,0,canvas.width,canvas.height);

    // Draw paddles
    ctx.fillStyle = "white";
    ctx.fillRect(50, p1Y, paddleWidth, paddleHeight);
    ctx.fillRect(canvas.width - 50 - paddleWidth, p2Y, paddleWidth, paddleHeight);

    // Draw ball
    ctx.fillStyle = "cyan";
    ctx.fillRect(ballX, ballY, ballSize, ballSize);

    // Draw scores
    ctx.font = "30px Arial";
    ctx.fillText(score1 + " : " + score2, canvas.width/2 - 30, 40);

    // Move ball
    ballX += ballDX;
    ballY += ballDY;

    // Bounce off top/bottom
    if(ballY <= 0 || ballY + ballSize >= canvas.height) ballDY *= -1;

    // Paddle collision
    if(ballX < 50 + paddleWidth && ballX + ballSize > 50 && ballY + ballSize > p1Y && ballY < p1Y + paddleHeight) {{
        ballDX *= -1;
        ballX = 50 + paddleWidth;
    }}
    if(ballX + ballSize > canvas.width - 50 - paddleWidth && ballX < canvas.width - 50 && ballY + ballSize > p2Y && ballY < p2Y + paddleHeight) {{
        ballDX *= -1;
        ballX = canvas.width - 50 - paddleWidth - ballSize;
    }}

    // Score update
    if(ballX < 0) {{ score2++; resetBall(); }}
    if(ballX + ballSize > canvas.width) {{ score1++; resetBall(); }}

    requestAnimationFrame(draw);
}}

function resetBall() {{
    ballX = canvas.width/2;
    ballY = canvas.height/2;
    ballDX = (Math.random() > 0.5 ? 1 : -1) * 5;
    ballDY = (Math.random() > 0.5 ? 1 : -1) * 4;
}}

draw();
</script>
"""

components.html(html_code, height=HEIGHT+20, scrolling=False)
