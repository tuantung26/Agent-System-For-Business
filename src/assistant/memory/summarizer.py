def summarize(messages):
    questions = [message.content[:120] for message in messages if message.type == "human"]
    return " · ".join(questions[-3:])
