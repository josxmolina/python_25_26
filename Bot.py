import requests

def bot_send_text(bot_message):
    
    bot_token = '8315467727:AAHjUYTUa3aHV-69YOFHdL_h0NMg6wplIWE'
    bot_chatID = '7568226973'
    send_text = 'https://api.telegram.org/bot' + bot_token + '/sendMessage?chat_id=' + bot_chatID + '&parse_mode=Markdown&text=' + bot_message

    response = requests.get(send_text)
    return response

test_bot = bot_send_text('Que pasa')