import { useState } from 'react'

const tabs = [
  { id: 'chat', label: 'Chat', icon: '💬' },
  { id: 'upload', label: 'Upload', icon: '📄' },
  { id: 'quiz', label: 'Quiz', icon: '❓' },
  { id: 'flashcards', label: 'Cards', icon: '🗂️' },
  { id: 'visualize', label: 'Visualize', icon: '🔀' },
]

export default function Sidebar({ activeTab, setActiveTab }) {
  return (
    <aside className="w-56 h-full glass border-r border-white/10 flex flex-col">
      <div className="p-6 border-b border-white/10">
        <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
          Study AI
        </h1>
        <p className="text-xs text-gray-400 mt-1">Your AI Learning Companion</p>
      </div>
      <nav className="flex-1 py-4">
        {tabs.map(tab => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`w-full flex items-center gap-3 px-6 py-3 text-left transition-all duration-300 hover:bg-white/5 ${
              activeTab === tab.id 
                ? 'bg-gradient-to-r from-blue-600/30 to-purple-600/30 border-l-4 border-blue-500' 
                : 'border-l-4 border-transparent'
            }`}
          >
            <span className="text-lg">{tab.icon}</span>
            <span className={`${activeTab === tab.id ? 'text-white' : 'text-gray-400'}`}>
              {tab.label}
            </span>
          </button>
        ))}
      </nav>
      <div className="p-4 border-t border-white/10">
        <div className="glass-card rounded-lg p-3 text-center">
          <p className="text-xs text-gray-400">AI Powered Learning</p>
        </div>
      </div>
    </aside>
  )
}