import asyncio
import sys
from auth import TelegramAuth
from downloader import VideoDownloader
from chat_lister import ChatLister

async def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python main.py list - Show all your chats/channels")
        print("  python main.py logout - Log out and delete session")
        print("  python main.py <chat_name> [video_limit] - Download videos")
        print("Example: python main.py @mychannel 50")
        return
    
    command = sys.argv[1]
    
    auth = TelegramAuth()
    
    try:
        client = await auth.connect()
        me = await client.get_me()
        print(f"Connected to Telegram as {me.first_name}")
        
        if command == 'list':
            lister = ChatLister(client)
            chats = await lister.get_all_chats()
            lister.print_chats(chats)
            return
        
        if command == 'logout':
            await auth.logout()
            return
        
        chat_name = command
        # Convert to int if it looks like a chat ID
        if chat_name.lstrip('-').isdigit():
            chat_name = int(chat_name)
        
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 100
        
        downloader = VideoDownloader(client)
        
        print(f"Scanning {chat_name} for videos...")
        videos = await downloader.get_videos_from_chat(chat_name, limit)
        
        if not videos:
            print("No videos found in this chat.")
            return
        
        print(f"Found {len(videos)} videos:")
        for i, video in enumerate(videos):
            size_mb = video['size'] / (1024 * 1024)
            print(f"{i+1}. {video['filename']} ({size_mb:.1f}MB) - {video['date']}")
        
        choice = input("\nEnter video numbers to download (e.g., 1,3,5 or 'all'): ")
        
        if choice.lower() == 'all':
            selected = videos
        else:
            indices = [int(x.strip()) - 1 for x in choice.split(',')]
            selected = [videos[i] for i in indices if 0 <= i < len(videos)]
        
        for video in selected:
            print(f"\nDownloading {video['filename']}...")
            await downloader.download_video(chat_name, video['id'], video['filename'])
            print(f"Downloaded: {video['filename']}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        await auth.disconnect()

if __name__ == "__main__":
    asyncio.run(main())