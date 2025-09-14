import React, { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";

function Result() {
  const location = useLocation();
  const prediction = location.state?.result;
  const [diseaseData, setDiseaseData] = useState(null);

  useEffect(() => {
    const fetchDiseaseInfo = async () => {
      try {
        const res = await fetch("/diseases.json");
        const data = await res.json();
        const match = data.find(item => item.label === prediction?.label);
        setDiseaseData(match);
      } catch (error) {
        console.error("Failed to fetch disease info", error);
      }
    };

    if (prediction) {
      fetchDiseaseInfo();
    }
  }, [prediction]);

  if (!prediction || !diseaseData) {
    return <div className="text-center mt-24 text-lg text-gray-500">Loading prediction results...</div>;
  }

  return (
    <div className="max-w-5xl mx-auto p-8 mt-12 bg-white rounded-xl shadow-xl">
      <h1 className="text-3xl font-bold text-center text-gray-800 mb-8">
        Plant Disease Diagnosis Result
      </h1>

      {/* Overview Section */}
      <section className="mb-8">
        <h2 className="text-xl font-semibold text-gray-700 mb-3 border-b pb-1">Diagnosis Overview</h2>
        <div className="text-gray-800 text-base space-y-2">
          <p><span className="font-medium">Crop:</span> {diseaseData.crop.replaceAll("_", " ")}</p>
          <p><span className="font-medium">Disease:</span> {diseaseData.disease}</p>
          <p><span className="font-medium">Status:</span> {diseaseData.status}</p>
          <p><span className="font-medium">Confidence:</span> {prediction.confidence}</p>
        </div>
      </section>

      {/* Cause Section */}
      <section className="mb-8">
        <h2 className="text-xl font-semibold text-gray-700 mb-3 border-b pb-1">Cause</h2>
        <p className="text-gray-800 text-base">{diseaseData.cause}</p>
      </section>

      {/* Cure Section */}
      <section className="mb-8">
        <h2 className="text-xl font-semibold text-gray-700 mb-3 border-b pb-1">Recommended Treatment</h2>
        <p className="text-gray-800 text-base">{diseaseData.cure}</p>
      </section>

      {/* Sample Image Section */}
      <section>
        <h2 className="text-xl font-semibold text-gray-700 mb-3 border-b pb-1">Reference Image</h2>
        <img
          src={`/${diseaseData.sample_images[0]}`}
          alt={diseaseData.disease}
          className="w-full max-h-[400px] object-contain rounded-md shadow"
        />
      </section>
    </div>
  );
}

export default Result;
