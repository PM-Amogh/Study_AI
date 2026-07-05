import { useState, useEffect } from 'react'

export default function VoiceInterface() {
  const [status, setStatus] = useState({ stt_enabled: false, tts_enabled: false })
  const [recording, setRecording] = useState(false)
  const [transcript, setTranscript] = useState('')

  useEffect(() => {
    fetch('/api/voice/status')
      .then(res => res.json())
      .then(data => setStatus(data))
      .catch(err => console.error(err))
  }, [])

  const handleRecord = () => {
    setRecording(!recording)
    if (!recording) {
      setTranscript('Listening...')
    }
  }

  return (
    <div className="h-full p-6">
      <div className="glass-card rounded-2xl p-6 max-w-2xl mx-auto">
        <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent mb-2">
          Voice Controls
        </h2>
        <p className="text-gray-400 text-sm mb-6">Speak with your AI assistant</p>
        
        <div className="grid grid-cols-2 gap-4 mb-6">
          <div className="p-4 glass rounded-xl text-center">
            <div className={`w-12 h-12 mx-auto mb-2 rounded-full flex items-center justify-center ${status.stt_enabled ? 'bg-green-500/20' : 'bg-gray-500/20'}`}>
              <span className="text-2xl">🎤</span>
            </div>
            <p className="text-sm text-gray-300">Speech to Text</p>
            <p className={`text-xs ${status.stt_enabled ? 'text-green-400' : 'text-gray-500'}`}>
              {status.stt_enabled ? 'Enabled' : 'Disabled'}
            </p>
          </div>
          <div className="p-4 glass rounded-xl text-center">
            <div className={`w-12 h-12 mx-auto mb-2 rounded-full flex items-center justify-center ${status.tts_enabled ? 'bg-blue-500/20' : 'bg-gray-500/20'}`}>
              <span className="text-2xl">🔊</span>
            </div>
            <p className="text-sm text-gray-300">Text to Speech</p>
            <p className={`text-xs ${status.tts_enabled ? 'text-blue-400' : 'text-gray-500'}`}>
              {status.tts_enabled ? 'Enabled' : 'Disabled'}
            </p>
          </div>
        </div>
        
        <div className="flex flex-col items-center">
          <button
            onClick={handleRecord}
            className={`w-24 h-24 rounded-full flex items-center justify-center text-4xl transition-all ${
              recording 
                ? 'bg-gradient-to-r from-red-500 to-red-600 animate-pulse' 
                : 'bg-gradient-to-r from-blue-500 to-purple-500'
            }`}
          >
            {recording ? '⏹' : '🎤'}
          </button>
          <p className="text-gray-400 mt-4">
            {recording ? 'Tap to stop recording' : 'Tap to start recording'}
          </p>
          
          {transcript && (
            <div className="mt-6 p-4 glass rounded-xl w-full">
              <p className="text-sm text-gray-400 mb-2">Transcript:</p>
              <p className="text-white">{transcript}</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}