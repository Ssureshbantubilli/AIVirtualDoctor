import React, { useState, useRef, useEffect } from 'react';
import { Send, Mic, MicOff, Volume2, AlertCircle, Loader, Globe, Settings, X } from 'lucide-react';
import { consultationService } from '../services/api';

export default function ConsultationPage() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [isRecording, setIsRecording] = useState(false);
  const [sessionId] = useState(`session-${Date.now()}`);
  const [showPatientForm, setShowPatientForm] = useState(true);
  const [patientInfo, setPatientInfo] = useState({});
  const [showVoiceSetup, setShowVoiceSetup] = useState(false);
  const [voiceEnabled, setVoiceEnabled] = useState(false);
  const [useVoiceInput, setUseVoiceInput] = useState(false);
  const [microphoneAvailable, setMicrophoneAvailable] = useState(true);
  const [language, setLanguage] = useState('english');
  const [microphoneTesting, setMicrophoneTesting] = useState(false);
  const messagesEndRef = useRef(null);
  const mediaRecorderRef = useRef(null);
  const audioContextRef = useRef(null);
  const analyserRef = useRef(null);
  const micVisualizerRef = useRef(null);

  const languages = [
    { code: 'english', label: '🇬🇧 English' },
    { code: 'hindi', label: '🇮🇳 हिंदी' },
    { code: 'telugu', label: '🇹🇪 తెలుగు' },
  ];

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Check microphone availability
  useEffect(() => {
    const checkMicrophone = async () => {
      try {
        if (navigator.mediaDevices && navigator.mediaDevices.enumerateDevices) {
          const devices = await navigator.mediaDevices.enumerateDevices();
          const hasMic = devices.some((device) => device.kind === 'audioinput');
          setMicrophoneAvailable(hasMic);
        } else {
          setMicrophoneAvailable(false);
        }
      } catch (error) {
        // If enumeration fails, assume microphone might be available
        setMicrophoneAvailable(true);
      }
    };
    checkMicrophone();
  }, []);

  const testMicrophone = async () => {
    setMicrophoneTesting(true);
    let animationId = null;
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      
      // Setup audio visualizer
      const audioContext = new (window.AudioContext || window.webkitAudioContext)();
      const analyser = audioContext.createAnalyser();
      const microphone = audioContext.createMediaStreamSource(stream);
      microphone.connect(analyser);

      // Visualize audio
      const visualize = () => {
        const dataArray = new Uint8Array(analyser.frequencyBinCount);
        analyser.getByteFrequencyData(dataArray);
        const average = dataArray.reduce((a, b) => a + b) / dataArray.length;
        
        if (micVisualizerRef.current) {
          micVisualizerRef.current.style.width = `${Math.min(average / 2, 100)}%`;
        }
        animationId = requestAnimationFrame(visualize);
      };
      visualize();

      // Stop after 3 seconds
      setTimeout(() => {
        if (animationId) cancelAnimationFrame(animationId);
        stream.getTracks().forEach((track) => track.stop());
        audioContext.close();
        setMicrophoneTesting(false);
      }, 3000);
    } catch (error) {
      if (animationId) cancelAnimationFrame(animationId);
      setMicrophoneAvailable(false);
      setMicrophoneTesting(false);
    }
  };

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mediaRecorder = new MediaRecorder(stream);
      mediaRecorderRef.current = mediaRecorder;

      let chunks = [];
      mediaRecorder.ondataavailable = (e) => chunks.push(e.data);
      mediaRecorder.onstop = async () => {
        const audioBlob = new Blob(chunks, { type: 'audio/webm' });
        // For now, convert to text placeholder
        setInput('🎤 Voice message recorded (processing...)');
        // In production, send to Whisper API
      };

      mediaRecorder.start();
      setIsRecording(true);
    } catch (error) {
      alert('Microphone access denied: ' + error.message);
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
    }
  };

  const playAudio = (text) => {
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = language === 'hindi' ? 'hi-IN' : language === 'telugu' ? 'te-IN' : 'en-US';
    speechSynthesis.speak(utterance);
  };

  const handleStartConsultation = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const response = await consultationService.startConsultation(patientInfo, sessionId);
      setMessages([{ role: 'doctor', content: response.data.message }]);
      setShowPatientForm(false);

      // Play audio if voice enabled
      if (voiceEnabled) {
        setTimeout(() => playAudio(response.data.message), 500);
      }
    } catch (error) {
      alert('Error starting consultation: ' + error.message);
    }
    setLoading(false);
  };

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = input;
    setInput('');
    setMessages((prev) => [...prev, { role: 'user', content: userMessage }]);
    setLoading(true);

    try {
      const response = await consultationService.sendMessage(userMessage, sessionId);
      setMessages((prev) => [...prev, { role: 'doctor', content: response.data.message }]);

      // Play audio if voice enabled
      if (voiceEnabled) {
        setTimeout(() => playAudio(response.data.message), 500);
      }
    } catch (error) {
      alert('Error sending message: ' + error.message);
    }
    setLoading(false);
  };

  // Voice Setup Modal
  if (showPatientForm && showVoiceSetup) {
    return (
      <div className="max-w-2xl mx-auto py-12 px-6">
        <div className="card">
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center gap-3">
              <Volume2 className="w-8 h-8 text-blue-600" />
              <h2 className="text-2xl font-bold text-gray-800">Voice Setup</h2>
            </div>
            <button
              onClick={() => setShowVoiceSetup(false)}
              className="p-2 hover:bg-gray-200 rounded-lg"
            >
              <X className="w-6 h-6" />
            </button>
          </div>

          <div className="space-y-6">
            {/* Language Selection */}
            <div className="p-4 bg-blue-50 rounded-lg border border-blue-200">
              <h3 className="font-semibold text-blue-900 mb-4 flex items-center gap-2">
                <Globe className="w-5 h-5" />
                Select Consultation Language
              </h3>
              <div className="grid grid-cols-3 gap-3">
                {languages.map((lang) => (
                  <button
                    key={lang.code}
                    onClick={() => setLanguage(lang.code)}
                    className={`p-3 rounded-lg font-medium transition-all ${
                      language === lang.code
                        ? 'bg-blue-600 text-white'
                        : 'bg-white text-gray-700 border border-gray-300 hover:border-blue-400'
                    }`}
                  >
                    {lang.label}
                  </button>
                ))}
              </div>
            </div>

            {/* Microphone Test */}
            <div className="p-4 bg-purple-50 rounded-lg border border-purple-200">
              <h3 className="font-semibold text-purple-900 mb-4 flex items-center gap-2">
                <Mic className="w-5 h-5" />
                Test Microphone
              </h3>
              {!microphoneAvailable ? (
                <p className="text-sm text-purple-700">
                  ⚠️ Microphone not available or access denied
                </p>
              ) : (
                <div className="space-y-3">
                  <button
                    onClick={testMicrophone}
                    disabled={microphoneTesting}
                    className="w-full px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 disabled:opacity-50 font-medium flex items-center justify-center gap-2"
                  >
                    {microphoneTesting ? (
                      <>
                        <Loader className="w-4 h-4 animate-spin" />
                        Testing...
                      </>
                    ) : (
                      <>
                        <Mic className="w-4 h-4" />
                        Test Microphone (3 seconds)
                      </>
                    )}
                  </button>
                  {microphoneTesting && (
                    <div className="w-full h-2 bg-gray-200 rounded-full overflow-hidden">
                      <div
                        ref={micVisualizerRef}
                        className="h-full bg-green-500 transition-all"
                        style={{ width: '0%' }}
                      />
                    </div>
                  )}
                </div>
              )}
            </div>

            {/* Voice Features */}
            <div className="p-4 bg-green-50 rounded-lg border border-green-200 space-y-3">
              <h3 className="font-semibold text-green-900 mb-3 flex items-center gap-2">
                <Settings className="w-5 h-5" />
                Voice Features
              </h3>
              
              <label className="flex items-center gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  checked={voiceEnabled}
                  onChange={(e) => setVoiceEnabled(e.target.checked)}
                  className="w-5 h-5"
                />
                <div>
                  <p className="font-medium text-gray-700">Doctor's Voice Responses</p>
                  <p className="text-sm text-gray-600">Doctor will respond using text-to-speech</p>
                </div>
              </label>

              <label className="flex items-center gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  checked={useVoiceInput}
                  onChange={(e) => setUseVoiceInput(e.target.checked)}
                  disabled={!microphoneAvailable}
                  className="w-5 h-5 disabled:opacity-50"
                />
                <div>
                  <p className="font-medium text-gray-700">Voice Input (Microphone)</p>
                  <p className="text-sm text-gray-600">Record your messages using microphone</p>
                </div>
              </label>
            </div>

            {/* Info Box */}
            <div className="p-4 bg-yellow-50 border border-yellow-200 rounded-lg flex gap-3">
              <AlertCircle className="w-5 h-5 text-yellow-600 flex-shrink-0 mt-0.5" />
              <p className="text-sm text-yellow-800">
                Voice features enhanced with AI. Language: <strong>{languages.find(l => l.code === language)?.label}</strong>
              </p>
            </div>

            <button
              onClick={() => setShowVoiceSetup(false)}
              className="w-full btn-primary"
            >
              Start Consultation with Voice
            </button>
          </div>
        </div>
      </div>
    );
  }

  // Patient Form
  if (showPatientForm) {
    return (
      <div className="max-w-2xl mx-auto py-12 px-6">
        <div className="card">
          <h2 className="text-3xl font-bold text-gray-800 mb-8">AI Doctor Consultation</h2>
          <form onSubmit={handleStartConsultation}>
            <div className="space-y-6">
              <div className="grid md:grid-cols-2 gap-6">
                <input
                  type="text"
                  placeholder="Your Name (Optional)"
                  className="input-field"
                  onChange={(e) => setPatientInfo({...patientInfo, name: e.target.value})}
                />
                <input
                  type="number"
                  placeholder="Age"
                  className="input-field"
                  onChange={(e) => setPatientInfo({...patientInfo, age: e.target.value})}
                />
              </div>

              <div className="grid md:grid-cols-2 gap-6">
                <select
                  className="input-field"
                  onChange={(e) => setPatientInfo({...patientInfo, gender: e.target.value})}
                >
                  <option value="">Select Gender</option>
                  <option value="Male">Male</option>
                  <option value="Female">Female</option>
                  <option value="Other">Other</option>
                </select>
                <input
                  type="text"
                  placeholder="City"
                  className="input-field"
                  onChange={(e) => setPatientInfo({...patientInfo, city: e.target.value})}
                />
              </div>

              <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 flex gap-3">
                <AlertCircle className="w-5 h-5 text-blue-600 flex-shrink-0 mt-0.5" />
                <p className="text-sm text-blue-800">
                  This AI consultation is for informational purposes only and does not replace professional medical advice.
                </p>
              </div>

              <div className="flex gap-3">
                <button
                  type="submit"
                  className="flex-1 btn-primary flex items-center justify-center gap-2"
                >
                  {loading ? <Loader className="w-5 h-5 animate-spin" /> : 'Start Text Consultation'}
                </button>
                <button
                  type="button"
                  onClick={() => setShowVoiceSetup(true)}
                  className="flex-1 btn-secondary flex items-center justify-center gap-2"
                >
                  <Volume2 className="w-5 h-5" />
                  Voice Setup
                </button>
              </div>
            </div>
          </form>
        </div>
      </div>
    );
  }

  // Consultation Chat
  return (
    <div className="max-w-4xl mx-auto h-[calc(100vh-120px)] flex flex-col bg-white rounded-lg shadow-lg overflow-hidden">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-600 to-blue-800 text-white p-4 flex justify-between items-center">
        <div>
          <h2 className="font-bold text-lg">Dr. VirtualDoc</h2>
          <p className="text-sm text-blue-100">AI Health Assistant</p>
        </div>
        <div className="flex items-center gap-3">
          {voiceEnabled && (
            <div className="flex items-center gap-2 px-3 py-1 bg-blue-700 rounded-full text-sm">
              <Volume2 className="w-4 h-4" />
              Voice Enabled
            </div>
          )}
          {useVoiceInput && (
            <div className="flex items-center gap-2 px-3 py-1 bg-purple-700 rounded-full text-sm">
              <Mic className="w-4 h-4" />
              Voice Input
            </div>
          )}
        </div>
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto p-6 space-y-4">
        {messages.map((msg, idx) => (
          <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div
              className={`max-w-xs lg:max-w-md xl:max-w-lg px-4 py-3 rounded-lg ${
                msg.role === 'user'
                  ? 'bg-blue-600 text-white rounded-br-none'
                  : 'bg-gray-100 text-gray-800 rounded-bl-none'
              }`}
            >
              <p className="text-sm whitespace-pre-wrap mb-2">{msg.content}</p>
              {msg.role === 'doctor' && voiceEnabled && (
                <button
                  onClick={() => playAudio(msg.content)}
                  className="text-xs flex items-center gap-1 mt-1 hover:underline opacity-75 hover:opacity-100"
                >
                  <Volume2 className="w-3 h-3" />
                  Play Audio
                </button>
              )}
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex justify-start">
            <div className="bg-gray-100 px-4 py-3 rounded-lg rounded-bl-none">
              <Loader className="w-5 h-5 animate-spin text-gray-600" />
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="border-t border-gray-200 p-4 bg-gray-50">
        <form onSubmit={handleSendMessage} className="flex gap-3">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type your message or use voice..."
            disabled={loading}
            className="flex-1 input-field"
          />

          {/* Voice Input Button */}
          {useVoiceInput && (
            <button
              type="button"
              onClick={isRecording ? stopRecording : startRecording}
              disabled={loading}
              className={`flex items-center gap-2 px-4 py-2 rounded-lg font-medium transition-all ${
                isRecording
                  ? 'bg-red-600 text-white hover:bg-red-700'
                  : 'bg-purple-600 text-white hover:bg-purple-700'
              }`}
            >
              {isRecording ? <MicOff className="w-5 h-5" /> : <Mic className="w-5 h-5" />}
            </button>
          )}

          {/* Send Button */}
          <button
            type="submit"
            disabled={loading}
            className="btn-primary flex items-center gap-2 disabled:opacity-50"
          >
            <Send className="w-5 h-5" />
          </button>
        </form>
      </div>
    </div>
  );
}
