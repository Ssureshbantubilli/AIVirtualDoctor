import React, { useState, useRef, useEffect } from 'react';
import { Send, Mic, MicOff, Volume2, AlertCircle, Loader, Globe } from 'lucide-react';
import { consultationService } from '../services/api';

export default function VoiceConsultationPage() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [isRecording, setIsRecording] = useState(false);
  const [language, setLanguage] = useState('english');
  const [sessionId] = useState(`session-${Date.now()}`);
  const [showPatientForm, setShowPatientForm] = useState(true);
  const [patientInfo, setPatientInfo] = useState({});
  const [useVoice, setUseVoice] = useState(false);
  const messagesEndRef = useRef(null);
  const mediaRecorderRef = useRef(null);

  const languages = [
    { code: 'english', label: '🇬🇧 English' },
    { code: 'hindi', label: '🇮🇳 हिंदी (Hindi)' },
    { code: 'telugu', label: '🇹🇪 తెలుగు (Telugu)' },
  ];

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mediaRecorder = new MediaRecorder(stream);
      mediaRecorderRef.current = mediaRecorder;
      
      let chunks = [];
      mediaRecorder.ondataavailable = (e) => chunks.push(e.data);
      mediaRecorder.onstop = async () => {
        const audioBlob = new Blob(chunks, { type: 'audio/webm' });
        await sendVoiceMessage(audioBlob);
      };

      mediaRecorder.start();
      setIsRecording(true);
    } catch (error) {
      alert('Microphone access denied: ' + error.message);
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current) {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
    }
  };

  const sendVoiceMessage = async (audioBlob) => {
    setLoading(true);
    try {
      const reader = new FileReader();
      reader.onload = async () => {
        // Send audio to backend
        // For now, we'll just send a text message
        setLoading(false);
      };
      reader.readAsDataURL(audioBlob);
    } catch (error) {
      alert('Error sending voice message: ' + error.message);
      setLoading(false);
    }
  };

  const playAudio = (url) => {
    const audio = new Audio(url);
    audio.play();
  };

  const handleStartConsultation = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const response = await consultationService.startConsultation(patientInfo, sessionId);
      setMessages([{ role: 'doctor', content: response.data.message }]);
      setShowPatientForm(false);
      
      // Play voice if enabled
      if (useVoice && response.data.audio) {
        playAudio(response.data.audio);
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
    setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
    setLoading(true);

    try {
      const response = await consultationService.sendMessage(userMessage, sessionId);
      setMessages(prev => [...prev, { role: 'doctor', content: response.data.message }]);
      
      // Play voice response if enabled
      if (useVoice && response.data.audio) {
        playAudio(response.data.audio);
      }
    } catch (error) {
      alert('Error sending message: ' + error.message);
    }
    setLoading(false);
  };

  if (showPatientForm) {
    return (
      <div className="max-w-2xl mx-auto py-12 px-6">
        <div className="card">
          <div className="flex items-center gap-3 mb-6">
            <Volume2 className="w-8 h-8 text-blue-600" />
            <h2 className="text-3xl font-bold text-gray-800">Voice Consultation</h2>
          </div>

          {/* Language Selector */}
          <div className="mb-8 p-4 bg-blue-50 rounded-lg border border-blue-200">
            <label className="block text-sm font-semibold text-gray-700 mb-3">
              <Globe className="w-4 h-4 inline mr-2" />
              Select Consultation Language
            </label>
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

          {/* Voice Toggle */}
          <div className="mb-6 p-4 bg-purple-50 rounded-lg border border-purple-200 flex items-center justify-between">
            <div>
              <label className="text-sm font-semibold text-gray-700">
                <Mic className="w-4 h-4 inline mr-2" />
                Enable Voice Response
              </label>
              <p className="text-xs text-gray-600 mt-1">Doctor will respond using voice (text-to-speech)</p>
            </div>
            <input
              type="checkbox"
              checked={useVoice}
              onChange={(e) => setUseVoice(e.target.checked)}
              className="w-5 h-5 cursor-pointer"
            />
          </div>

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
                  This AI voice consultation is for informational purposes only and does not replace professional medical advice.
                </p>
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full btn-primary flex items-center justify-center gap-2"
              >
                {loading ? <Loader className="w-5 h-5 animate-spin" /> : 'Start Voice Consultation'}
              </button>
            </div>
          </form>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto h-[calc(100vh-120px)] flex flex-col bg-white rounded-lg shadow-lg overflow-hidden">
      {/* Header with Language Selector */}
      <div className="bg-gradient-to-r from-blue-600 to-blue-800 text-white p-4 flex justify-between items-center">
        <div>
          <h2 className="font-bold">Dr. VirtualDoc - Voice Consultation</h2>
          <p className="text-sm text-blue-100">Language: {languages.find(l => l.code === language)?.label}</p>
        </div>
        <div className="flex gap-2">
          {languages.map((lang) => (
            <button
              key={lang.code}
              onClick={() => setLanguage(lang.code)}
              className={`px-3 py-1 rounded text-sm font-medium transition-all ${
                language === lang.code
                  ? 'bg-white text-blue-600'
                  : 'bg-blue-700 text-white hover:bg-blue-600'
              }`}
            >
              {lang.label.split(' ')[0]}
            </button>
          ))}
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
              {msg.role === 'doctor' && useVoice && (
                <button
                  onClick={() => playAudio(`data:audio/mp3;base64,...`)}
                  className="text-xs flex items-center gap-1 mt-1 hover:underline"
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
