import { useEffect, useRef } from 'react'

function ThinkingIndicator() {
  return (
    <div className="flex items-center gap-2 p-4 glass-card rounded-xl">
      <div className="flex gap-1">
        <span className="w-2 h-2 bg-blue-400 rounded-full thinking-dot" style={{ animationDelay: '0s' }} />
        <span className="w-2 h-2 bg-blue-400 rounded-full thinking-dot" style={{ animationDelay: '0.2s' }} />
        <span className="w-2 h-2 bg-blue-400 rounded-full thinking-dot" style={{ animationDelay: '0.4s' }} />
      </div>
      <span className="text-sm text-gray-400">Analyzing and reasoning...</span>
    </div>
  )
}

export default function MessageList({ messages, isThinking, onSpeak, isSpeaking }) {
  const containerRef = useRef(null)

  useEffect(() => {
    if (containerRef.current) {
      containerRef.current.scrollTop = containerRef.current.scrollHeight
    }
  }, [messages, isThinking])

  const formatMessage = (text) => {
    const paragraphs = text.split('\n\n').filter(p => p.trim())
    return paragraphs.map((para, i) => {
      const sentences = para.split(/(?<=[.!?])\s+/).map(s => s.trim()).filter(s => s)
      return (
        <p key={i} className="mb-3 last:mb-0">
          {sentences.map((sentence, j) => (
            <span key={j} className="inline">{sentence} </span>
          ))}
        </p>
      )
    })
  }

  return (
    <div ref={containerRef} className="flex-1 overflow-y-auto p-4 space-y-4">
      {messages.length === 0 && (
        <div className="flex flex-col items-center justify-center h-full text-center">
          <div className="w-20 h-20 rounded-full bg-gradient-to-br from-blue-500/20 to-purple-500/20 flex items-center justify-center mb-4">
            <span className="text-4xl">✨</span>
          </div>
          <h3 className="text-xl font-semibold text-gray-300 mb-2">Welcome to Study AI</h3>
          <p className="text-gray-500 max-w-md">
            Your personalized AI learning companion. Ask me anything about your documents, 
            or let me help you understand any topic!
          </p>
        </div>
      )}
      {messages.map((msg, idx) => (
        <div
          key={idx}
          className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
        >
          <div
            className={`max-w-[75%] p-4 rounded-2xl ${
              msg.role === 'user'
                ? 'bg-gradient-to-r from-blue-600 to-blue-700 text-white'
                : 'glass-card'
            }`}
          >
            {msg.role === 'assistant' && (
              <div className="mb-2 flex items-center gap-2">
                <div className="w-6 h-6 rounded-full bg-gradient-to-r from-blue-500 to-purple-500 flex items-center justify-center">
                  <span className="text-xs">AI</span>
                </div>
                <span className="text-xs text-gray-400">Study Assistant</span>
              </div>
            )}
            <div className={`${msg.role === 'user' ? '' : 'text-gray-200'} leading-relaxed`}>
              {msg.role === 'user' ? msg.content : formatMessage(msg.content)}
            </div>
            {msg.role === 'assistant' && (
              <button
                onClick={() => onSpeak(msg.content)}
                className="mt-3 flex items-center gap-2 text-xs text-gray-400 hover:text-blue-400 transition-colors"
              >
                <span className={`w-4 h-4 rounded-full border border-current flex items-center justify-center ${isSpeaking === msg.content ? 'animate-pulse text-blue-400' : ''}`}>
                  {isSpeaking === msg.content ? '⏹' : '🔊'}
                </span>
                {isSpeaking === msg.content ? 'Stop' : 'Listen'}
              </button>
            )}
          </div>
        </div>
      ))}
      {isThinking && <ThinkingIndicator />}
    </div>
  )
}