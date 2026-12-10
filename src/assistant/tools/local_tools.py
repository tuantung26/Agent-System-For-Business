from datetime import datetime, timezone


def current_time():
    return {"time": datetime.now(timezone.utc).strftime("%H:%M UTC")}


LOCAL_TOOLS = {"current_time": current_time}
