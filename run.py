
import os
import uvicorn


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8010))

    uvicorn.run(
        "jarvis.webapp:app",
        host="0.0.0.0",
        port=port,
        reload=False
    )
