# Admin Dashboard Logic
def generate_usage_report(user_data):
    report = {}
    for user in user_data:
        report[user['id']] = {
            "focus_time": user.get("focus_time", 0),
            "karma_points": user.get("karma", 0)
        }
    return report
