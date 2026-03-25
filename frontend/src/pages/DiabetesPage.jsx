import React, { useState } from 'react';
import { Heart, Loader, AlertCircle } from 'lucide-react';
import { diabetesService } from '../services/api';

export default function DiabetesPage() {
  const [formData, setFormData] = useState({
    name: '',
    age: '',
    gender: '',
    diabetes_type: 'Type 2',
    fasting_glucose: '',
    postprandial_glucose: '',
    hba1c: '',
    medications: '',
    comorbidities: '',
  });
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const response = await diabetesService.assessProfile(formData);
      setResult(response.data.assessment);
    } catch (error) {
      alert('Error assessing profile: ' + error.message);
    }
    setLoading(false);
  };

  return (
    <div className="max-w-4xl mx-auto py-12 px-6">
      <div className="card mb-8">
        <div className="flex items-center gap-3 mb-6">
          <Heart className="w-8 h-8 text-red-600" />
          <h2 className="text-3xl font-bold text-gray-800">Diabetes Care Assessment</h2>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="grid md:grid-cols-2 gap-6">
            <input
              type="text"
              name="name"
              placeholder="Full Name"
              value={formData.name}
              onChange={handleChange}
              className="input-field"
            />
            <input
              type="number"
              name="age"
              placeholder="Age"
              value={formData.age}
              onChange={handleChange}
              className="input-field"
            />
          </div>

          <div className="grid md:grid-cols-2 gap-6">
            <select name="gender" value={formData.gender} onChange={handleChange} className="input-field">
              <option value="">Select Gender</option>
              <option value="Male">Male</option>
              <option value="Female">Female</option>
              <option value="Other">Other</option>
            </select>
            <select name="diabetes_type" value={formData.diabetes_type} onChange={handleChange} className="input-field">
              <option value="Type 1">Type 1</option>
              <option value="Type 2">Type 2</option>
              <option value="Pre-diabetes">Pre-diabetes</option>
              <option value="Gestational">Gestational</option>
            </select>
          </div>

          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <h3 className="font-semibold text-blue-900 mb-4">Blood Sugar Metrics</h3>
            <div className="grid md:grid-cols-3 gap-4">
              <input
                type="number"
                name="fasting_glucose"
                placeholder="Fasting Glucose (mg/dL)"
                value={formData.fasting_glucose}
                onChange={handleChange}
                className="input-field"
              />
              <input
                type="number"
                name="postprandial_glucose"
                placeholder="Post-meal Glucose (mg/dL)"
                value={formData.postprandial_glucose}
                onChange={handleChange}
                className="input-field"
              />
              <input
                type="number"
                name="hba1c"
                placeholder="HbA1c (%)"
                value={formData.hba1c}
                onChange={handleChange}
                className="input-field"
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Current Medications</label>
            <textarea
              name="medications"
              placeholder="List medications (comma-separated)"
              value={formData.medications}
              onChange={handleChange}
              className="input-field h-24"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Comorbidities (if any)</label>
            <textarea
              name="comorbidities"
              placeholder="e.g., Hypertension, Obesity, Heart Disease"
              value={formData.comorbidities}
              onChange={handleChange}
              className="input-field h-24"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full btn-primary flex items-center justify-center gap-2"
          >
            {loading ? <Loader className="w-5 h-5 animate-spin" /> : 'Generate Assessment'}
          </button>
        </form>
      </div>

      {result && (
        <div className="card bg-green-50 border-2 border-green-200">
          <h3 className="text-2xl font-bold text-green-900 mb-4">Assessment Results</h3>
          <div className="prose prose-sm max-w-none">
            <p className="whitespace-pre-wrap text-gray-800">{result}</p>
          </div>
        </div>
      )}
    </div>
  );
}
