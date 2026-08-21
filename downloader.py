import os
import click
import asyncio
from playwright.async_api import async_playwright

async def download_zoom_video(url: str, passcode: str, output_dir: str):
    async with async_playwright() as p:
        # Launching headless=False so it can be debugged easily if Zoom changes their UI, 
        # but you can change it to True once it's working reliably.
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context(accept_downloads=True)
        page = await context.new_page()

        print(f"Navigating to {url}...")
        await page.goto(url)
        
        # Check if passcode is required
        try:
            # Wait for either the passcode input or the main video player to appear
            await page.wait_for_selector('#passcode, input[type="password"], .video-player, video', timeout=15000)
        except Exception:
            pass # Timeout, let's continue and check manually
            
        if await page.locator('#passcode').is_visible() or await page.locator('input[type="password"]').is_visible():
            if not passcode:
                print("Error: A passcode is required for this recording, but none was provided.")
                await browser.close()
                return

            print("Entering passcode...")
            passcode_input = page.locator('#passcode')
            if not await passcode_input.is_visible():
                passcode_input = page.locator('input[type="password"]')
            
            await passcode_input.fill(passcode)
            
            # Click the submit button
            submit_btn = page.locator('#passcode_btn, button[type="submit"], button:has-text("Watch Recording"), button:has-text("Submit"), button:has-text("Access Recording")').first
            await submit_btn.click()
            
            # Wait for navigation or the player to load
            await page.wait_for_load_state('networkidle')
        
        print("Waiting for page to load and checking for download button...")
        
        try:
            # The download button is typically at the top right in the shared recording view
            download_btn = page.locator('a.download-btn, button.download-btn, a[aria-label="Download"], button[aria-label="Download"], a:has-text("Download"), button:has-text("Download")').first
            
            # Wait until the download button is visible
            await download_btn.wait_for(state="visible", timeout=15000)
            
            print("Download button found. Starting download...")
            async with page.expect_download(timeout=60000) as download_info:
                await download_btn.click()
            
            download = await download_info.value
            
            filename = download.suggested_filename
            if not filename.endswith('.mp4'):
                filename = 'zoom_recording.mp4'
                
            download_path = os.path.join(output_dir, filename)
            print(f"Saving video to {download_path}...")
            
            await download.save_as(download_path)
            print("Download completed successfully!")
            
        except Exception as e:
            print("Could not find or click the download button. The host may have disabled downloads.")
            print(f"Error details: {e}")
        
        finally:
            await browser.close()


@click.command()
@click.argument('url')
@click.option('--passcode', '-p', default=None, help='Passcode for the Zoom recording')
@click.option('--output', '-o', default='.', help='Output directory for the downloaded video')
def main(url, passcode, output):
    """
    Downloads a Zoom recording from a shared URL.
    
    URL is the shared link to the Zoom recording.
    """
    if not os.path.exists(output):
        os.makedirs(output)
        
    asyncio.run(download_zoom_video(url, passcode, output))

if __name__ == '__main__':
    main()
