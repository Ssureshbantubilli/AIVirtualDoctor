import React, { useState } from 'react';
import { Apple, Loader } from 'lucide-react';
import { nutritionService } from '../services/api';

export default function NutritionPage() {
  const [formData, setFormData] = useState({
    age: '',
    gender: '',
    dietary_preference: 'Mixed',
    weight_kg: '',
    height_cm: '',
    activity_level: 'Sedentary',
    region: 'North India',
    diabetes_type: 'Type 2',
    allergies: '',
  });
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.age) {
      alert('Please enter your age');
      return;
    }
    
    setLoading(true);
    try {
      const response = await nutritionService.getAdvice(formData);
      setResult(response.data.advice);
    } catch (error) {
      alert('Error getting nutrition advice: ' + error.message);
    }
    setLoading(false);
  };

  return (
    <div className="max-w-4xl mx-auto py-12 px-6">
      <div className="card mb-8">
        <div className="flex items-center gap-3 mb-6">
          <Apple className="w-8 h-8 text-green-600" />
          <h2 className="text-3xl font-bold text-gray-800">Nutrition Advisory (Indian Diet)</h2>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <h3 className="font-semibold text-blue-900 mb-4">Basic Information</h3>
            <div className="grid md:grid-cols-3 gap-4">
              <input
                type="number"
                name="age"
                placeholder="Age *"
                value={formData.age}
                onChange={handleChange}
                className="input-field"
                required
              />
              <select 
                name="gender" 
                value={formData.gender} 
                onChange={handleChange} 
                className="input-field"
              >
                <option value="">Select Gender</option>
                <option value="Male">Male</option>
                <option value="Female">Female</option>
                <option value="Other">Other</option>
              </select>
              <select 
                name="dietary_preference" 
                value={formData.dietary_preference} 
                onChange={handleChange} 
                className="input-field"
              >
                <option value="Vegetarian">Vegetarian</option>
                <option value="Non-Vegetarian">Non-Vegetarian</option>
                <option value="Vegan">Vegan</option>
                <option value="Mixed">Mixed</option>
              </select>
            </div>
          </div>

          <div className="bg-green-50 border border-green-200 rounded-lg p-4">
            <h3 className="font-semibold text-green-900 mb-4">Physical Metrics</h3>
            <div className="grid md:grid-cols-3 gap-4">
              <input
                type="number"
                name="weight_kg"
                placeholder="Weight (kg)"
                value={formData.weight_kg}
                onChange={handleChange}
                className="input-field"
              />
              <input
                type="number"
                name="height_cm"
                placeholder="Height (cm)"
                value={formData.height_cm}
                onChange={handleChange}
                className="input-field"
              />
              <select 
                name="activity_level" 
                value={formData.activity_level} 
                onChange={handleChange} 
                className="input-field"
              >
                <option value="Sedentary">Sedentary</option>
                <option value="Light">Light Activity</option>
                <option value="Moderate">Moderate Activity</option>
                <option value="Active">Active</option>
                <option value="Very Active">Very Active</option>
              </select>
            </div>
          </div>

          <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
            <h3 className="font-semibold text-yellow-900 mb-4">Medical Information</h3>
            <div className="grid md:grid-cols-2 gap-4">
              <select 
                name="region" 
                value={formData.region} 
                onChange={handleChange} 
                className="input-field"
              >
                <option value="North India">North India</option>
                <option value="South India">South India</option>
                <option value="East India">East India</option>
                <option value="West India">West India</option>
              </select>
              <select 
                name="diabetes_type" 
                value={formData.diabetes_type} 
                onChange={handleChange} 
                className="input-field"
              >
                <option value="Type 1">Type 1 Diabetes</option>
                <option value="Type 2">Type 2 Diabetes</option>
                <option value="Pre-diabetes">Pre-diabetes</option>
                <option value="Gestational">Gestational</option>
                <option value="None">No Diabetes</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Allergies & Intolerances</label>
            <textarea
              name="allergies"
              placeholder="e.g., Peanuts, Shellfish, Gluten (comma-separated)"
              value={formData.allergies}
              onChange={handleChange}
              className="input-field h-20"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full btn-primary flex items-center justify-center gap-2"
          >
            {loading ? <Loader className="w-5 h-5 animate-spin" /> : 'Generate Nutrition Plan'}
          </button>
        </form>
      </div>

      {result && (
        <div className="card bg-yellow-50 border-2 border-yellow-200">
          <h3 className="text-2xl font-bold text-yellow-900 mb-4">Your Personalized Nutrition Plan</h3>
          <div className="prose prose-sm max-w-none">
            <p className="whitespace-pre-wrap text-gray-800 text-sm leading-relaxed">{result}</p>
          </div>
        </div>
      )}
    </div>
  );
}
