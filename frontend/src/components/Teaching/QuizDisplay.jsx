import { useState } from 'react'

export default function QuizDisplay() {
  const [topic, setTopic] = useState('')
  const [quiz, setQuiz] = useState(null)
  const [loading, setLoading] = useState(false)

  const generateQuiz = async () => {
    setLoading(true)
    try {
      const res = await fetch('/api/teaching/quiz', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic, num_questions: 5, question_types: ['multiple_choice'] }),
      })
      const data = await res.json()
      setQuiz(data.quiz)
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="h-full p-6 overflow-y-auto">
      <div className="glass-card rounded-2xl p-6 max-w-2xl mx-auto">
        <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent mb-2">
          Quiz Generator
        </h2>
        <p className="text-gray-400 text-sm mb-6">Test your knowledge with AI-generated quizzes</p>
        
        <div className="flex gap-3 mb-6">
          <input
            type="text"
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="Enter a topic to quiz yourself..."
            className="flex-1 px-4 py-3 bg-white/5 border border-white/10 rounded-xl text-white placeholder-gray-500 focus:outline-none focus:border-blue-500/50"
          />
          <button
            onClick={generateQuiz}
            disabled={loading || !topic}
            className="px-6 py-3 bg-gradient-to-r from-blue-600 to-purple-600 rounded-xl text-white font-medium hover:from-blue-500 hover:to-purple-500 disabled:opacity-50 transition-all"
          >
            {loading ? 'Generating...' : 'Generate'}
          </button>
        </div>
        
        {quiz && (
          <div className="space-y-4">
            <h3 className="text-lg font-semibold text-white">Topic: {quiz.topic}</h3>
            {quiz.questions.map((q, idx) => (
              <div key={idx} className="p-4 glass rounded-xl">
                <p className="font-medium text-white mb-3">{idx + 1}. {q.question}</p>
                <div className="space-y-2">
                  {q.options.map((opt, i) => (
                    <div key={i} className="flex items-center gap-2 text-gray-300">
                      <span className="w-6 h-6 rounded-full bg-white/10 flex items-center justify-center text-xs">
                        {String.fromCharCode(65 + i)}
                      </span>
                      {opt}
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}