import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home.jsx';
import Diagnose from './pages/Diagnose.jsx';
import Result from './pages/Result.jsx';

function Navbar() {
  return (
    <nav className="bg-green-600 text-white p-4 flex items-center justify-between">
      <Link to="/" className="text-2xl font-semibold tracking-wide">Plantex</Link>
      
      <div className="flex gap-6 text-lg">
        <Link to="/" className="hover:text-green-200 transition-colors duration-200">Home</Link>
        <Link to="/diagnose" className="hover:text-green-200 transition-colors duration-200">Diagnose</Link>
      </div>
    </nav>
  );
}


export default function App() {
  return (
    <Router>
      <div className="min-h-screen flex flex-col">
        <Navbar />
        <main className="flex-grow container mx-auto p-4">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/diagnose" element={<Diagnose />} />
            <Route path="/result" element={<Result />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}
