import os
import asyncio
from telethon.tl.types import MessageMediaDocument
from tqdm.asyncio import tqdm

class VideoDownloader:
    def __init__(self, client):
        self.client = client
        self.download_path = '../downloads'
    
    async def get_videos_from_chat(self, chat_name, limit=100):
        videos = []
        async for message in self.client.iter_messages(chat_name, limit=limit):
            if message.media and isinstance(message.media, MessageMediaDocument):
                if message.media.document.mime_type.startswith('video/'):
                    # Extract filename from document attributes
                    filename = f'video_{message.id}.mp4'
                    for attr in message.media.document.attributes:
                        if hasattr(attr, 'file_name') and attr.file_name:
                            filename = attr.file_name
                            break
                    
                    videos.append({
                        'id': message.id,
                        'date': message.date,
                        'size': message.media.document.size,
                        'filename': filename
                    })
        return videos
    
    async def download_video(self, chat_name, message_id, filename=None):
        message = await self.client.get_messages(chat_name, ids=message_id)
        if not filename:
            filename = f'video_{message_id}.mp4'
        
        file_path = os.path.join(self.download_path, filename)
        
        with tqdm(unit='B', unit_scale=True, desc=filename) as pbar:
            def progress_callback(current, total):
                pbar.total = total
                pbar.update(current - pbar.n)
            
            await self.client.download_media(message, file_path, progress_callback=progress_callback)
        
        return file_path