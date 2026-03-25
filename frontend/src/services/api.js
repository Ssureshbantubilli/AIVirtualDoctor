import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const consultationService = {
  startConsultation: (patientInfo, sessionId = 'default') =>
    apiClient.post('/consultation/start', { patient_info: patientInfo, session_id: sessionId }),
  
  sendMessage: (message, sessionId = 'default') =>
    apiClient.post('/consultation/chat', { message, session_id: sessionId }),
  
  getSummary: (sessionId = 'default') =>
    apiClient.get(`/consultation/summary?session_id=${sessionId}`),
};

export const diabetesService = {
  assessProfile: (profileData) =>
    apiClient.post('/diabetes/profile', profileData),
};

export const nutritionService = {
  getAdvice: (profileData) =>
    apiClient.post('/nutrition/advice', profileData),
};

export const prescriptionService = {
  analyze: (prescriptionText) =>
    apiClient.post('/prescription/analyze', { prescription_text: prescriptionText }),
};

export const doctorService = {
  findDoctors: (city, specialty) =>
    apiClient.post('/doctors/find', { city, specialty }),
};

export const healthService = {
  checkHealth: () =>
    apiClient.get('/health'),
};

export default apiClient;
