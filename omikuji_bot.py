import discord
import random
from discord.ext import commands
from dotenv import load_dotenv
import os

# Botのインスタンスを作成
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# おみくじの結果を定義
OMIKUJI_RESULTS = [
    "🎉 大吉！今日は絶好調！",
    "😊 中吉！ちょっといいことあるかも",
    "😐 小吉！まあまあかな〜",
    "😅 凶…今日は慎重に行こう",
    "💀 大凶！無理せず休もう"
]

@bot.event
async def on_ready():
    print(f'おみくじBotが起動しました！')

@bot.event
async def on_message(message):
    # Bot自身のメッセージには反応しない
    if message.author == bot.user:
        return

    # 「!おみくじ」と入力された場合
    if message.content == '!おみくじ':
        # ランダムで結果を選択
        result = random.choice(OMIKUJI_RESULTS)
        await message.channel.send(result)

    # コマンドの処理
    await bot.process_commands(message)

# 環境変数を読み込む
load_dotenv()

# Botを起動
bot.run(os.getenv('DISCORD_TOKEN'))
