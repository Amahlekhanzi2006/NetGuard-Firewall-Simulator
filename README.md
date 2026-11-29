# NetGuard – Python Firewall Simulator

NetGuard is a Python-based mini firewall simulator designed to demonstrate basic network traffic monitoring and firewall decision-making.

The project simulates incoming network connections, checks IP addresses and port numbers against predefined firewall rules, and classifies connections as either ALLOWED or BLOCKED.

It also includes a web-based dashboard built with Flask, HTML and CSS to display simulated network activity.

## Features

- Simulates network traffic using sample IP addresses and port numbers.
- Checks connections against predefined firewall rules.
- Identifies trusted and blocked IP addresses.
- Allows or blocks connections based on configured rules.
- Records simulated network activity with timestamps.
- Displays traffic statistics on a web dashboard.
- Includes search and filtering for network activity.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Git and GitHub

## Project Structure

```text
NetGuard/
│
├── app.py
├── firewall.py
├── firewall_logs.txt
├── requirements.txt
├── README.md
│
├── static/
│   └── style.css
│
└── templates/
    └── index.html
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Amahlekhanzi2006/NetGuard-Firewall-Simulator.git
```

### 2. Open the project folder

```bash
cd NetGuard-Firewall-Simulator
```

### 3. Install the required dependency

```bash
pip install -r requirements.txt
```

### 4. Start the Flask application

```bash
python app.py
```

### 5. Open the dashboard

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

Click **Simulate Traffic** to generate simulated network activity.

## Learning Objectives

This project helped me develop practical experience with:

- Python programming and functions.
- Basic firewall rules and network traffic concepts.
- IP addresses and port numbers.
- Flask web application development.
- Connecting a Python application to an HTML dashboard.
- Git version control and GitHub.

## Important Note

NetGuard is an educational firewall simulator. It demonstrates basic firewall decision-making using simulated network traffic. It does not monitor or block actual network connections on a computer or network.

## Author

Amahle Khanzi

Bachelor of Information and Communication Technology – Internet of Things

GitHub: https://github.com/Amahlekhanzi2006