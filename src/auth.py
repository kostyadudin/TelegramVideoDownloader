import os
from telethon import TelegramClient
from dotenv import load_dotenv

load_dotenv()

class TelegramAuth:
    def __init__(self):
        self.api_id = int(os.getenv('API_ID'))
        self.api_hash = os.getenv('API_HASH')
        self.phone = os.getenv('PHONE')
        self.client = None
    
    async def connect(self):
        self.client = TelegramClient('session', self.api_id, self.api_hash)
        await self.client.start(phone=self.phone)
        return self.client
    
    async def disconnect(self):
        if self.client:
            await self.client.disconnect()
    
    async def logout(self):
        if self.client:
            await self.client.log_out()
            print("Logged out from Telegram successfully")
        else:
            print("No active session found")