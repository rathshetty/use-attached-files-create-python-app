# Flask API Project

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Copy the example environment file and configure it if needed:
   ```bash
   cp .env.example .env
   ```

5. Run the application:
   ```bash
   flask run
   ```

## Usage

- Access the home route at `http://localhost:5000/` to see a welcome message.
- Send a POST request to `http://localhost:5000/data` with JSON data to receive it back.