import { useState } from 'react'
import Sidebar from './components/Sidebar/Sidebar'
import ChatInterface from './components/Chat/ChatInterface'
import FileUploader from './components/FileUpload/FileUploader'
import VoiceInterface from './components/VoiceControls/VoiceInterface'
import QuizDisplay from './components/Teaching/QuizDisplay'
import FlashcardViewer from './components/Teaching/FlashcardViewer'
import GraphViewer from './components/Visualization/GraphViewer'

function App() {
  const [activeTab, setActiveTab] = useState('chat')
  const [chatMessages, setChatMessages] = useState([])

  const renderContent = () => {
    switch (activeTab) {
      case 'chat':
        return <ChatInterface messages={chatMessages} setMessages={setChatMessages} />
      case 'upload':
        return <FileUploader />
      case 'voice':
        return <VoiceInterface />
      case 'quiz':
        return <QuizDisplay />
      case 'flashcards':
        return <FlashcardViewer />
      case 'visualize':
        return <GraphViewer />
      default:
        return <ChatInterface messages={chatMessages} setMessages={setChatMessages} />
    }
  }

  return (
    <div className="flex h-screen relative">
      <div className="fixed inset-0 bg-gradient-to-br from-blue-900/20 via-transparent to-purple-900/20 pointer-events-none z-0" />
      <div className="relative z-10 flex w-full">
        <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />
        <main className="flex-1 overflow-hidden">
          {renderContent()}
        </main>
      </div>
    </div>
  )
}

export default App