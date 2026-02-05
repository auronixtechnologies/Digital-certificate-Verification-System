import client from './client'

// ============= INSTITUTIONS API =============
export const institutionAPI = {
  getAll: (params = {}) => client.get('/institutions', { params }),
  getById: (id) => client.get(`/institutions/${id}`),
  create: (data) => client.post('/institutions', data),
  update: (id, data) => client.put(`/institutions/${id}`, data),
  delete: (id) => client.delete(`/institutions/${id}`),
  getStatistics: (id) => client.get(`/institutions/${id}/statistics`),
}

// ============= CERTIFICATES API =============
export const certificateAPI = {
  getAll: (params = {}) => client.get('/certificates', { params }),
  getById: (id) => client.get(`/certificates/${id}`),
  create: (data) => client.post('/certificates', data),
  update: (id, data) => client.put(`/certificates/${id}`, data),
  delete: (id) => client.delete(`/certificates/${id}`),
  verifyByCertificateNumber: (data) => client.post('/certificates/verify/by-certificate-number', data),
  verifyByHash: (data) => client.post('/certificates/verify/by-hash', data),
  getVerificationLogs: (id, params = {}) => client.get(`/certificates/${id}/verification-logs`, { params }),
  getStatistics: (id) => client.get(`/certificates/${id}/statistics`),
}

// ============= RECIPIENTS API =============
export const recipientAPI = {
  getAll: (params = {}) => client.get('/recipients', { params }),
  getById: (id) => client.get(`/recipients/${id}`),
  getByCertificate: (certId, params = {}) => client.get(`/recipients/certificate/${certId}`, { params }),
  create: (data) => client.post('/recipients', data),
  update: (id, data) => client.put(`/recipients/${id}`, data),
  delete: (id) => client.delete(`/recipients/${id}`),
  verify: (id, token) => client.post(`/recipients/${id}/verify`, { verification_token: token }),
  resendToken: (id) => client.post(`/recipients/${id}/resend-token`),
}
