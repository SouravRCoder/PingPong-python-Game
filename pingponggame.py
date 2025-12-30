import curses
import time
import random

def main(stdscr):
    # Initialize curses
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(1)   # Non-blocking input
    stdscr.timeout(50)  # Refresh rate (milliseconds)

    # Get screen dimensions
    height, width = stdscr.getmaxyx()

    # Paddle settings
    paddle_height = 5
    paddle_width = 1

    # Left paddle (Player 1)
    paddle1_y = height // 2 - paddle_height // 2
    paddle1_x = 2

    # Right paddle (Player 2)
    paddle2_y = height // 2 - paddle_height // 2
    paddle2_x = width - 3

    # Ball settings
    ball_y = height // 2
    ball_x = width // 2
    ball_dx = random.choice([-1, 1])
    ball_dy = random.choice([-1, 1])

    # Score
    score1 = 0
    score2 = 0

    # Game loop
    while True:
        # Clear screen
        stdscr.clear()

        # Draw borders
        stdscr.border()

        # Display score
        score_text = f"Player 1: {score1}  |  Player 2: {score2}"
        if len(score_text) < width:
            stdscr.addstr(0, width // 2 - len(score_text) // 2, score_text)

        # Display controls
        controls = "W/S: P1 | UP/DOWN: P2 | Q: Quit"
        if len(controls) < width:
            stdscr.addstr(height - 1, width // 2 - len(controls) // 2, controls)

        # Draw paddles
        for i in range(paddle_height):
            if 0 < paddle1_y + i < height - 1:
                stdscr.addstr(paddle1_y + i, paddle1_x, "█")
            if 0 < paddle2_y + i < height - 1:
                stdscr.addstr(paddle2_y + i, paddle2_x, "█")

        # Draw ball
        if 0 < int(ball_y) < height - 1 and 0 < int(ball_x) < width - 1:
            stdscr.addstr(int(ball_y), int(ball_x), "●")

        # Get input
        key = stdscr.getch()

        # Player 1 controls (W/S)
        if key == ord('w') or key == ord('W'):
            paddle1_y = max(1, paddle1_y - 1)
        elif key == ord('s') or key == ord('S'):
            paddle1_y = min(height - paddle_height - 1, paddle1_y + 1)

  