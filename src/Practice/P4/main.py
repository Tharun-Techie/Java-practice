import streamlit as st
import re
import time
from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound
import subprocess
import tempfile
import os
import requests
from bs4 import BeautifulSoup

# Set page config
st.set_page_config(
    page_title="YouTube English Subtitles Fetcher",
    page_icon="📺",
    layout="centered"
)

def extract_video_id(url):
    """Extracts the video ID from a YouTube URL"""
    parsed_url = urlparse(url)
    
    if parsed_url.hostname in ["www.youtube.com", "youtube.com"]:
        if parsed_url.path == "/watch":
            return parse_qs(parsed_url.query).get("v", [None])[0]
        elif parsed_url.path.startswith("/embed/"):
            return parsed_url.path.split("/")[2]
    
    if parsed_url.hostname == "youtu.be":
        return parsed_url.path[1:]
    
    video_id = parse_qs(parsed_url.query).get("v", [None])[0]
    return video_id

def fetch_transcript_method1(video_id):
    """Method 1: youtube-transcript-api (your original method)"""
    try:
        PROMPT = "Give Insights,Learnings,Notes: "
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        return True, PROMPT + "\n".join(snip["text"] for snip in transcript)
    except TranscriptsDisabled:
        return False, "Transcripts are disabled for this video."
    except NoTranscriptFound:
        return False, "No transcript found for this video."
    except Exception as e:
        return False, str(e)

def fetch_transcript_method2(video_id):
    """Method 2: Direct YouTube API approach with user-agent rotation"""
    try:
        user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        ]
        
        for ua in user_agents:
            try:
                headers = {'User-Agent': ua}
                
                # Get video page to extract subtitle info
                video_url = f"https://www.youtube.com/watch?v={video_id}"
                response = requests.get(video_url, headers=headers, timeout=10)
                
                if response.status_code == 200:
                    # Look for subtitle links in the page source
                    content = response.text
                    
                    # Find subtitle URLs using regex
                    subtitle_pattern = r'"baseUrl":"([^"]*timedtext[^"]*)"'
                    matches = re.findall(subtitle_pattern, content)
                    
                    for match in matches:
                        if 'lang=en' in match or 'lang%3Den' in match:
                            # Clean the URL
                            subtitle_url = match.replace('\\u0026', '&').replace('\\', '')
                            
                            # Fetch the subtitle content
                            sub_response = requests.get(subtitle_url, headers=headers, timeout=10)
                            if sub_response.status_code == 200:
                                # Parse XML subtitle content
                                text_content = parse_subtitle_xml(sub_response.text)
                                if text_content:
                                    PROMPT = "Give Insights,Learnings,Notes: "
                                    return True, PROMPT + text_content
                
                time.sleep(1)  # Rate limiting
                
            except Exception as e:
                continue
                
        return False, "Could not fetch subtitles using direct method"
        
    except Exception as e:
        return False, f"Direct method error: {str(e)}"

def parse_subtitle_xml(xml_content):
    """Parse XML subtitle content"""
    try:
        # Remove XML tags and extract text
        import re
        
        # Find all text content between <text> tags
        text_pattern = r'<text[^>]*>(.*?)</text>'
        matches = re.findall(text_pattern, xml_content, re.DOTALL)
        
        text_parts = []
        for match in matches:
            # Remove HTML entities and tags
            clean_text = re.sub(r'&[^;]+;', '', match)
            clean_text = re.sub(r'<[^>]+>', '', clean_text)
            clean_text = clean_text.strip()
            
            if clean_text:
                text_parts.append(clean_text)
        
        return " ".join(text_parts)
        
    except Exception as e:
        return None

def fetch_transcript_method3_simple():
    """Method 3: Simple manual input for when APIs fail"""
    st.warning("🔧 **All automatic methods failed. Manual options:**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        **📋 Manual Method 1:**
        1. Open the video on YouTube
        2. Click the "..." menu below the video  
        3. Select "Show transcript"
        4. Copy the transcript text
        5. Paste it below
        """)
    
    with col2:
        st.info("""
        **📋 Manual Method 2:**
        1. Use browser extension "YouTube Transcript"
        2. Or use online tools like "youtubetranscript.com"
        3. Copy the transcript
        4. Paste it below
        """)
    
    manual_transcript = st.text_area(
        "Paste transcript here:",
        height=300,
        placeholder="Paste the manual transcript here..."
    )
    
    if manual_transcript.strip():
        PROMPT = "Give Insights,Learnings,Notes: "
        return True, PROMPT + manual_transcript.strip()
    
    return False, "No manual transcript provided"

# Main UI
st.title("📺 YouTube English Subtitles Fetcher")
st.markdown("**Ultimate reliability - tries multiple methods automatically**")

# Input section
url = st.text_input(
    "Enter YouTube URL:",
    placeholder="https://www.youtube.com/watch?v=VIDEO_ID",
    help="Paste any YouTube video URL here"
)

if url:
    video_id = extract_video_id(url)

    if not video_id:
        st.error("❌ **Error: Invalid YouTube URL!**")
    else:
        st.success(f"✅ **Video ID extracted:** `{video_id}`")
        
        # Show video preview
        st.video(url)
        
        # Process transcript with multiple methods
        if st.button("🎯 **Get Transcript (Multi-Method)**", type="primary", use_container_width=True):
            
            transcript_text = None
            method_used = None
            
            # Method 1: youtube-transcript-api (your original)
            with st.spinner("🔄 **Method 1:** Trying youtube-transcript-api..."):
                success, result = fetch_transcript_method1(video_id)
                if success:
                    transcript_text = result
                    method_used = "youtube-transcript-api"
                else:
                    st.warning(f"❌ Method 1 failed: {result}")
            
            # Method 2: Direct approach (if Method 1 failed)
            if not transcript_text:
                with st.spinner("🔄 **Method 2:** Trying direct YouTube API approach..."):
                    time.sleep(2)  # Rate limiting
                    success, result = fetch_transcript_method2(video_id)
                    if success:
                        transcript_text = result
                        method_used = "Direct API"
                    else:
                        st.warning(f"❌ Method 2 failed: {result}")
            
            # Method 3: Manual fallback
            if not transcript_text:
                st.error("❌ **All automatic methods failed due to YouTube restrictions**")
                success, result = fetch_transcript_method3_simple()
                if success:
                    transcript_text = result
                    method_used = "Manual input"
            
            # Display results
            if transcript_text:
                st.success(f"✅ **Transcript fetched using {method_used}!**")
                
                # Display transcript
                st.subheader("📝 Transcript")
                st.text_area(
                    label="Transcript Content",
                    value=transcript_text,
                    height=400,
                    help="Complete transcript with learning prompt",
                    label_visibility="collapsed"
                )
                
                # Actions
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if st.button("📋 **Copy Text**", use_container_width=True):
                        st.success("📋 **Select all text above and copy!**")
                
                with col2:
                    st.download_button(
                        label="📄 **Download TXT**",
                        data=transcript_text,
                        file_name=f"transcript_{video_id}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                
                with col3:
                    # Word count
                    word_count = len(transcript_text.split())
                    st.metric("Words", word_count)
            
            else:
                st.error("❌ **No transcript could be obtained**")
                
                st.info("""
                **🚀 Alternative Solutions:**
                
                1. **Try a different video** - this specific video may have restrictions
                
                2. **Use YouTube's built-in transcript:**
                   - Go to the video on YouTube
                   - Click "..." → "Show transcript"
                   - Copy manually
                
                3. **Browser Extensions:**
                   - Install "YouTube Transcript" Chrome extension
                   - Or "YouTube Summary with ChatGPT"
                
                4. **Wait and retry:** YouTube may be temporarily blocking requests
                """)

# Help section
st.markdown("---")
with st.expander("🔧 **Troubleshooting Guide**"):
    st.markdown("""
    **Common Issues & Solutions:**
    
    **HTTP 429 (Too Many Requests):**
    - YouTube is rate-limiting your IP
    - Wait 10-15 minutes before trying again
    - Try using a VPN or different network
    
    **"no element found" error:**
    - This is a known bug in youtube-transcript-api
    - The app automatically tries alternative methods
    
    **Video has no subtitles:**
    - Check if subtitles exist by going to YouTube manually
    - Some videos genuinely don't have any subtitles
    
    **All methods failing:**
    - Use the manual method provided in Method 3
    - YouTube may be blocking automated access temporarily
    """)

st.markdown("🔧 **Multi-Method YouTube Transcript Fetcher** - Maximum reliability with fallbacks")
