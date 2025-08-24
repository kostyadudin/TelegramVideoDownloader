# Telegram Video Downloader

Download videos from Telegram chats and channels.

## Setup

1. Get Telegram API credentials:
   - Go to https://my.telegram.org
   - Create an app and get `api_id` and `api_hash`

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create `.env` file:
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

## Usage

```bash
cd src
python main.py list                    # Show all your chats/channels
python main.py logout                  # Log out and delete session
python main.py <chat_name> [limit]     # Download videos
```

Examples:
- `python main.py list` - Show all connected chats/channels
- `python main.py logout` - Log out and delete session file
- `python main.py @mychannel` - List videos from channel
- `python main.py "My Group" 50` - List 50 videos from group
- `python main.py -1001234567890` - Use chat ID for groups without username
- `python main.py https://t.me/channel` - Use channel link

## Features

- List videos from private groups/channels
- Interactive selection and download
- Progress bars for downloads
- Resume interrupted downloads (automatic)
- Organized file storage

## Notes

- First run requires phone verification
- Session is saved for future use
- Videos are saved to `downloads/` folder

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.