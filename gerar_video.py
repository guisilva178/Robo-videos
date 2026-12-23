
import os, glob, random, subprocess, asyncio, json, requests
import edge_tts

GEMINI_KEY = os.environ["GEMINI_API_KEY"]

TG_TOKEN = os.environ["TELEGRAM_TOKEN"]

TG_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

prompt = """
Crie uma historinha curta e muito envolvente, do tipo que prende a atenção nos primeiros 3 segundos, para TikTok/Reels. Pode ser sobre qualquer tema curioso, mistério, superação ou fato bizarro.
Responda APENAS um JSON válido, sem markdown:
{
  "narracao": "Texto falado dinâmico, máximo 45 palavras",
  "legenda": "Descrição chamativa + hashtags"
}
"""
