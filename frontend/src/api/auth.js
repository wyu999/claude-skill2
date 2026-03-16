import http from './http'

export const authApi = {
  login: (data) => http.post('/users/token/', data),
  refresh: (data) => http.post('/users/token/refresh/', data),
  register: (data) => http.post('/users/register/', data),
  me: () => http.get('/users/me/'),
  updateProfile: (data) => http.patch('/users/me/', data),
}
