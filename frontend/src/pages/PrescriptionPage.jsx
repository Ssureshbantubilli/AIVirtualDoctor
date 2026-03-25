import React, { useState } from 'react';
import { Pill, Loader } from 'lucide-react';
import { prescriptionService } from '../services/api';

export default function PrescriptionPage() {
  const [prescriptionText, setPrescriptionText] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!prescriptionText.trim()) {
      alert('Please enter prescription text');
      return;
    }
    setLoading(true);
    try {
      const response = await prescriptionService.analyze(prescriptionText);
      setResult(response.data.analysis);
    } catch (error) {
      alert('Error analyzing prescription: ' + error.message);
    }
    setLoading(false);
  };

  return (
    <div className="max-w-4xl mx-auto py-12 px-6">
      <div className="card mb-8">
        <div className="flex items-center gap-3 mb-6">
          <Pill className="w-8 h-8 text-purple-600" />
          <h2 className="text-3xl font-bold text-gray-800">Prescription Analyzer</h2>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Enter Prescription or Medicine Details
            </label>
            <textarea
              value={prescriptionText}
              onChange={(e) => setPrescriptionText(e.target.value)}
              placeholder="Paste your prescription text, medicine list, or dosage details here..."
              className="input-field h-40"
            />
            <p className="text-xs text-gray-500 mt-2">
              You can include medicine names, dosages, frequency, and any other relevant details
            </p>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full btn-primary flex items-center justify-center gap-2"
          >
            {loading ? <Loader className="w-5 h-5 animate-spin" /> : 'Analyze Prescription'}
          </button>
        </form>
      </div>

      {result && (
        <div className="card bg-purple-50 border-2 border-purple-200">
          <h3 className="text-2xl font-bold text-purple-900 mb-4">Analysis Results</h3>
          <div className="bg-white rounded p-4 border border-purple-100">
            <p className="whitespace-pre-wrap text-gray-800 text-sm leading-relaxed">{result}</p>
          </div>
          <div className="mt-4 p-3 bg-yellow-50 border border-yellow-200 rounded">
            <p className="text-sm text-yellow-800">
              ⚠️ Always consult with a pharmacist or doctor before taking any medicines. This analysis is for informational purposes only.
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
