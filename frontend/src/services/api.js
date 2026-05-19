import axios from 'axios';

const BASE_URL = 'http://127.0.0.1:5001';

export const getRecommendation = async (patientData) => {
  const res = await axios.post(`${BASE_URL}/recommend`, patientData);
  return res.data;
};

export const checkHealth = async () => {
  const res = await axios.get(`${BASE_URL}/health`);
  return res.data;
};