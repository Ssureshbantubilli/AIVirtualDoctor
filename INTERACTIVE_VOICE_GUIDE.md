# 🎤 Interactive Voice Consultation Setup Guide

## Overview
The Virtual Doctor now features **integrated voice consultation** directly within the AI Doctor Consultation module. Voice is no longer a separate page—it's seamlessly integrated with the ability to toggle voice features on/off.

---

## 🚀 Quick Start

### Step 1: Start a Consultation
1. Navigate to **Consultation** in the top navigation
2. Fill in your basic information:
   - Name (optional)
   - Age
   - Gender
   - City
3. You'll see two buttons:
   - **"Start Text Consultation"** - For text-only mode
   - **"Voice Setup"** - To configure voice features before starting

### Step 2: Configure Voice (Optional)
Click **"Voice Setup"** to enter the interactive voice configuration modal.

---

## 🎙️ Voice Setup Modal Features

### 1. **Language Selection** 🗣️
Choose your preferred consultation language:
- 🇬🇧 **English** - Default English medical terminology
- 🇮🇳 **हिंदी** - Hindi (supports Devanagari script)
- 🇹🇪 **తెలుగు** - Telugu (supports Telugu script)

**Features:**
- Language-specific doctor prompts
- Culturally appropriate medical advice
- Regional diet and health recommendations

### 2. **Microphone Test** 🎯
Before starting, test your microphone:

**How it works:**
1. Click **"Test Microphone (3 seconds)"**
2. You'll see a real-time visualization of audio levels
3. Speak naturally during the test
4. The app checks microphone access and functionality

**Visual Feedback:**
- Green bar shows microphone input level
- Grows as you speak louder
- Helps verify microphone is working

**Troubleshooting:**
- If "Microphone not available" shows:
  - Check browser permissions for microphone access
  - Allow access in browser settings
  - Try a different browser (Chrome, Firefox, Safari)
  - Ensure headset/mic is plugged in

### 3. **Voice Features** ⚙️
Toggle voice capabilities:

#### **Doctor's Voice Responses** 🔊
- When enabled: Doctor responds with both text AND audio
- Your browser uses text-to-speech (TTS) to read responses
- Supports all selected languages
- Click "Play Audio" button on any message to replay

**Benefits:**
- Hands-free consultation
- Better for accessibility
- Can multitask while listening

#### **Voice Input (Microphone)** 🎤
- When enabled: Record questions instead of typing
- Appears in chat as a microphone button
- Click to start recording, click again to stop
- Message sent automatically after recording
- Uses speech-to-text (STT) to transcribe your voice

**How to use:**
1. Enable "Voice Input" checkbox
2. In the chat, click microphone 🎤 button
3. Button turns red while recording
4. Speak your question clearly
5. Click again to send

---

## 💬 Interactive Consultation Modes

### Text Mode (Default)
```
📝 Type questions → Get text responses
Best for: Quiet environments, quick reference
```

### Voice Output Only
```
⌨️ Type questions → 🔊 Hear responses
Best for: Accessibility, learning by listening
```

### Text + Voice Output
```
⌨️ Type questions → 📝 Read + 🔊 Hear responses
Best for: Reinforced learning, multimedia experience
```

### Full Voice Mode
```
🎤 Speak questions → 📝 Read + 🔊 Hear responses
Best for: Hands-free consultation, convenience
```

---

## 🔊 Playing Audio Responses

Every doctor message includes a **"Play Audio"** button when voice is enabled:

1. **Click "Play Audio"** on any message
2. Browser text-to-speech reads the message
3. Supports language switching mid-conversation
4. Pause by clicking browser audio controls

**Supported Languages:**
- English (en-US)
- Hindi (hi-IN)
- Telugu (te-IN)

---

## 🎯 During Consultation

### Live Status Indicators
At the top of the chat, you'll see enabled features:
- 🔊 **Voice Enabled** - Doctor responds with audio
- 🎤 **Voice Input** - Microphone button active

### Switching Languages
1. Currently, language is selected before consultation starts
2. To change: Return to patient form and restart with new language
3. Future update: In-chat language switching

### Recording Messages
1. Click **microphone 🎤 button** in input area
2. Wait for permission prompt (first time)
3. Speak your question clearly
4. Click **microphone button again** or wait for auto-stop
5. Message auto-sends

### Replaying Responses
- Every doctor message has **"Play Audio"** button
- Re-click to hear the same message again
- Useful for accessibility, re-learning, or language practice

---

## ⚙️ Advanced Settings

### Microphone Permissions
**First-time Setup:**
1. Browser asks: "Allow <site> to access your microphone?"
2. Click **Allow**
3. Notification appears in browser if denied
4. To enable later: Browser settings → Privacy → Microphone

### Browser Support
| Browser | Voice Output | Voice Input | Status |
|---------|-------------|------------|--------|
| Chrome  | ✅          | ✅         | Full support |
| Firefox | ✅          | ✅         | Full support |
| Safari  | ✅ (limited)| ✅         | Partial |
| Edge    | ✅          | ✅         | Full support |

### Audio Quality Tips
- Use a headset for better input quality
- Speak clearly and naturally
- Minimize background noise for speech recognition
- Use in quiet environments for better transcription
- Test microphone before consultation

---

## 🛠️ Troubleshooting

### "Microphone not available"
**Solutions:**
1. Check browser permissions
2. Try Chrome or Firefox (best support)
3. Restart browser
4. Ensure hardware microphone works (test in system settings)

### Audio not playing
**Solutions:**
1. Check browser volume
2. Ensure speakers/headphones working
3. Try different browser
4. Disable ad blockers that might block audio

### Microphone test shows no audio level
**Solutions:**
1. Click Allow when browser asks for permission
2. Check microphone is properly connected
3. Test in system settings first
4. Try different microphone device

### Voice transcription not working
**Solutions:**
1. Speak clearly and pause between sentences
2. Use microphone close to mouth (2-3 inches)
3. Minimize background noise
4. Check internet connection (voice processing uses cloud API)

### Language switching issues
**Solutions:**
1. Complete current consultation first
2. Restart new consultation with desired language
3. System will switch language-specific doctor prompts

---

## 🔐 Privacy & Security

### What's recorded?
- Your voice input is sent to OpenAI's Whisper API for transcription
- Text responses only (no audio stored on our servers)
- All data encrypted in transit

### Your data:
- Session-based (cleared after consultation ends)
- Not stored permanently
- Not used for training
- Complies with HIPAA principles

### Disable voice features:
1. Don't enable voice options in setup
2. Use text mode only
3. Features are opt-in, never forced

---

## 📱 Mobile & Accessibility

### Mobile Devices
- **Voice output:** Works on all modern mobile browsers
- **Voice input:** May require microphone permission
- **Best experience:** Desktop/laptop with headset

### Accessibility Features
- Voice responses for screen reader users
- Large, touch-friendly buttons on mobile
- Text alternatives for all voice features
- Keyboard navigation supported

### Voice for Non-Native Speakers
- Can listen to pronunciation
- Pause and replay doctor responses
- Slower TTS speeds available (future update)
- Great for language learning

---

## 🎓 Best Practices

### Getting Good Results
1. **Before starting:**
   - Test your microphone
   - Choose appropriate language
   - Ensure good internet connection

2. **During consultation:**
   - Speak clearly and naturally
   - Complete one thought before stopping
   - Use proper medical terminology if comfortable
   - Can mix voice and text input

3. **After consultation:**
   - Session clears automatically
   - For new consultation, start fresh
   - Doctor won't remember previous session (privacy)

### Medical Advice
- ⚠️ This is for informational purposes only
- Always consult a qualified healthcare provider
- Not a replacement for professional medical advice
- Especially important for serious conditions

---

## 🔄 Feature Roadmap

### Coming Soon 🚀
- [ ] In-chat language switching
- [ ] Save consultation history
- [ ] Slower TTS speeds for clarity
- [ ] Speaker identification (male/female voices)
- [ ] Offline voice capabilities
- [ ] Voice waveform visualization
- [ ] Consultation export as PDF

### Feedback
Have suggestions? Found a bug?
- Report issues in app
- We're continuously improving voice experience
- Your feedback shapes future updates

---

## 📞 Support

### Microphone Issues?
1. Check browser permissions
2. Test in browser settings
3. Try incognito/private mode
4. Clear browser cache

### Can't hear audio?
1. Check volume levels
2. Test speakers/headphones
3. Disable browser mute
4. Check system audio settings

### General Questions?
- Review sections above
- Check browser console for errors
- Try different browser/device
- Contact support team

---

## 🎉 Enjoy Your Voice Consultation!

The integrated voice consultation brings VirtualDoc closer to a real medical consultation experience. Whether you choose text, voice, or both, we're here to support your health journey with AI-powered assistance.

**Remember:** Always seek professional medical care for serious health concerns. VirtualDoc is a supplementary health assistant. 🏥

**Last Updated:** February 2026
**Version:** 2.0 - Interactive Voice Integration
