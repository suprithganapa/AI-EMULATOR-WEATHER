"use client";

import { useState } from "react";

interface WeatherResult {
  temp: number;
  rain: number;
  wind: number;
  events: Record<string, number>;
}

const cities = {
  Bangalore: { lat: 12.9629, lon: 77.5775 },
  Mumbai: { lat: 19.076, lon: 72.8777 },
  Shillong: { lat: 25.5788, lon: 91.8933 },
  Wayanad: { lat: 11.6854, lon: 76.131 },
  Chennai: { lat: 13.0827, lon: 80.2707 },
  Delhi: { lat: 28.6139, lon: 77.209 },
};

export default function Home() {
  const [city, setCity] = useState("Bangalore");
  const [horizon, setHorizon] = useState("1");
  const [result, setResult] = useState<WeatherResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const predict = async () => {
    try {
      setLoading(true);
      setError("");

      const loc = cities[city as keyof typeof cities];

      const res = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          lat: loc.lat,
          lon: loc.lon,
          hours: parseInt(horizon),
        }),
      });

      if (!res.ok) throw new Error("Backend error");

      const data = await res.json();
      setResult(data);
    } catch {
      setError("Backend is not running or unreachable");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white p-8">
      <h1 className="text-3xl font-bold mb-6">🌦 Weather AI Emulator</h1>

      <div className="flex gap-4 mb-6">
        <select
          value={city}
          onChange={(e) => setCity(e.target.value)}
          className="text-black p-2 rounded"
        >
          {Object.keys(cities).map((c) => (
            <option key={c}>{c}</option>
          ))}
        </select>

        <select
          value={horizon}
          onChange={(e) => setHorizon(e.target.value)}
          className="text-black p-2 rounded"
        >
          <option value="1">1 Hour</option>
          <option value="3">3 Hours</option>
          <option value="6">6 Hours</option>
          <option value="12">12 Hours</option>
          <option value="24">24 Hours</option>
        </select>

        <button
          onClick={predict}
          className="bg-blue-600 px-4 py-2 rounded"
        >
          Predict
        </button>
      </div>

      {loading && <p>Predicting...</p>}
      {error && <p className="text-red-400">{error}</p>}

      {result && (
        <div className="mt-6 space-y-3">
          <p>🌡 Temperature: {result.temp.toFixed(2)} °C</p>
          <p>🌧 Rainfall: {result.rain.toFixed(2)} mm</p>
          <p>💨 Wind: {result.wind.toFixed(2)} m/s</p>

          <h3 className="font-bold mt-4">Extreme Events:</h3>
          {Object.entries(result.events).map(([k, v]: [string, number]) => (
            <p key={k}>
              {k}: {(v * 100).toFixed(2)}%
            </p>
          ))}
        </div>
      )}
    </div>
  );
}
