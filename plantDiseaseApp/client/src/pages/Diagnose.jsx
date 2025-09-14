import React, { useState } from "react";
import UploadForm from "../components/UploadForm";
import { useNavigate } from "react-router-dom";

function Diagnose() {
  const [result, setResult] = useState(null);
  const navigate = useNavigate();

  const handleResult = (res) => {
    setResult(res);
    navigate("/result", { state: { result: res } });
  };

  return (
    <div className="min-h-screen flex flex-col items-center justify-center p-4">
      <h1 className="text-2xl font-bold mb-6">Upload an image to diagnose</h1>
      <UploadForm setResult={handleResult} />
    </div>
  );
}

export default Diagnose;
