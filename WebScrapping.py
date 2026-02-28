from bs4 import BeautifulSoup  #del módulo bs4, necesitamos BeautifulSoup

import requests

import schedule



def bot_send_text(bot_message):
    
    bot_token = '8315467727:AAHjUYTUa3aHV-69YOFHdL_h0NMg6wplIWE'
    bot_chatID = '7568226973'
    send_text = 'https://api.telegram.org/bot' + bot_token + '/sendMessage?chat_id=' + bot_chatID + '&parse_mode=Markdown&text=' + bot_message

    response = requests.get(send_text)
    
    return response

    

def xrp_scraping():

    url = requests.get('https://coinmarketcap.com/es/currencies/xrp/')

    soup = BeautifulSoup(url.content, 'html.parser')

    result = soup.find('span', {'class': 'sc-65e7f566-0 WXGwg base-text'})
    result2 = soup.find('p', {'class': 'sc-71024e3e-0 sc-9e7b7322-1 bgxfSG dXVXKV change-text'})
    color = result2.get('color')
    
    if(color == 'red'):
        format_result = result.text + " con una bajada del " +result2.text
    elif(color =='green'):
        format_result = result.text + " con una subida del " +result2.text
    else:
        format_result = result.text + " sin subida "

    print (format_result)

    return format_result



def report():

    xrp_price = f'El precio de xrp es de {xrp_scraping()}'

    bot_send_text(xrp_price)

    test_bot = bot_send_text('¡Hola, Telegram!')

    

if __name__ == '__main__':

    schedule.every().day.at("13:53").do(report)
    while True:

        schedule.run_pending()