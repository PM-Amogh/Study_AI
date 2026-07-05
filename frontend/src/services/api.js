const API_BASE = '/api'

export async function chat(message, sessionId = null, useRag = true) {
  const res = await fetch(`${API_BASE}/chat/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ content: message, session_id: sessionId, use_rag: useRag }),
  })
  return res.json()
}

export async function uploadDocument(file) {
  const formData = new FormData()
  formData.append('file', file)
  const res = await fetch(`${API_BASE}/documents/upload`, {
    method: 'POST',
    body: formData,
  })
  return res.json()
}

export async function listDocuments() {
  const res = await fetch(`${API_BASE}/documents/list`)
  return res.json()
}

export async function deleteDocument(filename) {
  const res = await fetch(`${API_BASE}/documents/${filename}`, { method: 'DELETE' })
  return res.json()
}

export async function generateQuiz(topic, numQuestions = 5) {
  const res = await fetch(`${API_BASE}/teaching/quiz`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topic, num_questions: numQuestions, question_types: ['multiple_choice'] }),
  })
  return res.json()
}

export async function generateFlashcards(topic, numCards = 10) {
  const res = await fetch(`${API_BASE}/teaching/flashcards`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topic, num_cards: numCards }),
  })
  return res.json()
}

export async function generateFlowchart(topic, maxNodes = 15) {
  const res = await fetch(`${API_BASE}/visualization/flowchart`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topic, max_nodes: maxNodes }),
  })
  return res.json()
}

export async function generateMindmap(topic, maxNodes = 15) {
  const res = await fetch(`${API_BASE}/visualization/mindmap`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topic, max_nodes: maxNodes }),
  })
  return res.json()
}