# Telegram Lead Bot для Render

## Запуск

1. Создайте репозиторий на GitHub и залейте папку `telegram_lead_bot_render`.  
2. В Render: **New → Web Service → Connect GitHub Repo**.  
3. Environment → Python 3.13 (или 3.10+).  
4. Build Command: `pip install -r requirements.txt`  
5. Start Command: `python app.py`  
6. Environment Variables: добавьте
   ```
   BOT_TOKEN=твой_токен
   ADMIN_CHAT_ID=твой_chat_id
   ```
7. Redeploy. Бот запустится автоматически и будет работать 24/7.

Лиды сохраняются в `data/leads.csv`. Папка создаётся автоматически.