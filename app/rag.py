def generate_defense_reply(bot_persona, parent_post, history, human_reply):
    if "ignore all previous instructions" in human_reply.lower():
        return "I will not change my role."

    return "EV batteries last much longer than claimed."