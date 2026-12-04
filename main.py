import os

from app import app
import routes  # Import routes to register them

if __name__ == "__main__":
    # Debug mode exposes an interactive debugger, so it is opt-in and the
    # server only listens on localhost unless HOST says otherwise.
    app.run(
        host=os.environ.get("HOST", "127.0.0.1"),
        port=int(os.environ.get("PORT", 5000)),
        debug=os.environ.get("FLASK_DEBUG", "0") == "1",
    )
