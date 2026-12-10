import axios from 'axios';

// Same-origin transport only. Identity will configure the CSRF handshake and
// public error mapping after the relevant SEC/TR decisions. Never log raw errors.
export const apiClient = axios.create({
  baseURL: '/',
  allowAbsoluteUrls: false,
  withCredentials: true,
  headers: { Accept: 'application/json' },
});
