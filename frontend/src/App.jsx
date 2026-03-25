import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import HomePage from './pages/HomePage';
import ConsultationPage from './pages/ConsultationPage';
import VoiceConsultationPage from './pages/VoiceConsultationPage';
import DiabetesPage from './pages/DiabetesPage';
import NutritionPage from './pages/NutritionPage';
import PrescriptionPage from './pages/PrescriptionPage';
import DoctorsPage from './pages/DoctorsPage';
import './index.css';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <main className="pt-8">
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/consultation" element={<ConsultationPage />} />
            <Route path="/voice-consultation" element={<VoiceConsultationPage />} />
            <Route path="/diabetes" element={<DiabetesPage />} />
            <Route path="/nutrition" element={<NutritionPage />} />
            <Route path="/prescription" element={<PrescriptionPage />} />
            <Route path="/doctors" element={<DoctorsPage />} />
          </Routes>
        </main>
        <div className="pb-8"></div>
      </div>
    </Router>
  );
}

export default App;
