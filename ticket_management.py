# Music Festival Management System
# Ticket Management Component

import sqlite3

# Connect to the database
conn = sqlite3.connect('music_festival.db')
cursor = conn.cursor()

print("Ticket Management database connected successfully.")