import React from 'react';
import { Heart, Stethoscope, Apple, Pill, MapPin, Volume2 } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

export default function Navbar() {
  const navigate = useNavigate();

  return (
    <nav className="bg-gradient-to-r from-blue-600 to-blue-800 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
        <div className="flex items-center space-x-3 cursor-pointer" onClick={() => navigate('/')}>
          <Heart className="w-8 h-8 text-red-400" />
          <div>
            <h1 className="text-2xl font-bold">Virtual Doctor</h1>
            <p className="text-blue-200 text-xs">AI-Powered Health Assistant</p>
          </div>
        </div>

        <div className="flex items-center space-x-2 text-sm overflow-x-auto">
          <button onClick={() => navigate('/consultation')} className="hover:bg-blue-700 px-3 py-2 rounded flex items-center gap-1 whitespace-nowrap">
            <Stethoscope className="w-4 h-4" />
            Consultation
            <span className="ml-1 px-2 py-0.5 bg-green-500 text-white text-xs rounded-full font-semibold">Voice</span>
          </button>
          <button onClick={() => navigate('/diabetes')} className="hover:bg-blue-700 px-3 py-2 rounded flex items-center gap-1 whitespace-nowrap">
            <Heart className="w-4 h-4" />
            Diabetes
          </button>
          <button onClick={() => navigate('/nutrition')} className="hover:bg-blue-700 px-3 py-2 rounded flex items-center gap-1 whitespace-nowrap">
            <Apple className="w-4 h-4" />
            Nutrition
          </button>
          <button onClick={() => navigate('/prescription')} className="hover:bg-blue-700 px-3 py-2 rounded flex items-center gap-1 whitespace-nowrap">
            <Pill className="w-4 h-4" />
            Prescription
          </button>
          <button onClick={() => navigate('/doctors')} className="hover:bg-blue-700 px-3 py-2 rounded flex items-center gap-1 whitespace-nowrap">
            <MapPin className="w-4 h-4" />
            Doctors
          </button>
        </div>
      </div>
    </nav>
  );
}
