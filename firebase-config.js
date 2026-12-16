import { initializeApp } from 'https://www.gstatic.com/firebasejs/13.4.0/firebase-app.js';
import { getAuth } from 'https://www.gstatic.com/firebasejs/13.4.0/firebase-auth.js';
import { getFirestore } from 'https://www.gstatic.com/firebasejs/13.4.0/firebase-firestore.js';

export const firebaseConfig = {
  apiKey: "AIzaSyAPjlyBuf09f9sE6SyWFUrJEBkU-bd3nQk",
  authDomain: "ai-lektor-31a10.firebaseapp.com",
  projectId: "ai-lektor-31a10",
  storageBucket: "ai-lektor-31a10.firebasestorage.app",
  messagingSenderId: "956644684668",
  appId: "1:956644684668:web:572e186ff5e50521226af9",
  measurementId: "G-2R563KKGVS"
};

export const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export const db = getFirestore(app);
