import utils.session
import streamlit as st
import random
import string

# Function to generate a strong password
def generate_password(length, use_digits, use_special):
    if length < 6:
        return "Password length should be at least 6 characters!"
    
    characters = string.ascii_letters  # Includes uppercase & lowercase letters
    password = []

    # Ensure at least one digit if selected
    if use_digits:
        characters += string.digits
        password.append(random.choice(string.digits))

    # Ensure at least one special character if selected
    if use_special:
        characters += string.punctuation
        password.append(random.choice(string.punctuation))

    # Fill remaining characters randomly
    password += random.choices(characters, k=length - len(password))
    random.shuffle(password)  # Shuffle to ensure randomness
    
    return "".join(password)

# Function to check password strength based on entropy
def check_password_strength(password):
    length = len(password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in string.punctuation for char in password)
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)

    # Strength criteria
    if length >= 12 and has_digit and has_special and has_upper and has_lower:
        return "🟢 Very Strong"
    elif length >= 10 and (has_digit or has_special) and (has_upper or has_lower):
        return "🟡 Strong"
    elif length >= 8:
        return "🟠 Medium"
    else:
        return "🔴 Weak"

# Streamlit UI
st.title("🔐 Secure Password Generator")

# User input
length = st.slider("🔢 Select Password Length:", min_value=6, max_value=32, value=16)
use_digits = st.checkbox("🔢 Include Numbers (0-9)")
use_special = st.checkbox("🔣 Include Special Characters (!@#$%^&*)")

# Generate password on button click
if st.button("🔄 Generate Password"):
    password = generate_password(length, use_digits, use_special)
    
    # Display password with copy button
    st.success("✅ Your secure password is generated!")
    st.code(password, language="python")
    
    # Show strength level
    strength = check_password_strength(password)
    st.write(f"🔍 **Password Strength:** {strength}")
