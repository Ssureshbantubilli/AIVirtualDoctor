import React from 'react';
import { Heart, Stethoscope, Apple, Pill, MapPin, ArrowRight } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

export default function HomePage() {
  const navigate = useNavigate();

  const features = [
    {
      icon: Stethoscope,
      title: 'AI Doctor Consultation',
      description: 'Interactive chat with Dr. VirtualDoc for personalized medical guidance',
      color: 'blue',
      path: '/consultation'
    },
    {
      icon: Heart,
      title: 'Diabetes Care',
      description: 'Comprehensive diabetes assessment and management plan',
      color: 'red',
      path: '/diabetes'
    },
    {
      icon: Apple,
      title: 'Nutrition Advisory',
      description: 'Personalized Indian diet recommendations for your health',
      color: 'green',
      path: '/nutrition'
    },
    {
      icon: Pill,
      title: 'Prescription Analysis',
      description: 'AI-powered analysis of your medications and dosages',
      color: 'purple',
      path: '/prescription'
    },
    {
      icon: MapPin,
      title: 'Find Doctors',
      description: 'Discover best doctors near you by specialty',
      color: 'orange',
      path: '/doctors'
    },
  ];

  const colorMap = {
    blue: 'bg-blue-50 hover:bg-blue-100 border-blue-200 text-blue-600',
    red: 'bg-red-50 hover:bg-red-100 border-red-200 text-red-600',
    green: 'bg-green-50 hover:bg-green-100 border-green-200 text-green-600',
    purple: 'bg-purple-50 hover:bg-purple-100 border-purple-200 text-purple-600',
    orange: 'bg-orange-50 hover:bg-orange-100 border-orange-200 text-orange-600',
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Hero Section */}
      <div className="max-w-5xl mx-auto px-6 py-16">
        <div className="text-center mb-16">
          <div className="flex justify-center mb-6">
            <Heart className="w-16 h-16 text-red-500 animate-pulse" />
          </div>
          <h1 className="text-5xl font-bold text-gray-900 mb-4">
            Virtual Doctor
          </h1>
          <p className="text-xl text-gray-600 mb-2">
            Your AI-Powered Health Assistant
          </p>
          <p className="text-gray-500 max-w-2xl mx-auto">
            Specialized healthcare guidance for Indian patients. Get instant consultations, 
            diabetes care, nutrition advice, and doctor recommendations—all in one place.
          </p>
        </div>

        {/* Medical Disclaimer */}
        <div className="bg-yellow-50 border-2 border-yellow-300 rounded-lg p-6 mb-12 max-w-3xl mx-auto">
          <div className="flex gap-4">
            <div className="text-3xl">⚕️</div>
            <div>
              <h3 className="font-bold text-yellow-900 mb-2">Medical Disclaimer</h3>
              <p className="text-sm text-yellow-800">
                This AI Virtual Doctor is for INFORMATIONAL PURPOSES ONLY. It does NOT replace professional 
                medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for 
                medical decisions. In emergencies, call 108 (India) or visit your nearest hospital immediately.
              </p>
            </div>
          </div>
        </div>

        {/* Features Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-5 gap-6 mb-12">
          {features.map((feature, idx) => {
            const Icon = feature.icon;
            const colorClass = colorMap[feature.color];
            
            return (
              <button
                key={idx}
                onClick={() => navigate(feature.path)}
                className={`card-hover border ${colorClass} flex flex-col items-center text-center p-6 transition-all`}
              >
                <Icon className="w-10 h-10 mb-4" />
                <h3 className="font-semibold text-gray-900 mb-2">{feature.title}</h3>
                <p className="text-sm text-gray-600 mb-4 flex-grow">{feature.description}</p>
                <div className="flex items-center gap-1 text-sm font-medium">
                  Get Started <ArrowRight className="w-4 h-4" />
                </div>
              </button>
            );
          })}
        </div>

        {/* Stats */}
        <div className="grid md:grid-cols-3 gap-8 py-12">
          <div className="text-center">
            <div className="text-4xl font-bold text-blue-600 mb-2">10K+</div>
            <p className="text-gray-600">Consultations Completed</p>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-green-600 mb-2">95%</div>
            <p className="text-gray-600">User Satisfaction</p>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-red-600 mb-2">24/7</div>
            <p className="text-gray-600">Available Anytime</p>
          </div>
        </div>
      </div>

      {/* Footer */}
      <div className="bg-gray-900 text-gray-300 py-8 mt-16">
        <div className="max-w-5xl mx-auto px-6 text-center">
          <p className="text-sm">
            © 2026 Virtual Doctor. Not a substitute for professional medical advice.
          </p>
        </div>
      </div>
    </div>
  );
}
