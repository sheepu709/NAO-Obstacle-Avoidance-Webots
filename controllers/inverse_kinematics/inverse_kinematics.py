import React, { useState, useEffect, useRef } from 'react';
import { Settings, Play, Pause, RefreshCw, Info } from 'lucide-react';
const DEFAULT_PARAMS = {
  redChannelMin: 150,
  greenChannelMax: 100,
  minRedPixels: 50,
};
const WebotsSimulation = () => {
  const [params, setParams] = useState(DEFAULT_PARAMS);
  const [ballPos, setBallPos] = useState({ x: 200, y: 150 });
  const [isDragging, setIsDragging] = useState(false);
  const [result, setResult] = useState({ state: 'SEARCH', centroidX: null, redCount: 0 });
  const [showMask, setShowMask] = useState(false);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const maskCanvasRef = useRef<HTMLCanvasElement>(null);
  const width = 400;
  const height = 300;
  // Simulation loop
  useEffect(() => {
    const canvas = canvasRef.current;
    const maskCanvas = maskCanvasRef.current;
    if (!canvas || !maskCanvas) return;
    const ctx = canvas.getContext('2d', { willReadFrequently: true });
    const mCtx = maskCanvas.getContext('2d');
    if (!ctx || !mCtx) return;
    const processFrame = () => {
      // 1. Draw the scene
      ctx.fillStyle = '#333'; // Dark background
      ctx.fillRect(0, 0, width, height);
      
      // Draw some noise/distractors
      ctx.fillStyle = '#444';
      ctx.beginPath(); ctx.arc(100, 100, 20, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#225';
      ctx.beginPath(); ctx.arc(300, 200, 30, 0, Math.PI * 2); ctx.fill();
      // Draw the red ball
      ctx.fillStyle = 'rgb(255, 50, 50)';
      ctx.beginPath();
      ctx.arc(ballPos.x, ballPos.y, 25, 0, Math.PI * 2);
      ctx.fill();
      // 2. Get image data (Equivalent to camera.getImage())
      const imageData = ctx.getImageData(0, 0, width, height);
      const data = imageData.data; // RGBA array
      // 3. Apply red pixel mask (Equivalent to Step 3 & 4 in Python)
      let redPixelsX: number[] = [];
      let redCount = 0;
      // We use a separate buffer for the mask visualization
      const maskData = mCtx.createImageData(width, height);
      
      for (let i = 0; i < data.length; i += 4) {
        const r = data[i];
        const g = data[i + 1];
        const b = data[i + 2];
        const a = data[i + 3];
        // The Python code uses BGRA, but Canvas uses RGBA
        // Python: red_mask = (img[:, :, 2] > RED_CHANNEL_MIN) & (img[:, :, 1] < GREEN_CHANNEL_MAX)
        // index 2 in BGRA is Red, index 1 is Green.
        if (r > params.redChannelMin && g < params.greenChannelMax) {
          redCount++;
          const pixelIndex = i / 4;
          const x = pixelIndex % width;
          redPixelsX.push(x);
          
          maskData.data[i] = 255;     // R
          maskData.data[i + 1] = 0;   // G
          maskData.data[i + 2] = 0;   // B
          maskData.data[i + 3] = 255; // A
        } else {
          maskData.data[i] = 0;
          maskData.data[i + 1] = 0;
          maskData.data[i + 2] = 0;
          maskData.data[i + 3] = 255;
        }
      }
      mCtx.putImageData(maskData, 0, 0);
      // 4. Compute centroid and state (Equivalent to Step 5 & 6)
      if (redCount < params.minRedPixels) {
        setResult({ state: 'SEARCH', centroidX: null, redCount });
      } else {
        const sumX = redPixelsX.reduce((a, b) => a + b, 0);
        const centroidX = Math.round(sumX / redCount);
        
        const zoneLeft = width / 3;
        const zoneRight = (2 * width) / 3;
        
        let state = 'CENTER';
        if (centroidX < zoneLeft) state = 'LEFT';
        else if (centroidX > zoneRight) state = 'RIGHT';
        setResult({ state, centroidX, redCount });
      }
    };
    processFrame();
  }, [ballPos, params]);
  const handleMouseDown = (e: React.MouseEvent) => {
    const rect = canvasRef.current?.getBoundingClientRect();
    if (!rect) return;
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    
    // Check if clicking near the ball
    const dist = Math.sqrt((x - ballPos.x)**2 + (y - ballPos.y)**2);
    if (dist < 30) {
      setIsDragging(true);
    }
  };
  const handleMouseMove = (e: React.MouseEvent) => {
    if (!isDragging) return;
    const rect = canvasRef.current?.getBoundingClientRect();
    if (!rect) return;
    
    setBallPos({
      x: Math.max(0, Math.min(width, e.clientX - rect.left)),
      y: Math.max(0, Math.min(height, e.clientY - rect.top)),
    });
  };
  const handleMouseUp = () => setIsDragging(false);
  return (
    <div className="min-h-screen bg-slate-900 text-slate-100 p-8 font-sans">
      <div className="max-w-6xl mx-auto">
        <header className="mb-8">
          <h1 className="text-3xl font-bold text-white mb-2 flex items-center gap-3">
            <div className="p-2 bg-red-500 rounded-lg">
              <Play size={24} fill="white" />
            </div>
            Webots Red Ball Algorithm Simulator
          </h1>
          <p className="text-slate-400">
            Interactive visualization of the Python computer vision logic used in robot simulations.
          </p>
        </header>
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Simulation Area */}
          <div className="lg:col-span-2 space-y-6">
            <div className="relative bg-slate-800 p-4 rounded-2xl border border-slate-700 shadow-xl">
              <div className="flex justify-between items-center mb-4">
                <h2 className="text-lg font-semibold flex items-center gap-2">
                  <div className={`w-3 h-3 rounded-full ${result.state === 'SEARCH' ? 'bg-yellow-500' : 'bg-green-500'}`} />
                  Camera Feed
                </h2>
                <div className="flex gap-2">
                  <button 
                    onClick={() => setShowMask(!showMask)}
                    className={`px-3 py-1 rounded-md text-xs font-medium transition ${showMask ? 'bg-blue-600 text-white' : 'bg-slate-700 text-slate-300 hover:bg-slate-600'}`}
                  >
                    {showMask ? 'Showing Mask' : 'Show Mask View'}
                  </button>
                </div>
              </div>
              <div className="relative overflow-hidden rounded-lg cursor-move" 
                   onMouseDown={handleMouseDown} 
                   onMouseMove={handleMouseMove} 
                   onMouseUp={handleMouseUp} 
                   onMouseLeave={handleMouseUp}>
                
                {!showMask ? (
                  <canvas 
                    ref={canvasRef} 
                    width={width} 
                    height={height} 
                    className="w-full h-auto block shadow-inner"
                  />
                ) : (
                  <canvas 
                    ref={maskCanvasRef} 
                    width={width} 
                    height={height} 
                    className="w-full h-auto block shadow-inner"
                  />
                )}
                {/* Zone Overlays */}
                <div className="absolute inset-0 pointer-events-none flex">
                  <div className="flex-1 border-r border-white/10 flex items-end justify-center pb-2">
                    <span className="text-[10px] uppercase tracking-widest text-white/30 font-bold">Left</span>
                  </div>
                  <div className="flex-1 border-r border-white/10 flex items-end justify-center pb-2">
                    <span className="text-[10px] uppercase tracking-widest text-white/30 font-bold">Center</span>
                  </div>
                  <div className="flex-1 flex items-end justify-center pb-2">
                    <span className="text-[10px] uppercase tracking-widest text-white/30 font-bold">Right</span>
                  </div>
                </div>
                {/* Centroid Indicator */}
                {result.centroidX !== null && (
                  <div 
                    className="absolute top-0 bottom-0 w-0.5 bg-yellow-400 shadow-[0_0_8px_rgba(250,204,21,0.6)] transition-all duration-75"
                    style={{ left: `${(result.centroidX / width) * 100}%` }}
                  />
                )}
              </div>
              <p className="mt-3 text-xs text-slate-500 italic text-center">
                Drag the red ball to test the classification logic
              </p>
            </div>
            {/* Actual Guide for Mac Users */}
            <div className="bg-slate-800/50 p-6 rounded-2xl border border-slate-700">
              <h3 className="text-lg font-semibold mb-4 flex items-center gap-2">
                <Info size={20} className="text-blue-400" />
                How to run this on a Mac (Actual Simulation)
              </h3>
              <div className="space-y-4 text-slate-300 text-sm leading-relaxed">
                <div className="flex gap-3">
                  <span className="flex-shrink-0 w-6 h-6 rounded-full bg-slate-700 flex items-center justify-center text-xs font-bold">1</span>
                  <p><strong>Install Webots:</strong> Download the macOS installer from the <a href="https://cyberbotics.com" target="_blank" className="text-blue-400 underline">Cyberbotics website</a>. It is fully compatible with Intel and Apple Silicon (M1/M2/M3) Macs.</p>
                </div>
                <div className="flex gap-3">
                  <span className="flex-shrink-0 w-6 h-6 rounded-full bg-slate-700 flex items-center justify-center text-xs font-bold">2</span>
                  <p><strong>Setup Python:</strong> Ensure you have Python 3 installed. Webots usually uses the system Python or a virtual environment. Install NumPy via terminal: <code className="bg-slate-900 px-1 rounded text-red-400">pip install numpy</code>.</p>
                </div>
                <div className="flex gap-3">
                  <span className="flex-shrink-0 w-6 h-6 rounded-full bg-slate-700 flex items-center justify-center text-xs font-bold">3</span>
                  <p><strong>Configure Robot:</strong> In Webots, add a <code className="bg-slate-900 px-1 rounded text-red-400">Camera</code> device to your robot. Ensure the name of the device in the scene tree matches the one used in your controller.</p>
                </div>
                <div className="flex gap-3">
                  <span className="flex-shrink-0 w-6 h-6 rounded-full bg-slate-700 flex items-center justify-center text-xs font-bold">4</span>
                  <p><strong>Run Controller:</strong> Paste your Python code into the Robot controller and click the <strong>Play</strong> button in the Webots interface.</p>
                </div>
              </div>
            </div>
          </div>
          {/* Controls Panel */}
          <div className="space-y-6">
            <div className="bg-slate-800 p-6 rounded-2xl border border-slate-700 shadow-xl">
              <h2 className="text-lg font-semibold mb-6 flex items-center gap-2">
                <Settings size={20} className="text-slate-400" />
                Algorithm Parameters
              </h2>
              
              <div className="space-y-6">
                <div>
                  <div className="flex justify-between mb-2">
                    <label className="text-xs font-medium text-slate-400 uppercase">Red Channel Min</label>
                    <span className="text-xs font-mono text-white bg-slate-700 px-2 py-0.5 rounded">{params.redChannelMin}</span>
                  </div>
                  <input 
                    type="range" min="0" max="255" 
                    value={params.redChannelMin} 
                    onChange={(e) => setParams({...params, redChannelMin: parseInt(e.target.value)})}
                    className="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-red-500"
                  />
                </div>
                <div>
                  <div className="flex justify-between mb-2">
                    <label className="text-xs font-medium text-slate-400 uppercase">Green Channel Max</label>
                    <span className="text-xs font-mono text-white bg-slate-700 px-2 py-0.5 rounded">{params.greenChannelMax}</span>
                  </div>
                  <input 
                    type="range" min="0" max="255" 
                    value={params.greenChannelMax} 
                    onChange={(e) => setParams({...params, greenChannelMax: parseInt(e.target.value)})}
                    className="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-red-500"
                  />
                </div>
                <div>
                  <div className="flex justify-between mb-2">
                    <label className="text-xs font-medium text-slate-400 uppercase">Min Red Pixels</label>
                    <span className="text-xs font-mono text-white bg-slate-700 px-2 py-0.5 rounded">{params.minRedPixels}</span>
                  </div>
                  <input 
                    type="range" min="0" max="1000" 
                    value={params.minRedPixels} 
                    onChange={(e) => setParams({...params, minRedPixels: parseInt(e.target.value)})}
                    className="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-red-500"
                  />
                </div>
              </div>
              <button 
                onClick={() => setParams(DEFAULT_PARAMS)}
                className="mt-8 w-full py-2 px-4 bg-slate-700 hover:bg-slate-600 rounded-lg text-sm font-medium transition flex items-center justify-center gap-2"
              >
                <RefreshCw size={16} />
                Reset Defaults
              </button>
            </div>
            <div className="bg-slate-800 p-6 rounded-2xl border border-slate-700 shadow-xl">
              <h2 className="text-lg font-semibold mb-4">Detection Output</h2>
              <div className="space-y-3">
                <div className="flex justify-between items-center p-3 bg-slate-900 rounded-lg border border-slate-700">
                  <span className="text-sm text-slate-400">State</span>
                  <span className={`text-sm font-bold px-2 py-1 rounded ${
                    result.state === 'SEARCH' ? 'bg-yellow-500/20 text-yellow-500' : 
                    result.state === 'LEFT' ? 'bg-blue-500/20 text-blue-500' :
                    result.state === 'RIGHT' ? 'bg-purple-500/20 text-purple-500' :
                    'bg-green-500/20 text-green-500'
                  }`}>
                    {result.state}
                  </span>
                </div>
                <div className="flex justify-between items-center p-3 bg-slate-900 rounded-lg border border-slate-700">
                  <span className="text-sm text-slate-400">Centroid X</span>
                  <span className="text-sm font-mono text-white">{result.centroidX !== null ? result.centroidX : 'N/A'}</span>
                </div>
                <div className="flex justify-between items-center p-3 bg-slate-900 rounded-lg border border-slate-700">
                  <span className="text-sm text-slate-400">Red Pixel Count</span>
                  <span className="text-sm font-mono text-white">{result.redCount}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
export default WebotsSimulation;
