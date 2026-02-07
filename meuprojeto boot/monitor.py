import telebot
import requests
from telebot import types

# --- CONFIGURAÇÕES ---
TOKEN_BOT = "8522062929:AAGnvDmWecjFyYkbnOXD5f72HeBfifVDVBw"
bot = telebot.TeleBot(TOKEN_BOT)

def pegar_cotacoes():
    try:
        # IMPORTANTE: Use exatamente esses IDs para a API funcionar
        ids = "bitcoin,ethereum,solana,ripple" 
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={ids}&vs_currencies=brl"
        
        # Simulando um navegador para evitar bloqueio da API
        headers = {'User-Agent': 'Mozilla/5.0'}
        resposta = requests.get(url, headers=headers, timeout=10)
        
        if resposta.status_code != 200:
            print(f"Erro na API: {resposta.status_code}")
            return None
            
        dados = resposta.json()
        
        # Extraindo com segurança (se a moeda não vier, o código não quebra)
        precos = {
            "BTC": dados.get('bitcoin', {}).get('brl', 0),
            "ETH": dados.get('ethereum', {}).get('brl', 0),
            "SOL": dados.get('solana', {}).get('brl', 0),
            "XRP": dados.get('ripple', {}).get('brl', 0)
        }
        return precos
    except Exception as e:
        print(f"Erro detectado: {e}")
        return None

@bot.message_handler(commands=['start', 'menu'])
def menu(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📊 Ver Preços Agora", callback_data="ver_tudo"))
    bot.send_message(message.chat.id, "Robô Trader Ativo! Clique abaixo:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def responder(call):
    if call.data == "ver_tudo":
        p = pegar_cotacoes()
        if p:
            texto = (
                f"✅ *COTAÇÕES ATUAIS*\n\n"
                f"₿ BTC: R$ {p['BTC']:,.2f}\n"
                f"Ξ ETH: R$ {p['ETH']:,.2f}\n"
                f"☀️ SOL: R$ {p['SOL']:,.2f}\n"
                f"💧 XRP: R$ {p['XRP']:,.2f}"
            )
            bot.edit_message_text(texto, call.message.chat.id, call.message.message_id, parse_mode="Markdown")
        else:
            bot.answer_callback_query(call.id, "⚠️ Erro na API. Tente em 1 minuto.")

print("🤖 Robô iniciado. Digite /menu no Telegram.")
bot.polling() 
import os
from flask import Flask
from threading import Thread

# ... (Todo o seu código do bot continua aqui em cima) ...

# Criando um mini servidor para o Render não desligar o bot
app = Flask('')

@app.route('/')
def home():
    return "Bot Trader está Online!"

def run():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

def keep_alive():
    t = Thread(target=run)
    t.start()

if __name__ == "__main__":
    keep_alive() # Inicia o servidor web em segundo plano
    print("🤖 Robô iniciado e servidor de vida ativa rodando!")
    bot.polling(non_stop=True) # O bot agora roda sem parar