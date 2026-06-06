# Demo Recording Guide

This guide will help you create a professional demo video or GIF for your GitHub repository.

## 🎬 What to Show in Your Demo

### Recommended Flow (2-3 minutes)

1. **Introduction (5 seconds)**
   - Show the landing page
   - Highlight the main navigation tabs

2. **Document Upload (20 seconds)**
   - Navigate to Documents tab
   - Upload 2-3 sample documents (PDF, TXT, or MD)
   - Show the document list

3. **Configuration Creation (30 seconds)**
   - Go to Configurations tab
   - Click "Create Configuration"
   - Show the form with different options:
     - Chunking strategies
     - Embedding models (highlight local vs API-based)
     - Retrieval methods
     - Index types
   - Create a configuration

4. **Build Index (15 seconds)**
   - Click "Build Index" button
   - Show the building progress
   - Confirmation when complete

5. **Query & Test (45 seconds)**
   - Navigate to Query & Test tab
   - Select the configuration
   - Ask a question relevant to your documents
   - Show the answer appearing
   - Highlight:
     - Retrieved sources with scores
     - Response time
     - Number of chunks searched/retrieved

6. **Compare Configurations (30 seconds)**
   - Go to Compare tab
   - Select 2-3 different configurations
   - Ask the same question
   - Show side-by-side comparison with:
     - Different answers
     - Performance metrics chart
     - Response time comparison

7. **Chunks Viewer (15 seconds)**
   - Go to Chunks tab
   - Select a configuration
   - Show how documents are chunked
   - Display a few chunk examples

## 🎥 Recording Tools

### For Mac Users

**QuickTime Player** (Built-in, Free)
```bash
# Open QuickTime
# File > New Screen Recording
# Select area or full screen
# Click record button
```

**Kap** (Free, Recommended)
- Download: https://getkap.co/
- Features: Easy editing, export to MP4/GIF
- Lightweight and user-friendly

### For Windows Users

**Xbox Game Bar** (Built-in)
- Press `Windows + G`
- Click record button
- Stop with `Windows + Alt + R`

**OBS Studio** (Free, Advanced)
- Download: https://obsproject.com/
- Professional-grade recording
- More control over quality

### For Linux Users

**SimpleScreenRecorder** (Free)
```bash
sudo apt install simplescreenrecorder  # Debian/Ubuntu
```

**Kazam** (Free)
```bash
sudo apt install kazam
```

## 📐 Recording Settings

### Video Settings
- **Resolution**: 1920x1080 (1080p) or 1280x720 (720p)
- **Frame Rate**: 30 fps minimum, 60 fps preferred
- **Duration**: 2-3 minutes ideal, max 5 minutes
- **Format**: MP4 (H.264 codec)

### Screen Setup
- **Browser Zoom**: 100% (or 90% if UI is too large)
- **Window Size**: Maximize browser or use consistent size
- **Hide Distractions**: 
  - Close unnecessary tabs
  - Hide bookmarks bar
  - Turn off notifications
  - Clean desktop if recording full screen

## ✂️ Editing Tips

### Basic Editing
1. **Trim** unnecessary parts at start/end
2. **Speed up** slow parts (indexing, loading) to 2x
3. **Add text overlays** for key features
4. **Highlight** mouse cursor (if tool supports it)

### Optional Enhancements
- Add background music (royalty-free)
- Add voice narration
- Include title card at start
- Add "Call to Action" at end (GitHub star, fork, etc.)

## 🎞️ Converting to GIF

GIFs are great for README files (auto-play, no player needed) but have limitations:
- **Max file size**: 10MB for GitHub inline display
- **Duration**: Keep under 30 seconds
- **Quality**: Lower than video

### Conversion Tools

**ezgif.com** (Web-based, Easy)
1. Go to https://ezgif.com/video-to-gif
2. Upload your MP4
3. Adjust settings:
   - Size: 800-1000px width
   - Frame rate: 10-15 fps
   - Start/end time to trim
4. Click "Convert to GIF"
5. Optimize if > 10MB

**ffmpeg** (Command-line)
```bash
# Install ffmpeg
brew install ffmpeg  # Mac
sudo apt install ffmpeg  # Linux

# Convert MP4 to GIF
ffmpeg -i demo.mp4 -vf "fps=10,scale=800:-1:flags=lanczos" -c:v gif demo.gif

# Optimize GIF size
ffmpeg -i demo.gif -vf "split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" optimized.gif
```

## 📤 Uploading to GitHub

### Option 1: Embed in README (Recommended)
Best for GIFs < 10MB

```markdown
![Demo](demo.gif)
```

Or with link:
```markdown
[![Demo](demo.gif)](https://youtu.be/your-video-id)
```

### Option 2: Link to YouTube
Upload full video to YouTube, embed in README:

```markdown
[![Watch Demo](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://youtu.be/VIDEO_ID)
```

### Option 3: GitHub Releases
For large files (> 10MB), attach to a GitHub release:

1. Go to Releases > Create new release
2. Attach your demo.mp4
3. Link in README:
```markdown
[📺 Watch Demo Video](https://github.com/username/RAG-Exploration/releases/download/v1.0/demo.mp4)
```

### Option 4: External Hosting
- **Vimeo**: Professional, ad-free
- **Streamable**: Quick, no account needed
- **CloudFlare Stream**: Reliable CDN

## 📝 Demo Script Template

Use this script while recording:

```
[00:00 - Introduction]
"RAG Exploration Platform - an interactive tool for testing different RAG strategies"

[00:05 - Documents]
"First, let's upload some documents"
*Upload 2-3 files*
"We support PDF, TXT, Markdown, and DOCX files"

[00:20 - Configuration]
"Now let's create a RAG configuration"
*Click Create Configuration*
"We can choose from different chunking strategies"
*Hover over options*
"Select embedding models - including local models that don't need API keys"
*Scroll through options*
"And pick our retrieval method"
*Create configuration*

[00:50 - Build Index]
"Now we build the index to process our documents"
*Click Build Index*
"This creates vector embeddings for semantic search"
*Wait for completion*

[01:05 - Query]
"Let's ask a question"
*Type question*
"The system retrieves relevant chunks and generates an answer"
*Show results*
"We can see which sources were used, with similarity scores"
*Scroll through sources*

[01:50 - Compare]
"The Compare feature lets us test multiple configurations side-by-side"
*Select 2-3 configs*
*Enter question*
"We can see how different strategies affect the results and performance"
*Show comparison chart*

[02:35 - Conclusion]
"Check out the repository for installation instructions and documentation"
"Star and fork to support the project!"
```

## ✅ Pre-Recording Checklist

- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] At least 2 sample documents ready
- [ ] Multiple configurations created (or plan to create during demo)
- [ ] Browser window sized appropriately
- [ ] No personal information visible
- [ ] Recording tool configured and tested
- [ ] Mouse/cursor visible (if using highlighting)
- [ ] Notifications disabled
- [ ] Practice run completed

## 🎯 Quick Demo vs. Comprehensive Demo

### Quick Demo (30-60 seconds)
- Upload document
- Ask one question
- Show answer with sources
- Perfect for GIF in README

### Comprehensive Demo (2-3 minutes)
- Full feature showcase
- Multiple configurations
- Comparison view
- Better as MP4/YouTube
- Link from README

## 💡 Pro Tips

1. **Keep it smooth**: Practice 2-3 times before recording
2. **Go slow**: Move mouse deliberately, don't rush
3. **Highlight features**: Hover over important UI elements
4. **Show real value**: Use realistic documents and questions
5. **Mind the pace**: 2-3 seconds per screen transition
6. **Add pauses**: 1-2 seconds after important results appear
7. **Test compression**: Ensure text is readable after compression
8. **Mobile view**: Consider recording responsive design too

## 📊 Example Demo Structure

```
0:00 ━━━━━━━━━━━━━━━━━━━━━━━━━ 2:30

▶ Introduction              [0:00-0:05]
▶ Upload Documents          [0:05-0:25]
▶ Create Configuration      [0:25-0:55]
▶ Build Index               [0:55-1:10]
▶ Query & Results           [1:10-1:55]
▶ Compare Configurations    [1:55-2:25]
▶ Conclusion                [2:25-2:30]
```

## 🔗 Useful Resources

- **Free Music**: https://www.bensound.com/
- **Icon Library**: https://icons8.com/
- **Color Palettes**: https://coolors.co/
- **Screen Recording Guide**: https://www.techsmith.com/learn/
- **GIF Optimization**: https://gifcompressor.com/

---

Happy recording! 🎬 Your demo will help others understand the power of your RAG platform.
