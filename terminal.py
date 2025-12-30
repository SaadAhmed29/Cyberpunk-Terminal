#!/usr/bin/env python3
"""
Cyberpunk Terminal: Year 2084
A dystopian cyberpunk CLI application with multiple modes and immersive aesthetics.
"""

import os
import sys
import time
import random
import json
import argparse
from datetime import datetime
from threading import Thread, Lock
from collections import deque

# Handle Windows curses installation
try:
    import curses
    from curses import wrapper
except ModuleNotFoundError:
    print("Installing required package for Windows...")
    print("Please run: pip install windows-curses")
    print("\nOr install it now:")
    import subprocess
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "windows-curses"])
        print("\nPackage installed! Please run the script again.")
    except:
        print("\nFailed to auto-install. Please manually run:")
        print("pip install windows-curses")
    sys.exit(1)

# Configuration
CONFIG = {
    "max_records": 500,
    "data_file": "encrypted_vault.json",
    "animation_speed": 0.03,
    "glitch_probability": 0.15
}

# Color scheme (curses color pairs)
COLOR_CYAN = 1
COLOR_MAGENTA = 2
COLOR_GREEN = 3
COLOR_RED = 4
COLOR_YELLOW = 5
COLOR_BLUE = 6

# Global data storage
vault_data = []
network_nodes = []
data_lock = Lock()


class GlitchEffect:
    """Handle glitch text effects"""
    
    @staticmethod
    def glitch_char(char):
        if random.random() < CONFIG["glitch_probability"]:
            return random.choice(['█', '▓', '▒', '░', '▀', '▄', '▌', '▐', '■', '□'])
        return char
    
    @staticmethod
    def glitch_text(text):
        return ''.join(GlitchEffect.glitch_char(c) for c in text)


class MatrixRain:
    """Matrix-style falling characters animation"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.columns = [deque(maxlen=height) for _ in range(width)]
        self.positions = [random.randint(-height, 0) for _ in range(width)]
        self.speeds = [random.choice([1, 2, 3]) for _ in range(width)]
        self.chars = "01アイウエオカキクケコサシスセソタチツテトナニヌネノ"
    
    def update(self):
        for i in range(self.width):
            if self.positions[i] < self.height:
                self.positions[i] += self.speeds[i]
                if self.positions[i] >= 0:
                    self.columns[i].append(random.choice(self.chars))


def draw_border(stdscr, y, x, height, width, title="", color=COLOR_CYAN):
    """Draw neon wireframe border"""
    try:
        # Top border
        stdscr.addstr(y, x, "╔" + "═" * (width - 2) + "╗", curses.color_pair(color))
        
        # Title
        if title:
            title_text = f"[ {title} ]"
            title_x = x + (width - len(title_text)) // 2
            stdscr.addstr(y, title_x, title_text, curses.color_pair(color) | curses.A_BOLD)
        
        # Side borders
        for i in range(1, height - 1):
            stdscr.addstr(y + i, x, "║", curses.color_pair(color))
            stdscr.addstr(y + i, x + width - 1, "║", curses.color_pair(color))
        
        # Bottom border
        stdscr.addstr(y + height - 1, x, "╚" + "═" * (width - 2) + "╝", curses.color_pair(color))
    except curses.error:
        pass


def draw_progress_bar(stdscr, y, x, width, percentage, label="", color=COLOR_GREEN):
    """Draw animated progress bar with cyberpunk aesthetics"""
    try:
        filled = int((width - 2) * percentage / 100)
        bar = "█" * filled + "░" * (width - 2 - filled)
        stdscr.addstr(y, x, f"[{bar}]", curses.color_pair(color))
        if label:
            stdscr.addstr(y, x + width + 2, f"{label} {percentage}%", curses.color_pair(color))
    except curses.error:
        pass


def typing_effect(stdscr, y, x, text, color=COLOR_CYAN, speed=0.02):
    """Simulate typing effect"""
    for i, char in enumerate(text):
        try:
            stdscr.addstr(y, x + i, char, curses.color_pair(color))
            stdscr.refresh()
            time.sleep(speed)
        except curses.error:
            break


def load_screen(stdscr, title, messages):
    """Display immersive loading screen"""
    stdscr.clear()
    height, width = stdscr.getmaxyx()
    
    # Title
    title_y = height // 4
    typing_effect(stdscr, title_y, (width - len(title)) // 2, title, COLOR_CYAN, 0.05)
    
    # Loading messages
    for i, msg in enumerate(messages):
        msg_y = title_y + 3 + i * 2
        typing_effect(stdscr, msg_y, 4, f"[>>>] {msg}", COLOR_GREEN, 0.01)
        
        # Progress bar
        bar_y = msg_y + 1
        for pct in range(0, 101, 5):
            draw_progress_bar(stdscr, bar_y, 4, 40, pct, color=COLOR_CYAN)
            stdscr.refresh()
            time.sleep(0.02)
    
    time.sleep(0.5)


def neural_network_dashboard(stdscr):
    """Neural Network Dashboard mode"""
    load_screen(stdscr, "NEURAL NETWORK DASHBOARD", [
        "Initializing neural pathways...",
        "Establishing secure connections...",
        "Loading data streams..."
    ])
    
    while True:
        stdscr.clear()
        height, width = stdscr.getmaxyx()
        
        # Header
        header = "═══ NEURAL NETWORK DASHBOARD ═══"
        stdscr.addstr(0, (width - len(header)) // 2, header, 
                     curses.color_pair(COLOR_CYAN) | curses.A_BOLD)
        
        # System status
        draw_border(stdscr, 2, 2, 8, width - 4, "SYSTEM STATUS", COLOR_CYAN)
        
        status_items = [
            ("CPU CORE", random.randint(45, 95), COLOR_GREEN),
            ("MEMORY", random.randint(60, 85), COLOR_YELLOW),
            ("NETWORK", random.randint(70, 99), COLOR_CYAN),
            ("SECURITY", random.randint(80, 100), COLOR_MAGENTA)
        ]
        
        for i, (label, value, color) in enumerate(status_items):
            y = 4 + i
            stdscr.addstr(y, 5, f"{label:12}", curses.color_pair(COLOR_CYAN))
            draw_progress_bar(stdscr, y, 20, 30, value, f"{value}%", color)
        
        # Active connections
        draw_border(stdscr, 10, 2, 8, width // 2 - 3, "ACTIVE CONNECTIONS", COLOR_GREEN)
        
        connections = [
            f"NODE-{random.randint(1000, 9999)} │ {random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}",
            f"NODE-{random.randint(1000, 9999)} │ {random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}",
            f"NODE-{random.randint(1000, 9999)} │ {random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}"
        ]
        
        for i, conn in enumerate(connections):
            if random.random() < 0.3:
                conn = GlitchEffect.glitch_text(conn)
            stdscr.addstr(12 + i, 5, conn, curses.color_pair(COLOR_GREEN))
        
        # Data streams
        draw_border(stdscr, 10, width // 2 + 1, 8, width // 2 - 3, "DATA STREAMS", COLOR_MAGENTA)
        
        for i in range(3):
            stream = f"STREAM_{i+1} │ {'█' * random.randint(5, 15)}"
            stdscr.addstr(12 + i, width // 2 + 4, stream, curses.color_pair(COLOR_MAGENTA))
        
        # Controls
        controls = "Press 'q' to exit │ 'm' for menu"
        stdscr.addstr(height - 2, (width - len(controls)) // 2, controls, 
                     curses.color_pair(COLOR_YELLOW))
        
        stdscr.refresh()
        
        stdscr.nodelay(True)
        try:
            key = stdscr.getch()
            if key == ord('q'):
                break
            elif key == ord('m'):
                return
        except:
            pass
        
        time.sleep(0.5)


def encrypted_vault(stdscr):
    """Encrypted Vault mode for secure file management"""
    global vault_data
    
    load_screen(stdscr, "ENCRYPTED VAULT", [
        "Decrypting quantum keys...",
        "Establishing secure channel...",
        "Loading vault data..."
    ])
    
    # Load existing data
    try:
        with open(CONFIG["data_file"], 'r') as f:
            vault_data = json.load(f)
    except FileNotFoundError:
        vault_data = []
    
    selected = 0
    mode = "view"  # view, add, encrypt, decrypt
    
    while True:
        stdscr.clear()
        height, width = stdscr.getmaxyx()
        
        # Header with holographic effect
        header = "╔═══════════════════════════════════════╗"
        title = "║    ENCRYPTED VAULT - YEAR 2084    ║"
        footer = "╚═══════════════════════════════════════╝"
        
        stdscr.addstr(0, (width - len(header)) // 2, header, curses.color_pair(COLOR_CYAN) | curses.A_BOLD)
        stdscr.addstr(1, (width - len(title)) // 2, title, curses.color_pair(COLOR_MAGENTA) | curses.A_BOLD)
        stdscr.addstr(2, (width - len(footer)) // 2, footer, curses.color_pair(COLOR_CYAN) | curses.A_BOLD)
        
        # File list
        draw_border(stdscr, 4, 2, height - 10, width - 4, "SECURE FILES", COLOR_CYAN)
        
        if vault_data:
            for i, record in enumerate(vault_data[:height - 12]):
                y = 6 + i
                status = "🔒" if record.get("encrypted", True) else "🔓"
                display = f"{status} [{record['id']:04d}] {record['name'][:40]}"
                
                if i == selected:
                    stdscr.addstr(y, 4, display, curses.color_pair(COLOR_GREEN) | curses.A_REVERSE)
                else:
                    stdscr.addstr(y, 4, display, curses.color_pair(COLOR_CYAN))
        else:
            stdscr.addstr(6, 4, "No files in vault. Press 'a' to add.", 
                         curses.color_pair(COLOR_YELLOW))
        
        # Status bar
        status_y = height - 5
        draw_border(stdscr, status_y, 2, 3, width - 4, "STATUS", COLOR_GREEN)
        status_text = f"Records: {len(vault_data)}/{CONFIG['max_records']} │ Selected: {selected + 1 if vault_data else 0}"
        stdscr.addstr(status_y + 1, 4, status_text, curses.color_pair(COLOR_GREEN))
        
        # Controls
        controls = "↑↓: Navigate │ a: Add │ e: Encrypt │ d: Decrypt │ del: Delete │ m: Menu │ q: Exit"
        stdscr.addstr(height - 2, (width - len(controls)) // 2, controls, 
                     curses.color_pair(COLOR_YELLOW))
        
        stdscr.refresh()
        
        key = stdscr.getch()
        
        if key == ord('q'):
            # Save data before exit
            with open(CONFIG["data_file"], 'w') as f:
                json.dump(vault_data, f, indent=2)
            break
        elif key == ord('m'):
            with open(CONFIG["data_file"], 'w') as f:
                json.dump(vault_data, f, indent=2)
            return
        elif key == curses.KEY_UP and selected > 0:
            selected -= 1
        elif key == curses.KEY_DOWN and selected < len(vault_data) - 1:
            selected += 1
        elif key == ord('a'):
            # Add new file
            if len(vault_data) < CONFIG["max_records"]:
                curses.echo()
                stdscr.addstr(height - 3, 4, "Enter filename: ", curses.color_pair(COLOR_CYAN))
                stdscr.refresh()
                filename = stdscr.getstr(height - 3, 20, 40).decode('utf-8')
                curses.noecho()
                
                if filename:
                    new_record = {
                        "id": len(vault_data) + 1,
                        "name": filename,
                        "encrypted": True,
                        "timestamp": datetime.now().isoformat()
                    }
                    vault_data.append(new_record)
                    
                    # Encryption animation
                    for i in range(100):
                        draw_progress_bar(stdscr, height - 3, 4, 40, i, "Encrypting", COLOR_GREEN)
                        stdscr.refresh()
                        time.sleep(0.02)
        elif key == ord('e') and vault_data:
            # Simulate encryption
            vault_data[selected]["encrypted"] = True
            for i in range(100):
                draw_progress_bar(stdscr, height - 3, 4, 40, i, "Encrypting", COLOR_GREEN)
                stdscr.refresh()
                time.sleep(0.01)
        elif key == ord('d') and vault_data:
            # Simulate decryption
            vault_data[selected]["encrypted"] = False
            for i in range(100):
                draw_progress_bar(stdscr, height - 3, 4, 40, i, "Decrypting", COLOR_MAGENTA)
                stdscr.refresh()
                time.sleep(0.01)
        elif key == curses.KEY_DC and vault_data:
            # Delete file
            vault_data.pop(selected)
            if selected >= len(vault_data) and selected > 0:
                selected -= 1


def dark_net_navigator(stdscr):
    """Dark Net Navigator - Browse fictional underground network"""
    global network_nodes
    
    # Generate procedural network nodes
    if not network_nodes:
        categories = ["Market", "Forum", "Database", "Server", "Node", "Gateway"]
        for i in range(20):
            network_nodes.append({
                "id": f"DN-{random.randint(1000, 9999)}",
                "name": f"{random.choice(categories)}-{random.randint(1, 999)}",
                "status": random.choice(["ONLINE", "UNSTABLE", "SECURE"]),
                "description": f"Underground {random.choice(['data exchange', 'communication hub', 'resource cache'])}"
            })
    
    load_screen(stdscr, "DARK NET NAVIGATOR", [
        "Establishing anonymous connection...",
        "Routing through proxy nodes...",
        "Scanning underground network..."
    ])
    
    selected = 0
    
    while True:
        stdscr.clear()
        height, width = stdscr.getmaxyx()
        
        # Header
        header = "▓▒░ DARK NET NAVIGATOR ░▒▓"
        stdscr.addstr(0, (width - len(header)) // 2, header, 
                     curses.color_pair(COLOR_MAGENTA) | curses.A_BOLD)
        
        # Network nodes
        draw_border(stdscr, 2, 2, height - 8, width - 4, "UNDERGROUND NETWORK", COLOR_MAGENTA)
        
        for i, node in enumerate(network_nodes[:height - 10]):
            y = 4 + i
            status_color = COLOR_GREEN if node["status"] == "ONLINE" else COLOR_YELLOW if node["status"] == "UNSTABLE" else COLOR_CYAN
            
            display = f"[{node['id']}] {node['name']:20} │ {node['status']:10}"
            
            if i == selected:
                stdscr.addstr(y, 4, display, curses.color_pair(status_color) | curses.A_REVERSE)
                # Show description
                desc_y = height - 6
                stdscr.addstr(desc_y, 4, f">>> {node['description']}", curses.color_pair(COLOR_CYAN))
            else:
                stdscr.addstr(y, 4, display, curses.color_pair(status_color))
        
        # Controls
        controls = "↑↓: Navigate │ Enter: Connect │ m: Menu │ q: Exit"
        stdscr.addstr(height - 2, (width - len(controls)) // 2, controls, 
                     curses.color_pair(COLOR_YELLOW))
        
        stdscr.refresh()
        
        key = stdscr.getch()
        
        if key == ord('q'):
            break
        elif key == ord('m'):
            return
        elif key == curses.KEY_UP and selected > 0:
            selected -= 1
        elif key == curses.KEY_DOWN and selected < len(network_nodes) - 1:
            selected += 1
        elif key == ord('\n'):
            # Connection animation
            for i in range(100):
                draw_progress_bar(stdscr, height - 3, 4, 40, i, "Connecting", COLOR_MAGENTA)
                stdscr.refresh()
                time.sleep(0.02)
            
            stdscr.addstr(height - 3, 4, "CONNECTION ESTABLISHED", curses.color_pair(COLOR_GREEN))
            stdscr.refresh()
            time.sleep(1)


def biometric_scanner(stdscr):
    """Biometric Scanner - Simulate authentication with DNA helix animation"""
    load_screen(stdscr, "BIOMETRIC SCANNER", [
        "Initializing DNA sequencer...",
        "Calibrating helix analyzer...",
        "Ready for authentication..."
    ])
    
    while True:
        stdscr.clear()
        height, width = stdscr.getmaxyx()
        
        # Header
        header = "▓▓▓ BIOMETRIC AUTHENTICATION SYSTEM ▓▓▓"
        stdscr.addstr(1, (width - len(header)) // 2, header, 
                     curses.color_pair(COLOR_CYAN) | curses.A_BOLD)
        
        # DNA Helix visualization
        draw_border(stdscr, 3, width // 4, height - 10, width // 2, "DNA HELIX SCAN", COLOR_GREEN)
        
        helix_chars = ["╱", "╲", "│", "─"]
        for i in range(height - 12):
            y = 5 + i
            x_offset = width // 2 - 10
            char_idx = (i + int(time.time() * 10)) % len(helix_chars)
            helix_str = " " * (i % 8) + helix_chars[char_idx] + " " * (8 - i % 8) + helix_chars[(char_idx + 2) % len(helix_chars)]
            try:
                stdscr.addstr(y, x_offset, helix_str, curses.color_pair(COLOR_GREEN))
            except curses.error:
                pass
        
        # Authentication status
        status_y = height - 7
        draw_border(stdscr, status_y, 2, 5, width - 4, "STATUS", COLOR_CYAN)
        
        auth_stages = [
            "Scanning retinal pattern...",
            "Analyzing fingerprint...",
            "Verifying DNA sequence...",
            "AUTHENTICATION: GRANTED"
        ]
        
        stage = (int(time.time() * 2) % len(auth_stages))
        status_color = COLOR_GREEN if stage == len(auth_stages) - 1 else COLOR_YELLOW
        stdscr.addstr(status_y + 2, 4, auth_stages[stage], curses.color_pair(status_color))
        
        # Progress bar
        progress = ((stage + 1) / len(auth_stages)) * 100
        draw_progress_bar(stdscr, status_y + 3, 4, width - 8, int(progress), color=COLOR_GREEN)
        
        # Controls
        controls = "Press 's' to scan │ 'm' for menu │ 'q' to exit"
        stdscr.addstr(height - 2, (width - len(controls)) // 2, controls, 
                     curses.color_pair(COLOR_YELLOW))
        
        stdscr.refresh()
        time.sleep(0.1)
        
        stdscr.nodelay(True)
        try:
            key = stdscr.getch()
            if key == ord('q'):
                break
            elif key == ord('m'):
                return
            elif key == ord('s'):
                # Full scan sequence
                for i in range(100):
                    draw_progress_bar(stdscr, height - 3, 4, 40, i, "Scanning", COLOR_CYAN)
                    stdscr.refresh()
                    time.sleep(0.03)
        except:
            pass


def data_stream_monitor(stdscr):
    """Data Stream Monitor - Real-time packet visualization"""
    load_screen(stdscr, "DATA STREAM MONITOR", [
        "Initializing packet sniffer...",
        "Configuring neon wireframes...",
        "Starting real-time monitoring..."
    ])
    
    packets = []
    
    while True:
        stdscr.clear()
        height, width = stdscr.getmaxyx()
        
        # Header
        header = "▬▬▬ DATA STREAM MONITOR ▬▬▬"
        stdscr.addstr(0, (width - len(header)) // 2, header, 
                     curses.color_pair(COLOR_CYAN) | curses.A_BOLD)
        
        # Generate new packets
        if random.random() < 0.3:
            packet = {
                "id": f"PKT-{random.randint(1000, 9999)}",
                "size": random.randint(64, 1500),
                "protocol": random.choice(["TCP", "UDP", "ICMP", "HTTP"]),
                "status": random.choice(["OK", "WARN", "ERROR"])
            }
            packets.append(packet)
            if len(packets) > height - 10:
                packets.pop(0)
        
        # Packet display
        draw_border(stdscr, 2, 2, height - 6, width - 4, "LIVE PACKETS", COLOR_CYAN)
        
        for i, pkt in enumerate(packets[-height + 8:]):
            y = 4 + i
            status_color = COLOR_GREEN if pkt["status"] == "OK" else COLOR_YELLOW if pkt["status"] == "WARN" else COLOR_RED
            
            # Neon wireframe effect
            bar_len = int((pkt["size"] / 1500) * 20)
            bar = "█" * bar_len + "░" * (20 - bar_len)
            
            display = f"{pkt['id']} │ {pkt['protocol']:6} │ {bar} │ {pkt['size']:4}B"
            
            if random.random() < 0.1:
                display = GlitchEffect.glitch_text(display)
            
            try:
                stdscr.addstr(y, 4, display, curses.color_pair(status_color))
            except curses.error:
                pass
        
        # Statistics
        stats_y = height - 4
        stats = f"Total Packets: {len(packets)} │ Rate: {random.randint(50, 200)}/s"
        stdscr.addstr(stats_y, 4, stats, curses.color_pair(COLOR_GREEN))
        
        # Controls
        controls = "Press 'c' to clear │ 'm' for menu │ 'q' to exit"
        stdscr.addstr(height - 2, (width - len(controls)) // 2, controls, 
                     curses.color_pair(COLOR_YELLOW))
        
        stdscr.refresh()
        time.sleep(0.2)
        
        stdscr.nodelay(True)
        try:
            key = stdscr.getch()
            if key == ord('q'):
                break
            elif key == ord('m'):
                return
            elif key == ord('c'):
                packets.clear()
        except:
            pass


def system_breach_minigame(stdscr):
    """Bonus: System Breach Mini-Game with easy coding challenges"""
    challenges = [
        {
            "question": "What is 2 + 2?",
            "answers": ["4", "FOUR"],
            "hint": "Basic arithmetic"
        },
        {
            "question": "What is the capital of France?",
            "answers": ["PARIS"],
            "hint": "European city"
        },
        {
            "question": "What color is the sky?",
            "answers": ["BLUE"],
            "hint": "Clear day weather"
        }
    ]
    
    load_screen(stdscr, "SYSTEM BREACH PROTOCOL", [
        "Initiating breach sequence...",
        "Loading security challenges...",
        "WARNING: Detection risk increasing..."
    ])
    
    challenge_idx = 0
    attempts = 3
    
    while challenge_idx < len(challenges) and attempts > 0:
        stdscr.clear()
        height, width = stdscr.getmaxyx()
        
        # Header
        header = "⚠ SYSTEM BREACH IN PROGRESS ⚠"
        stdscr.addstr(1, (width - len(header)) // 2, header, 
                     curses.color_pair(COLOR_RED) | curses.A_BOLD | curses.A_BLINK)
        
        challenge = challenges[challenge_idx]
        
        # Challenge display
        draw_border(stdscr, 3, 2, 10, width - 4, f"CHALLENGE {challenge_idx + 1}/{len(challenges)}", COLOR_YELLOW)
        
        stdscr.addstr(5, 4, f"Q: {challenge['question']}", curses.color_pair(COLOR_CYAN))
        stdscr.addstr(7, 4, f"Hint: {challenge['hint']}", curses.color_pair(COLOR_GREEN))
        stdscr.addstr(9, 4, f"Attempts remaining: {attempts}", curses.color_pair(COLOR_RED))
        
        # Input
        stdscr.addstr(11, 4, "Your answer: ", curses.color_pair(COLOR_CYAN))
        curses.echo()
        stdscr.refresh()
        
        try:
            answer = stdscr.getstr(11, 17, 40).decode('utf-8').strip().upper()
            curses.noecho()
            
            if answer.upper() in [a.upper() for a in challenge["answers"]]:
                # Success animation
                stdscr.addstr(13, 4, "✓ CORRECT! Access granted.", curses.color_pair(COLOR_GREEN) | curses.A_BOLD)
                stdscr.refresh()
                time.sleep(1)
                
                for i in range(100):
                    draw_progress_bar(stdscr, 15, 4, 40, i, "Breaching", COLOR_GREEN)
                    stdscr.refresh()
                    time.sleep(0.02)
                
                challenge_idx += 1
            else:
                attempts -= 1
                stdscr.addstr(13, 4, "✗ INCORRECT! Security alert triggered.", curses.color_pair(COLOR_RED) | curses.A_BOLD)
                stdscr.refresh()
                time.sleep(2)
        except:
            curses.noecho()
            break
    
    # Result
    stdscr.clear()
    if challenge_idx >= len(challenges):
        result = "█ BREACH SUCCESSFUL █"
        color = COLOR_GREEN
        msg = "New features unlocked! You've mastered the system."
    else:
        result = "█ BREACH FAILED █"
        color = COLOR_RED
        msg = "Security lockdown initiated. Try again later."
    
    stdscr.addstr(height // 2 - 2, (width - len(result)) // 2, result, 
                 curses.color_pair(color) | curses.A_BOLD)
    stdscr.addstr(height // 2, (width - len(msg)) // 2, msg, curses.color_pair(COLOR_CYAN))
    stdscr.addstr(height // 2 + 2, (width - 30) // 2, "Press any key to return...", 
                 curses.color_pair(COLOR_YELLOW))
    stdscr.refresh()
    stdscr.nodelay(False)
    stdscr.getch()


def main_menu(stdscr):
    """Main menu with mode selection"""
    modes = [
        ("Neural Network Dashboard", neural_network_dashboard),
        ("Encrypted Vault", encrypted_vault),
        ("Dark Net Navigator", dark_net_navigator),
        ("Biometric Scanner", biometric_scanner),
        ("Data Stream Monitor", data_stream_monitor),
        ("System Breach Mini-Game", system_breach_minigame),
        ("Exit", None)
    ]
    
    selected = 0
    
    # Intro animation
    stdscr.clear()
    height, width = stdscr.getmaxyx()
    
    intro_art = [
        "  ▄████▄▓██   ██▓ ▄▄▄▄   ▓█████  ██▀███   ██▓███  ▄• ▄▌ ███▄    █  ██ ▄█▀",
        " ▒██▀ ▀█ ▒██  ██▒▓█████▄ ▓█   ▀ ▓██ ▒ ██▒▓██░  ██▒█▪██▌ ██ ▀█   █  ██▄█▒ ",
        " ▒▓█    ▄ ▒██ ██░▒██▒ ▄██▒███   ▓██ ░▄█ ▒▓██░ ██▓▒█▌████▓██  ▀█ ██▒▓███▄░ ",
        " ▒▓▓▄ ▄██▒░ ▐██▓░▒██░█▀  ▒▓█  ▄ ▒██▀▀█▄  ▒██▄█▓▒ ▒▓▓█░█▒█▓██▒  ▐▌██▒▓██ █▄ ",
        " ▒ ▓███▀ ░░ ██▒▓░░▓█  ▀█▓░▒████▒░██▓ ▒██▒▒██▒ ░  ░▒▒█▓▀▒░▒██░   ▓██░▒██▒ █▄",
        " ░ ░▒ ▒  ░ ██▒▒▒ ░▒▓███▀▒░░ ▒░ ░░ ▒▓ ░▒▓░▒▓▒░ ░  ░ ▒▒ ░░  ░ ▒░   ▒ ▒ ▒ ▒▒ ▓▒",
        "   ░  ▒  ▓██ ░▒░ ▒░▒   ░  ░ ░  ░  ░▒ ░ ▒░░▒ ░      ▒ ░   ░ ░░   ░ ▒░░ ░▒ ▒░",
        " ░       ▒ ▒ ░░   ░    ░    ░     ░░   ░ ░░        ░ ░      ░   ░ ░ ░ ░░ ░ ",
    ]
    
    # Animate intro art line by line
    for i, line in enumerate(intro_art):
        if i < height - 5:
            try:
                typing_effect(stdscr, 2 + i, (width - len(line)) // 2, line, COLOR_CYAN, 0.02)
            except curses.error:
                pass
    
    subtitle = "YEAR 2084 - NEURAL INTERFACE ACTIVATED"
    try:
        typing_effect(stdscr, 12, (width - len(subtitle)) // 2, subtitle, COLOR_MAGENTA, 0.03)
    except curses.error:
        pass
    
    stdscr.refresh()
    time.sleep(2)
    
    while True:
        stdscr.clear()
        height, width = stdscr.getmaxyx()
        
        # Animated header
        timestamp = datetime.now().strftime("%Y.%m.%d %H:%M:%S")
        header = f"╔══════════════════════════════════════════════╗"
        title1 = f"║     CYBERPUNK TERMINAL INTERFACE v4.2     ║"
        title2 = f"║          {timestamp}          ║"
        footer = f"╚══════════════════════════════════════════════╝"
        
        try:
            stdscr.addstr(0, (width - len(header)) // 2, header, curses.color_pair(COLOR_CYAN) | curses.A_BOLD)
            stdscr.addstr(1, (width - len(title1)) // 2, title1, curses.color_pair(COLOR_MAGENTA) | curses.A_BOLD)
            stdscr.addstr(2, (width - len(title2)) // 2, title2, curses.color_pair(COLOR_GREEN))
            stdscr.addstr(3, (width - len(footer)) // 2, footer, curses.color_pair(COLOR_CYAN) | curses.A_BOLD)
        except curses.error:
            pass
        
        # Menu options
        menu_start_y = 6
        
        for i, (mode_name, _) in enumerate(modes):
            y = menu_start_y + i * 2
            
            if i == selected:
                prefix = "▶▶▶"
                display = f"{prefix} {mode_name}"
                try:
                    stdscr.addstr(y, (width - len(display)) // 2, display, 
                                curses.color_pair(COLOR_GREEN) | curses.A_BOLD | curses.A_REVERSE)
                except curses.error:
                    pass
            else:
                display = f"    {mode_name}"
                try:
                    stdscr.addstr(y, (width - len(display)) // 2, display, 
                                curses.color_pair(COLOR_CYAN))
                except curses.error:
                    pass
        
        # Status bar
        status_y = height - 4
        status = f"[SYSTEM] Online │ [SECURITY] Maximum │ [NODES] {random.randint(10, 50)} Connected"
        try:
            stdscr.addstr(status_y, (width - len(status)) // 2, status, 
                         curses.color_pair(COLOR_GREEN))
        except curses.error:
            pass
        
        # Controls
        controls = "↑↓ or W/S: Navigate │ Enter: Select │ Q: Quit"
        try:
            stdscr.addstr(height - 2, (width - len(controls)) // 2, controls, 
                         curses.color_pair(COLOR_YELLOW))
        except curses.error:
            pass
        
        stdscr.refresh()
        
        key = stdscr.getch()
        
        # Support both arrow keys and W/S keys
        if key == curses.KEY_UP or key == ord('w') or key == ord('W'):
            selected = (selected - 1) % len(modes)
        elif key == curses.KEY_DOWN or key == ord('s') or key == ord('S'):
            selected = (selected + 1) % len(modes)
        elif key == ord('\n') or key == ord(' '):
            if modes[selected][1] is None:
                break
            else:
                modes[selected][1](stdscr)
        elif key == ord('q') or key == ord('Q'):
            break


def outro_animation(stdscr):
    """Display outro animation before exit"""
    stdscr.clear()
    height, width = stdscr.getmaxyx()
    
    outro_messages = [
        "NEURAL INTERFACE SHUTTING DOWN...",
        "Disconnecting from network nodes...",
        "Purging session data...",
        "Encrypting local memory...",
        "Closing quantum channels...",
        "SYSTEM OFFLINE",
    ]
    
    # Display outro with animation
    for i, msg in enumerate(outro_messages):
        msg_y = height // 3 + i * 2
        if msg_y < height - 2:
            typing_effect(stdscr, msg_y, (width - len(msg)) // 2, msg, COLOR_CYAN, 0.02)
    
    # Final message
    final_msg = "Thanks for using CYBERPUNK TERMINAL v4.2"
    stdscr.addstr(height - 3, (width - len(final_msg)) // 2, final_msg, 
                 curses.color_pair(COLOR_MAGENTA) | curses.A_BOLD)
    
    stdscr.refresh()
    time.sleep(2)


def main(stdscr):
    """Initialize curses and run application"""
    # Initialize colors
    curses.start_color()
    curses.use_default_colors()
    
    curses.init_pair(COLOR_CYAN, curses.COLOR_CYAN, -1)
    curses.init_pair(COLOR_MAGENTA, curses.COLOR_MAGENTA, -1)
    curses.init_pair(COLOR_GREEN, curses.COLOR_GREEN, -1)
    curses.init_pair(COLOR_RED, curses.COLOR_RED, -1)
    curses.init_pair(COLOR_YELLOW, curses.COLOR_YELLOW, -1)
    curses.init_pair(COLOR_BLUE, curses.COLOR_BLUE, -1)
    
    # Configure curses
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(False)
    stdscr.timeout(100)
    
    # Run main menu
    main_menu(stdscr)


def cli_main():
    """Entry point with argument parsing"""
    parser = argparse.ArgumentParser(
        description="Cyberpunk Terminal: Year 2084 - A dystopian CLI experience",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cyberpunk_terminal.py              # Launch interactive interface
  python cyberpunk_terminal.py --mode vault # Direct access to encrypted vault
  python cyberpunk_terminal.py --help       # Show this help message

Modes:
  dashboard  - Neural Network Dashboard
  vault      - Encrypted Vault
  darknet    - Dark Net Navigator
  biometric  - Biometric Scanner
  monitor    - Data Stream Monitor
  breach     - System Breach Mini-Game
        """
    )
    
    parser.add_argument('--mode', '-m', 
                       choices=['dashboard', 'vault', 'darknet', 'biometric', 'monitor', 'breach'],
                       help='Launch directly into a specific mode')
    parser.add_argument('--version', '-v', action='version', version='Cyberpunk Terminal v4.2.2084')
    
    # Filter out Jupyter/Colab kernel arguments
    import sys
    filtered_args = [arg for arg in sys.argv[1:] if not arg.startswith('-f')]
    args = parser.parse_args(filtered_args)
    
    try:
        if args.mode:
            # Direct mode access
            mode_map = {
                'dashboard': neural_network_dashboard,
                'vault': encrypted_vault,
                'darknet': dark_net_navigator,
                'biometric': biometric_scanner,
                'monitor': data_stream_monitor,
                'breach': system_breach_minigame
            }
            wrapper(mode_map[args.mode])
        else:
            # Full interactive interface
            wrapper(main)
    except KeyboardInterrupt:
        print("\n[SYSTEM] Connection terminated by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERROR] Fatal system error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    cli_main()