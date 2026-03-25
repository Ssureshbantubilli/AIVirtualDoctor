# 🎨 Voice Consultation UI Visual Guide

## Screen 1: Consultation Landing Page

```
┌──────────────────────────────────────────┐
│  🩺 Virtual Doctor                       │
│  AI-Powered Health Assistant             │
├──────────────────────────────────────────┤
│                                          │
│  📋 AI Doctor Consultation               │
│                                          │
│  [Patient Info Form]                     │
│  ┌────────────────────────────────────┐  │
│  │ Your Name (Optional):              │  │
│  │ ________________________            │  │
│  │                                    │  │
│  │ Age: _____ Gender: [Male ▼]       │  │
│  │                                    │  │
│  │ City: ____________________         │  │
│  │                                    │  │
│  │ ⚠️  This AI consultation is for    │  │
│  │    informational purposes only     │  │
│  │                                    │  │
│  │ [Start Text Consultation]          │  │
│  │ [🎤 Voice Setup]                   │  │
│  └────────────────────────────────────┘  │
│                                          │
└──────────────────────────────────────────┘

Button States:
- "Start Text Consultation" → Solid Blue
- "Voice Setup" → Outlined/Secondary
```

---

## Screen 2: Voice Setup Modal

```
┌──────────────────────────────────────────┐
│  🎤 Voice Setup                      [×] │
├──────────────────────────────────────────┤
│                                          │
│  🗣️ Select Consultation Language:       │
│  ┌──────────────┬──────────────┬────────┐│
│  │  🇬🇧 English  │  🇮🇳 हिंदी   │ 🇹🇪 తెలుగువ  ││
│  └──────────────┴──────────────┴────────┘│
│                                          │
│  🎯 Test Microphone:                    │
│  ┌────────────────────────────────────┐ │
│  │ [🎤 Test Microphone (3 seconds)]   │ │
│  │                                    │ │
│  │ Audio Level:                       │ │
│  │ ▓▓▓░░░░░░░░░░░░░░░░░ 30%          │ │
│  └────────────────────────────────────┘ │
│                                          │
│  ⚙️  Voice Features:                    │
│  ┌────────────────────────────────────┐ │
│  │ ☑ Doctor's Voice Responses         │ │
│  │   Doctor will respond using        │ │
│  │   text-to-speech                   │ │
│  │                                    │ │
│  │ ☑ Voice Input (Microphone)         │ │
│  │   Record your messages using       │ │
│  │   microphone                       │ │
│  └────────────────────────────────────┘ │
│                                          │
│  ℹ️ Voice features enhanced with AI.   │
│     Language: 🇬🇧 English               │
│                                          │
│  [Start Consultation with Voice]         │
│                                          │
└──────────────────────────────────────────┘

Color Scheme:
- Language Section: Blue Background
- Microphone Section: Purple Background  
- Features Section: Green Background
- Info Section: Yellow Background
```

---

## Screen 3: Chat Interface with Voice

```
┌──────────────────────────────────────────┐
│ 🩺 Dr. VirtualDoc                        │
│ AI Health Assistant                      │
│ [🔊 Voice Enabled] [🎤 Voice Input]      │
├──────────────────────────────────────────┤
│                                          │
│  Your message text is here         →    │
│  (right aligned, blue bubble)           │
│                                          │
│  ← Doctor's response message           │
│    This is what the doctor says...    │
│    [🔊 Play Audio]                    │
│    (left aligned, gray bubble)         │
│                                          │
│  Another question from you →           │
│  (right aligned, blue bubble)          │
│                                          │
│  ← Doctor's AI response message        │
│    More medical advice here...         │
│    [🔊 Play Audio]                    │
│    (left aligned, gray bubble)         │
│                                          │
│  ⏳ Doctor is typing...                 │
│  (Loader animation)                     │
│                                          │
├──────────────────────────────────────────┤
│ [Text Input Field]              [➤]     │
│ Type your message or use voice...       │
│                            [🎤 Recording]│
│                                          │
└──────────────────────────────────────────┘

States:
- Status Bar: Shows enabled features
- Message Bubbles: Right (you) / Left (doctor)
- Recording Button: Gray normal, Red recording
- Play Button: Always available when voice on
```

---

## Screen 4: Recording a Voice Message

### Before Recording
```
┌────────────────────────────────────┐
│ Text Input Field      [➤]          │
│                              🎤    │  ← Gray button
│                                    │
└────────────────────────────────────┘
```

### During Recording
```
┌────────────────────────────────────┐
│ Text Input Field      [➤]          │
│ 🎤 Recording...              🎤    │  ← Red button
│ ▓▓▓░░░░░░░ Audio Level        │
│                                    │
└────────────────────────────────────┘
```

### After Recording
```
┌────────────────────────────────────┐
│ Text Input Field      [➤]          │
│ 🎙️ Voice message recorded...  🎤   │  ← Gray button
│                                    │
└────────────────────────────────────┘
↓ Message auto-sends ↓
Your message appears in chat (blue bubble)
Doctor responds with text + audio
```

---

## Screen 5: Message with Audio Playback

```
Doctor's Message:
┌──────────────────────────────────────┐
│ ← Doctor's Response:                 │
│                                      │
│ "Based on your symptoms, I          │
│  recommend taking vitamin C         │
│  and staying hydrated. If           │
│  symptoms persist for more          │
│  than 3 days, please consult        │
│  a healthcare professional."        │
│                                      │
│ [🔊 Play Audio]  (clickable button)  │
│                                      │
└──────────────────────────────────────┘

Audio Playing:
┌──────────────────────────────────────┐
│ ← Doctor's Response:                 │
│                                      │
│ "Based on your symptoms..."          │
│                                      │
│ 🔊 Playing... [■■■■■░░░░░░]  1:45  │
│                                      │
│ [⏹ Stop] [▶ Replay]                 │
│                                      │
└──────────────────────────────────────┘
```

---

## Screen 6: Mobile Version

### Consultation Page (Mobile)
```
┌──────────────────────┐
│ 🩺 Virtual Doctor    │
│ (smaller header)     │
├──────────────────────┤
│                      │
│ 📋 AI Doctor         │
│    Consultation      │
│                      │
│ ┌────────────────┐   │
│ │ Name (optional)│   │
│ ├────────────────┤   │
│ │ Age: ___       │   │
│ ├────────────────┤   │
│ │ Gender: [▼]    │   │
│ ├────────────────┤   │
│ │ City:____      │   │
│ └────────────────┘   │
│                      │
│ [Start Text]         │
│ [Voice Setup]        │
│                      │
└──────────────────────┘
```

### Voice Setup Modal (Mobile)
```
┌──────────────────────┐
│ 🎤 Setup        [×]  │
├──────────────────────┤
│                      │
│ 🗣️ Language:        │
│ [English]            │
│ [Hindi]              │
│ [Telugu]             │
│ (Stacked vertically) │
│                      │
│ 🎯 Test Mic:        │
│ [Test Microphone]    │
│ ▓▓▓░░░░░░░          │
│                      │
│ ⚙️ Features:         │
│ ☑ Voice Output      │
│ ☑ Voice Input       │
│                      │
│ [Start with Voice]   │
│                      │
└──────────────────────┘
```

### Chat Interface (Mobile)
```
┌──────────────────────┐
│ 🩺 Dr.VirtualDoc     │
│ 🔊 Voice Enabled     │
│ 🎤 Voice Input       │
├──────────────────────┤
│                      │
│  Your message   →    │
│                      │
│  ← Doctor says...    │
│    [Play Audio]      │
│                      │
│  Another question→   │
│                      │
│  ← More help...      │
│    [Play Audio]      │
│                      │
├──────────────────────┤
│ [Input]          [➤] │
│              [🎤]    │
│                      │
└──────────────────────┘
```

---

## 🎨 Color Palette

### Primary Colors
```
Blue:     #2563EB (buttons, active states)
Dark Blue: #1F2937 (text, dark backgrounds)
Gray:     #6B7280 (secondary text, borders)
```

### Feature Colors
```
Language Section:    #EFF6FF (light blue bg)
                     #3B82F6 (blue border)
                     
Microphone Section:  #F3E8FF (light purple bg)
                     #A855F7 (purple border)
                     
Features Section:    #F0FDF4 (light green bg)
                     #22C55E (green border)
                     
Info Section:        #FEFCE8 (light yellow bg)
                     #EAB308 (yellow border)
```

### Interaction States
```
Normal:    #2563EB (blue button)
Hover:     #1D4ED8 (darker blue)
Active:    #1E40AF (darkest blue)
Disabled:  #D1D5DB (gray)
Recording: #EF4444 (red)
Success:   #22C55E (green)
```

---

## Icons Used

```
Navigation:
- 🩺 Stethoscope (Lucide React)
- ❤️ Heart
- 🍎 Apple
- 💊 Pill
- 📍 MapPin
- Volume2 (speaker icon)

Voice Modal:
- 🎤 Microphone
- 🔊 Volume
- 🌍 Globe
- ⚙️ Settings
- [×] Close button

Chat:
- ➤ Send arrow
- 🎤 Microphone for recording
- ⏳ Loading spinner
- 💬 Chat bubble

Status:
- ✅ Check (enabled)
- ⚠️ Warning
- ℹ️ Info icon
```

---

## Font Styling

```
Heading:    Bold, 28-32px, Dark Blue
Subheading: Semibold, 18-20px, Dark Blue
Body:       Regular, 14-16px, Gray
Label:      Semibold, 12-14px, Dark Blue
Button:     Semibold, 16px, White on colored bg
Input:      Regular, 14px, Dark text
```

---

## Interactive Elements

### Buttons

**Primary Button**
```
Background: #2563EB
Text: White
Hover: #1D4ED8
Padding: 12px 24px
Border Radius: 8px
Font: Semibold 16px
```

**Secondary Button**
```
Background: #E5E7EB
Text: #374151
Hover: #D1D5DB
Padding: 12px 24px
Border Radius: 8px
Font: Semibold 16px
```

**Danger/Recording Button**
```
Background: #EF4444
Text: White
Hover: #DC2626
Padding: 12px 16px
Border Radius: 8px
Font: Semibold 14px
```

### Input Fields

**Text Input**
```
Background: White
Border: 1px #D1D5DB
Focus Border: 2px #2563EB
Border Radius: 8px
Padding: 12px 16px
Font: 14px
```

### Cards

**Modal Card**
```
Background: White
Shadow: Medium
Border: 1px #E5E7EB
Border Radius: 12px
Padding: 24px
Max Width: 600px
```

**Message Bubble (User)**
```
Background: #2563EB
Text: White
Border Radius: 16px
Padding: 12px 16px
Align: Right
```

**Message Bubble (Doctor)**
```
Background: #F3F4F6
Text: #1F2937
Border Radius: 16px
Padding: 12px 16px
Align: Left
```

---

## Animations

### Microphone Test
```
Green Bar Animation:
- Height increases with audio level
- Smooth transition: 100ms
- Scales 0-100% based on frequency data
- Repeats every frame (60fps)
```

### Recording Button
```
Recording Pulse:
- Changes color: Gray → Red
- Text changes: "🎤" → "🔊 Recording"
- Subtle pulse effect
- On click, reverses
```

### Message Appearance
```
Chat Messages:
- Fade in: 200ms
- Slide from edge: 200ms
- May have bounce effect
```

### Loading State
```
Spinner Animation:
- 360° rotation
- Duration: 1000ms
- Continuous loop
- Located in message area
```

---

## Accessibility Features

### Visual
```
- Large text (14px minimum)
- High contrast (WCAG AA)
- Color + icons (not color alone)
- Clear focus indicators
- Error messages in color + text
```

### Interactive
```
- Touch targets: 44x44px minimum
- Keyboard navigation: Tab, Enter, Arrow keys
- Focus visible: Blue outline
- Labels on all inputs
- Descriptive button text
```

### Screen Reader
```
- ARIA labels on buttons
- Form labels associated
- Error messages announced
- Status updates announced
- Icon descriptions provided
```

---

## Breakpoints

### Desktop
```
Width: ≥1024px
Max Width: 1200px
Column Layout: Multi-column with spacing
Sidebar: Optional side navigation
```

### Tablet
```
Width: 768px - 1023px
Max Width: 100%
Column Layout: 1-2 columns
Stack: Appropriate stacking
```

### Mobile
```
Width: <768px
Max Width: 100% (with padding)
Column Layout: Single column
Stack: All stacked vertically
Touch: Large buttons, spacing
```

---

## Component Hierarchy

```
App
├── Navbar
│   └── Navigation Links
├── Main
│   ├── ConsultationPage (conditional render)
│   │   ├── PatientForm
│   │   ├── VoiceSetupModal (conditional)
│   │   │   ├── LanguageSelector
│   │   │   ├── MicrophoneTest
│   │   │   └── FeatureToggles
│   │   └── ChatInterface
│   │       ├── MessageList
│   │       │   ├── UserMessage
│   │       │   └── DoctorMessage
│   │       │       └── PlayAudioButton
│   │       └── InputArea
│   │           ├── TextInput
│   │           └── VoiceRecordButton
│   ├── DiabetesPage
│   ├── NutritionPage
│   ├── PrescriptionPage
│   └── DoctorsPage
└── Footer (optional)
```

---

## State Flow Diagram

```
Initial State:
showPatientForm: true
showVoiceSetup: false
voiceEnabled: false
useVoiceInput: false

↓ User clicks "Voice Setup"
showVoiceSetup: true

↓ User enables features & clicks start
showPatientForm: false
showVoiceSetup: false  
voiceEnabled: true        (if checked)
useVoiceInput: true       (if checked)
messages: [initialMessage]

↓ User types/speaks message
input: "new message"

↓ User clicks send
messages: [..., userMsg, doctorResponse]
input: ""
loading: false
```

---

## User Journey Map

```
1. LANDING
   Homepage → Click "Consultation"
   
2. PATIENT INFO
   Fill Name, Age, Gender, City
   
3. VOICE DECISION
   Choice: "Text Only" OR "Voice Setup"
   
4A. TEXT PATH
   → Click "Start Text"
   → Begin Text Chat
   
4B. VOICE PATH
   → Click "Voice Setup"
   → Select Language
   → Test Microphone
   → Enable Features
   → Start Consultation
   
5. CONSULTATION
   → Ask Questions (text or voice)
   → Receive Responses
   → Listen (if voice enabled)
   → Multiple Q&A
   
6. END
   → Session ends
   → Data cleared
   → Start new consultation
```

---

## Performance Optimization

```
Component Rendering:
- Modal only renders when needed
- Messages virtualized if >50
- Lazy load audio playback
- Debounce input onChange

Styling:
- CSS-in-JS (Tailwind)
- No inline styles
- Media queries for responsive
- GPU accelerated transforms

Assets:
- Icons: SVG (lightweight)
- No large images
- Minimal dependencies
- Gzip compression
```

---

This visual guide shows the complete user interface flow, color schemes, component hierarchy, and interactive states for the interactive voice consultation feature.

**All styles are mockups based on Tailwind CSS and React component patterns.**
