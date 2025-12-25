# 🎵 Python CLI MP3 Player

A simple **Command Line based MP3 Player** built using **Python** and **Pygame**.  
This project allows you to play MP3 songs directly from the terminal with basic controls like **pause, resume, and stop**.

This project is beginner-friendly and helps in understanding:

- File handling in Python
- Using external libraries (pygame)
- Working with folders and user input
- Basic audio control logic

---

## 🚀 Features

- Play MP3 songs from a local folder
- Pause currently playing song
- Resume paused song
- Stop music anytime
- Simple and clean CLI interface

---

## 🧠 How This Project Works (Concept)

1. The program looks for a folder named **`music`**
2. It scans all `.mp3` files inside that folder
3. Displays a numbered song list in terminal
4. User selects a song number
5. Music starts playing using `pygame.mixer`
6. User can control playback using commands:
   - `P` → Pause
   - `R` → Resume
   - `S` → Stop

---

## 📂 Project Structure

python-mp3-player/
│
├── main.py
├── music/ ← (You have to create this)
│ ├── song1.mp3
│ ├── song2.mp3

---

## ⚠️ Important Note (Music Folder)

🎧 **Music files are NOT included in this repository**

**Reason:**  
GitHub does not allow uploading copyrighted audio files, and including music would violate GitHub policies.

👉 **You must manually add your own MP3 files**

### What you need to do:

1. Create a folder named **`music`**
2. Place your `.mp3` files inside it
3. Run the program

Example:

music/
├── mySong1.mp3
├── mySong2.mp3

---

## 🛠️ Setup Guide (Run on Your PC)

### 1️⃣ Install Python

Make sure Python is installed.

Check using:

```bash
python --version
```

2️⃣ Clone This Repository

```bash
git clone https://github.com/your-username/python-mp3-player.git
cd python-mp3-player
```

3️⃣ Install Required Library

This project uses pygame.

Install it using:

```bash
pip install pygame
```

run

```bash
python main.py

```
