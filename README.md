# Zoom Local Downloader

A Playwright-based Python CLI tool designed to download Zoom cloud recordings from shared links.

This tool automates a browser to navigate to a Zoom shared link, enter the passcode (if provided), and click the "Download" button to save the `.mp4` file locally. 

**Note:** This script does *not* use the official Zoom API and relies entirely on browser automation. Therefore, it will only work if the meeting host has explicitly enabled the **"Viewers can download"** permission for the recording.

## Features

- Works without Zoom API credentials.
- Bypasses passcode prompts automatically.
- Built with Python and Playwright.
- Simple Command Line Interface (CLI) powered by Click.

## Prerequisites

- Python 3.8+
- [Playwright](https://playwright.dev/python/)

## Setup and Installation

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone <your-repo-url>
   cd zoom_local_downloader
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
   ```

3. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install the Playwright browser binaries**:
   ```bash
   playwright install chromium
   ```

## Usage

Make sure your virtual environment is active, then run the `downloader.py` script.

### Basic Usage (No Passcode)
```bash
python downloader.py "https://zoom.us/rec/share/..."
```

### With a Passcode
```bash
python downloader.py "https://zoom.us/rec/share/..." --passcode "YOUR_PASSCODE"
# or
python downloader.py "https://zoom.us/rec/share/..." -p "YOUR_PASSCODE"
```

### Specifying an Output Directory
By default, the video is saved in the current directory. You can specify a different folder:
```bash
python downloader.py "https://zoom.us/rec/share/..." -p "YOUR_PASSCODE" --output ./my_videos
```

## How It Works

1. The script uses Playwright to launch a Chromium browser instance.
2. It navigates to the provided Zoom URL.
3. If a passcode input field is detected, the script enters the passcode and submits it.
4. It waits for the page to load and searches for the "Download" button.
5. If found, it triggers the download and saves the `.mp4` file to your local machine.

## Limitations

- **Requires Download Permissions:** If the host disabled downloading, the script will not find the download button and will fail. It cannot bypass this restriction as the video is streamed rather than offered as an `.mp4` file in that scenario.
- **UI Changes:** Since this relies on web scraping/automation, any significant changes to the Zoom web interface might break the script until the CSS selectors are updated.

## Development

If you want to modify or improve the script:

- **Debugging UI Issues:** In `downloader.py`, you can change `headless=False` (which is the default right now for visibility) to observe what the browser is doing. Once you deploy or want it to run silently in the background, you can set `headless=True`.
- **Modifying Selectors:** The core logic for finding buttons relies on CSS locators (e.g., `page.locator('a.download-btn')`). If Zoom changes their UI, these locators are the first place to check.

## License

MIT License
