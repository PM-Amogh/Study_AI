import { useState } from 'react'
import MessageList from './MessageList'
import MessageInput from './MessageInput'

export default function ChatInterface({ messages, setMessages }) {
  const [isThinking, setIsThinking] = useState(false)
  const [isSpeaking, setIsSpeaking] = useState(null)

  const handleSend = async (content) => {
    const newMessages = [...messages, { role: 'user', content }]
    setMessages(newMessages)
    setIsThinking(true)

    try {
      const response = await fetch('/api/chat/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ content, use_rag: true }),
      })
      const data = await response.json()
      setMessages([...newMessages, { role: 'assistant', content: data.response }])
    } catch (error) {
      console.error('Error:', error)
      setMessages([...newMessages, { role: 'assistant', content: 'Sorry, I encountered an error. Please try again.' }])
    } finally {
      setIsThinking(false)
    }
  }

  const handleSpeak = async (text) => {
    if (isSpeaking) {
      setIsSpeaking(null)
      return
    }
    setIsSpeaking(text)
    try {
      await fetch('/api/voice/synthesize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      })
    } catch (error) {
      console.error('TTS Error:', error)
    } finally {
      setIsSpeaking(null)
    }
  }

  return (
    <div className="flex flex-col h-full glass m-4 rounded-2xl overflow-hidden">
      <div className="p-4 border-b border-white/10 flex items-center justify-between">
        <div>
          <h1 className="text-xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
            AI Study Assistant
          </h1>
          <p className="text-xs text-gray-400">Always ready to help you learn</p>
        </div>
        <div className="flex items-center gap-2">
          <div className={`w-2 h-2 rounded-full ${isThinking ? 'bg-green-400 animate-pulse' : 'bg-gray-500'}`} />
          <span className="text-xs text-gray-400">{isThinking ? 'Thinking...' : 'Ready'}</span>
        </div>
      </div>
      <MessageList messages={messages} isThinking={isThinking} onSpeak={handleSpeak} isSpeaking={isSpeaking} />
      <MessageInput onSend={handleSend} disabled={isThinking} />
    </div>
  )
}