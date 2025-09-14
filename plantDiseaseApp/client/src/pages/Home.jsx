import React from 'react';
import { Link } from 'react-router-dom';

const Home = () => {
  return (
    <div className="min-h-screen bg-white text-gray-900 flex flex-col justify-center items-center px-4 py-8">
      <header className="text-center">
        <h1 className="text-4xl sm:text-6xl font-bold mb-4">
          Urban Solution for <span className="text-green-600">Green</span> Cities
        </h1>
        <p className="text-lg sm:text-xl max-w-2xl mx-auto mb-8">
          Offering all-in-one plant care kits featuring disease detection tools and vermicompost solutions.
        </p>

        <div className="flex flex-col sm:flex-row justify-center items-center gap-4">
          <Link
            to="/diagnose"
            className="bg-green-600 hover:bg-green-700 text-white font-semibold py-3 px-6 rounded-lg shadow-md transition"
          >
            Start Diagnosis
          </Link>
        </div>
      </header>

      <div className="mt-10">
        <img
          src="/assets/plant-pot.png" // Ensure this image is in public/assets/
          alt="Plant in Pot"
          className="w-64 sm:w-96 object-contain"
        />
      </div>
    </div>
  );
};

export default Home;
