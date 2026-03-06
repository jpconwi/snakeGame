# database.py
import sqlite3
import os
from datetime import datetime


class Database:
    def __init__(self, db_name="snake_game.db"):
        self.db_name = db_name
        self.init_database()

    def init_database(self):
        """Initialize database with required tables"""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Create scores table
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS scores
                       (
                           id
                           INTEGER
                           PRIMARY
                           KEY
                           AUTOINCREMENT,
                           player_name
                           TEXT
                           NOT
                           NULL,
                           score
                           INTEGER
                           NOT
                           NULL,
                           level
                           INTEGER
                           NOT
                           NULL,
                           date_played
                           TIMESTAMP
                           DEFAULT
                           CURRENT_TIMESTAMP,
                           spiral_pattern
                           TEXT
                       )
                       ''')

        # Create spiral_patterns table
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS spiral_patterns
                       (
                           id
                           INTEGER
                           PRIMARY
                           KEY
                           AUTOINCREMENT,
                           pattern_name
                           TEXT
                           NOT
                           NULL,
                           pattern_data
                           TEXT
                           NOT
                           NULL,
                           created_at
                           TIMESTAMP
                           DEFAULT
                           CURRENT_TIMESTAMP
                       )
                       ''')

        conn.commit()
        conn.close()

    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_name)

    def save_score(self, player_name, score, level, spiral_pattern=None):
        """Save player score to database"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
                       INSERT INTO scores (player_name, score, level, spiral_pattern)
                       VALUES (?, ?, ?, ?)
                       ''', (player_name, score, level, str(spiral_pattern) if spiral_pattern else None))

        conn.commit()
        conn.close()
        return cursor.lastrowid

    def get_high_scores(self, limit=10):
        """Get top scores"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
                       SELECT player_name, score, level, date_played
                       FROM scores
                       ORDER BY score DESC LIMIT ?
                       ''', (limit,))

        results = cursor.fetchall()
        conn.close()
        return results

    def save_spiral_pattern(self, pattern_name, pattern_data):
        """Save spiral pattern to database"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
                       INSERT INTO spiral_patterns (pattern_name, pattern_data)
                       VALUES (?, ?)
                       ''', (pattern_name, str(pattern_data)))

        conn.commit()
        conn.close()

    def get_spiral_patterns(self):
        """Get all spiral patterns"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM spiral_patterns ORDER BY created_at DESC')
        results = cursor.fetchall()
        conn.close()
        return results