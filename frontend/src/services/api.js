import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Documents
export const uploadDocument = async (file) => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await axios.post(`${API_BASE_URL}/documents/upload`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });

  return response.data;
};

export const getDocuments = async () => {
  const response = await api.get('/documents');
  return response.data;
};

export const getDocument = async (documentId) => {
  const response = await api.get(`/documents/${documentId}`);
  return response.data;
};

export const deleteDocument = async (documentId) => {
  const response = await api.delete(`/documents/${documentId}`);
  return response.data;
};

// Configurations
export const createConfig = async (config) => {
  const response = await api.post('/configs', config);
  return response.data;
};

export const getConfigs = async () => {
  const response = await api.get('/configs');
  return response.data;
};

export const getConfig = async (configId) => {
  const response = await api.get(`/configs/${configId}`);
  return response.data;
};

export const deleteConfig = async (configId) => {
  const response = await api.delete(`/configs/${configId}`);
  return response.data;
};

export const buildIndex = async (configId, documentIds = null) => {
  const response = await api.post(`/configs/${configId}/build-index`, documentIds);
  return response.data;
};

// Query
export const query = async (queryRequest) => {
  const response = await api.post('/query', queryRequest);
  return response.data;
};

export const compareConfigs = async (comparisonRequest) => {
  const response = await api.post('/compare', comparisonRequest);
  return response.data;
};

// Chunks
export const getChunks = async (configId) => {
  const response = await api.get(`/configs/${configId}/chunks`);
  return response.data;
};

export default api;
