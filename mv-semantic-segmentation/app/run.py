"""Simple entrypoint to run the Flask app in development mode."""
from . import create_app

def main():
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)

if __name__ == "__main__":
    main()
