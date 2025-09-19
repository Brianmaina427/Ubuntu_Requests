import requests
import os
from urllib.parse import urlparse

def main():
    """
    Main function to run the Ubuntu Image Fetcher.
    """
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from user
    url = input("Please enter the image URL: ")
    
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image
        print("Fetching image...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes (e.g., 404, 500)
        
        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename:
            # If the URL path has no filename, create a generic one
            filename = "downloaded_image.jpg"
            
        # Ensure the filename is not too long or contains invalid characters for the OS
        filename = "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_', '-')).rstrip()
        if len(filename) > 255: # Truncate filename if it's too long
            filename = filename[:255]
            
        # Handle cases where the URL ends with a directory
        if not '.' in filename:
            # Fallback to a generic name with a proper extension if no extension is found
            # This is a simple heuristic; a better way would be to check content-type
            filename += '.jpg'
            
        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP error occurred: {e}. The URL may not be valid or the image may not exist.")
    except requests.exceptions.ConnectionError as e:
        print(f"✗ Connection error occurred: {e}. Please check your internet connection or the URL.")
    except requests.exceptions.Timeout as e:
        print(f"✗ Timeout error occurred: {e}. The server took too long to respond.")
    except requests.exceptions.RequestException as e:
        print(f"✗ An unexpected requests error occurred: {e}")
    except OSError as e:
        print(f"✗ An OS error occurred (e.g., invalid filename): {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()