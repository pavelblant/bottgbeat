versions = {'WAW_Leasing': 'Ссылка на WAW Leasing placeholder', 'TrackOut_Leasing': 'Ссылка на Track Out Leasing placeholder', 'Exclusive': 'Ссылка на Exclusive placeholder'}

def send_version(user_choice):
    link = versions.get(user_choice, "Ошибка: версия не найдена")
    return link

print("BeatBot placeholder running")
