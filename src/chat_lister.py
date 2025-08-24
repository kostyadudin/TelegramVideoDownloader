from telethon.tl.types import Channel, Chat

class ChatLister:
    def __init__(self, client):
        self.client = client
    
    async def get_all_chats(self):
        chats = []
        async for dialog in self.client.iter_dialogs():
            entity = dialog.entity
            if isinstance(entity, (Channel, Chat)):
                # Convert to proper chat ID format
                chat_id = entity.id
                if isinstance(entity, Channel):
                    chat_id = int('-100' + str(entity.id))
                
                chat_info = {
                    'id': chat_id,
                    'title': entity.title,
                    'username': getattr(entity, 'username', None),
                    'type': 'channel' if isinstance(entity, Channel) and entity.broadcast else 'group',
                    'members': getattr(entity, 'participants_count', 'Unknown')
                }
                chats.append(chat_info)
        return chats
    
    def print_chats(self, chats):
        print(f"\nFound {len(chats)} chats/channels:")
        print("-" * 60)
        
        for i, chat in enumerate(chats, 1):
            if chat['username']:
                identifier = f"@{chat['username']}"
            else:
                identifier = f"ID: {chat['id']} (use this ID to access)"
            
            print(f"{i:2d}. {chat['title']}")
            print(f"    Type: {chat['type'].title()} | Access: {identifier}")
            print(f"    Members: {chat['members']}")
            print()