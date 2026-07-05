import { useState } from 'react'

export default function FlashcardViewer() {
  const [topic, setTopic] = useState('')
  const [cards, setCards] = useState(null)
  const [current, setCurrent] = useState(0)
  const [loading, setLoading] = useState(false)
  const [flipped, setFlipped] = useState(false)

  const generateCards = async () => {
    setLoading(true)
    try {
      const res = await fetch('/api/teaching/flashcards', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic, num_cards: 10 }),
      })
      const data = await res.json()
      setCards(data.flashcards)
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setLoading(false)
    }
  }

  const next = () => {
    setFlipped(false)
    setCurrent((current + 1) % cards.flashcards.length)
  }

  return (
    <div className="h-full p-6">
      <div className="glass-card rounded-2xl p-6 max-w-2xl mx-auto">
        <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent mb-2">
          Flashcards
        </h2>
        <p className="text-gray-400 text-sm mb-6">Learn with AI-generated flashcards</p>
        
        <div className="flex gap-3 mb-6">
          <input
            type="text"
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="Enter a topic..."
            className="flex-1 px-4 py-3 bg-white/5 border border-white/10 rounded-xl text-white placeholder-gray-500 focus:outline-none focus:border-blue-500/50"
          />
          <button
            onClick={generateCards}
            disabled={loading || !topic}
            className="px-6 py-3 bg-gradient-to-r from-blue-600 to-purple-600 rounded-xl text-white font-medium hover:from-blue-500 hover:to-purple-500 disabled:opacity-50 transition-all"
          >
            {loading ? 'Generating...' : 'Generate'}
          </button>
        </div>
        
        {cards && (
          <div className="mt-6">
            <div
              onClick={() => setFlipped(!flipped)}
              className="min-h-[200px] p-8 glass rounded-2xl cursor-pointer hover:bg-white/10 transition-all flex items-center justify-center text-center"
            >
              <div>
                <p className="text-lg text-white font-medium">
                  {flipped
                    ? cards.flashcards[current].back
                    : cards.flashcards[current].front}
                </p>
                <p className="text-gray-500 text-sm mt-4">
                  {flipped ? '← Back' : 'Click to reveal answer →'}
                </p>
              </div>
            </div>
            <div className="flex items-center justify-between mt-6">
              <button
                onClick={() => { setFlipped(false); setCurrent((current - 1 + cards.flashcards.length) % cards.flashcards.length) }}
                className="px-4 py-2 glass rounded-lg text-white hover:bg-white/10"
              >
                ← Previous
              </button>
              <span className="text-gray-400">
                {current + 1} / {cards.flashcards.length}
              </span>
              <button
                onClick={next}
                className="px-4 py-2 bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg text-white"
              >
                Next →
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}