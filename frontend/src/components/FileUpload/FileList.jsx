import { useState, useEffect } from 'react'

export default function FileList() {
  const [files, setFiles] = useState([])

  useEffect(() => {
    fetch('/api/documents/list')
      .then(res => res.json())
      .then(data => setFiles(data))
      .catch(err => console.error(err))
  }, [])

  const handleDelete = async (filename) => {
    await fetch(`/api/documents/${filename}`, { method: 'DELETE' })
    setFiles(files.filter(f => f.filename !== filename))
  }

  return (
    <div className="mt-6">
      <h3 className="text-lg font-semibold text-white mb-3">Your Documents</h3>
      {files.length === 0 ? (
        <p className="text-gray-500 text-center py-8">No documents uploaded yet</p>
      ) : (
        <div className="space-y-2">
          {files.map((file, idx) => (
            <div key={idx} className="flex items-center justify-between p-3 glass rounded-lg hover:bg-white/5 transition-colors">
              <div className="flex items-center gap-3">
                <span className="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-500/20 to-purple-500/20 flex items-center justify-center text-sm">
                  📄
                </span>
                <span className="text-gray-200">{file.filename}</span>
              </div>
              <button
                onClick={() => handleDelete(file.filename)}
                className="text-red-400 hover:text-red-300 text-sm px-3 py-1 rounded hover:bg-red-500/10 transition-colors"
              >
                Delete
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}