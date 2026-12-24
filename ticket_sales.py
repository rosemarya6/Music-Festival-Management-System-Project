# Music festival Management System
# Ticket Sales Component

import sqlite3

# Connect to existing festival database
conn = sqlite3.connect('festival.db')
cursor = conn.cursor()

print("Ticket Sales database connected successfully.")