import random
import webbrowser
import os

# Generate random number
number_to_guess = random.randint(1, 100)

# HTML content (styled nicely)
html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>🎯 Number Guessing Game</title>
<style>
body {{
    margin: 0;
    padding: 0;
    background: linear-gradient(135deg,#89f7fe,#66a6ff);
    font-family: Arial, sans-serif;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
    color:#333;
}}
.container {{
    background:white;
    border-radius:20px;
    box-shadow:0 10px 25px rgba(0,0,0,0.1);
    padding:40px 50px;
    text-align:center;
    width:400px;
}}
h1 {{
    font-size:28px;
    margin-bottom:20px;
}}
input[type="number"] {{
    width:60%;
    padding:10px;
    font-size:16px;
    border:2px solid #66a6ff;
    border-radius:8px;
    outline:none;
    text-align:center;
    margin-bottom:15px;
}}
input[type="button"] {{
    padding:10px 20px;
    background-color:#66a6ff;
    border:none;
    border-radius:8px;
    color:white;
    font-size:16px;
    cursor:pointer;
    margin-left:5px;
}}
input[type="button"]:hover {{
    background-color:#4e8ef7;
}}
.message {{
    margin-top:15px;
    font-size:18px;
    font-weight:bold;
}}
</style>
</head>
<body>
<div class="container">
<h1>🎯 Guess the Number!</h1>
<input type="number" id="guessInput" placeholder="Enter your guess">
<input type="button" value="Submit" onclick="checkGuess()">
<input type="button" value="Reset" onclick="resetGame()">
<div class="message" id="message"></div>
<footer style="margin-top:20px;color:#666;">Range: 1 - 100</footer>
</div>
<script>
let numberToGuess = {number_to_guess};
let attempts = 0;

function checkGuess(){{
    let input = document.getElementById('guessInput');
    let msg = document.getElementById('message');
    let guess = parseInt(input.value);
    if(isNaN(guess) || guess<1 || guess>100){{
        msg.textContent = "Enter a valid number 1-100!";
        msg.style.color = "red";
        return;
    }}
    attempts++;
    if(guess<numberToGuess){{
        msg.textContent = "Too low! ⬇️ Attempts: " + attempts;
        msg.style.color = "blue";
    }} else if(guess>numberToGuess){{
        msg.textContent = "Too high! ⬆️ Attempts: " + attempts;
        msg.style.color = "orange";
    }} else {{
        msg.textContent = "🎉 Correct! Number was " + numberToGuess + ". Attempts: " + attempts;
        msg.style.color = "green";
        numberToGuess = Math.floor(Math.random()*100)+1;
        attempts = 0;
    }}
}}

function resetGame(){{
    numberToGuess = Math.floor(Math.random()*100)+1;
    attempts = 0;
    document.getElementById('guessInput').value = "";
    document.getElementById('message').textContent = "New number generated! Start guessing.";
    document.getElementById('message').style.color = "black";
}}
</script>
</body>
</html>
"""

# Save HTML to a temporary file
file_path = "guess_game.html"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

# Open in default browser
webbrowser.open(f"file://{os.path.abspath(file_path)}")

print("✅ Number Guessing Game opened in your browser!")
