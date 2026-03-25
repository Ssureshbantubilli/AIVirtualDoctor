import React, { useState } from 'react';
import { MapPin, Loader, Star } from 'lucide-react';
import { doctorService } from '../services/api';

export default function DoctorsPage() {
  const [formData, setFormData] = useState({
    city: '',
    specialty: 'Endocrinology',
  });
  const [loading, setLoading] = useState(false);
  const [doctors, setDoctors] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.city.trim()) {
      alert('Please enter a city');
      return;
    }
    setLoading(true);
    try {
      const response = await doctorService.findDoctors(formData.city, formData.specialty);
      setDoctors(response.data.doctors);
    } catch (error) {
      alert('Error finding doctors: ' + error.message);
    }
    setLoading(false);
  };

  return (
    <div className="max-w-4xl mx-auto py-12 px-6">
      <div className="card mb-8">
        <div className="flex items-center gap-3 mb-6">
          <MapPin className="w-8 h-8 text-red-600" />
          <h2 className="text-3xl font-bold text-gray-800">Find Best Doctors Near You</h2>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="grid md:grid-cols-2 gap-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">City</label>
              <input
                type="text"
                name="city"
                placeholder="Enter city name"
                value={formData.city}
                onChange={handleChange}
                className="input-field"
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Specialty</label>
              <select name="specialty" value={formData.specialty} onChange={handleChange} className="input-field">
                <option value="Endocrinology">Endocrinology (Diabetes)</option>
                <option value="General Medicine">General Medicine</option>
                <option value="Cardiology">Cardiology</option>
                <option value="Neurology">Neurology</option>
                <option value="Dermatology">Dermatology</option>
              </select>
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full btn-primary flex items-center justify-center gap-2"
          >
            {loading ? <Loader className="w-5 h-5 animate-spin" /> : 'Find Doctors'}
          </button>
        </form>
      </div>

      {doctors && (
        <div className="space-y-4">
          <h3 className="text-2xl font-bold text-gray-800 mb-6">Available Doctors in {formData.city}</h3>
          {Array.isArray(doctors) && doctors.length > 0 ? (
            doctors.map((doctor, idx) => (
              <div key={idx} className="card-hover">
                <div className="flex justify-between items-start">
                  <div className="flex-1">
                    <h4 className="text-lg font-semibold text-gray-800">Dr. {doctor.name || 'Doctor'}</h4>
                    <p className="text-sm text-gray-600">{doctor.specialty || formData.specialty}</p>
                    <p className="text-sm text-gray-600 mt-2">{doctor.clinic || 'Clinic Address'}</p>
                    {doctor.experience && <p className="text-xs text-gray-500 mt-1">Experience: {doctor.experience}</p>}
                  </div>
                  {doctor.rating && (
                    <div className="flex items-center gap-1">
                      <Star className="w-5 h-5 text-yellow-400 fill-yellow-400" />
                      <span className="font-semibold text-gray-800">{doctor.rating}</span>
                    </div>
                  )}
                </div>
                {doctor.phone && (
                  <p className="text-sm text-blue-600 mt-3 font-medium">📞 {doctor.phone}</p>
                )}
              </div>
            ))
          ) : (
            <div className="card bg-blue-50 border-l-4 border-blue-500">
              <p className="text-gray-700">No doctors found. Try searching in a different city or specialty.</p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
