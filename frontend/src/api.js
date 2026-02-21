import axios from 'axios';

export const uploadTicketsCSV = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  const response = await axios.post('http://localhost:8000/upload-csv/', formData);
  return response.data;
};