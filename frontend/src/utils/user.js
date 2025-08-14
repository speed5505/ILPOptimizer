import { v4 as uuidv4 } from 'uuid';

export function getUserId() {
  if (typeof window === 'undefined') return ''; // SSR safety
  let uid = localStorage.getItem('user_id');
  if (!uid) {
    uid = uuidv4();
    localStorage.setItem('user_id', uid);
  }
  return uid;
}
