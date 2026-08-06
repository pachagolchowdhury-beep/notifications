# notifications 🔔

A small Python project that pops up a custom Windows notification (with an icon, a clickable button, and your own sound) instead of the default boring system alert. Made for personal projects, websites, or just as a custom reminder pinger.

## What it does

When you run the script, it:
- Shows a Windows toast notification with a custom title, message, and icon
- Adds a clickable "Open" button on the notification that launches a link of your choice
- Plays a custom sound file through `pygame` while the notification is up

There are a couple of earlier versions of this in the repo too (`sound.py`, `notification.py.py`) from when I was experimenting with different notification libraries — `new notif.py` is the most complete one and the one to actually use.

## Prerequisites

- Python 3
- [`winotify`](https://pypi.org/project/winotify/) — for the Windows toast notification
- [`pygame`](https://pypi.org/project/pygame/) — for playing the custom sound

Install both with:
```bash
pip install winotify pygame
```

> Note: `winotify` is Windows-only, since it hooks into the native Windows notification system.

## Setup

Before running, you'll need to point the script at your own files:

1. Open `new notif.py`
2. Replace `icon= r"path for your image!"` with the path to an icon image (a `.png` works well — `moon.png` in this repo is an example)
3. Replace `pygame.mixer.music.load(r"audio link!")` with the path to a sound file you want to play (e.g. the `.mp3` included in this repo)
4. (Optional) Change the `title`, `msg`, and the `launch` link in `toast.add_actions()` to whatever you want the button to open

## Usage

```bash
python "new notif.py"
```

This will show the toast notification and start playing the sound. The script waits (`while pygame.mixer.music.get_busy()`) until the sound finishes before exiting.

## Credits

Notification sound used in testing: `universfield-new-notification-033-480571.mp3`

## Notes

This was a learning project — expect rough edges. Contributions, suggestions, or "hey this is a better way to do X" comments are welcome!

