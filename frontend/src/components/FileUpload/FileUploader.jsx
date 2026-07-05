import { useState } from 'react'
import FileList from './FileList'

export default function FileUploader() {
  const [uploading, setUploading] = useState(false)

  const handleUpload = async (file) => {
    if (!file) return
    setUploading(true)
    const formData = new FormData()
    formData.append('file', file)

    try {
      await fetch('/api/documents/upload', {
        method: 'POST',
        body: formData,
      })
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setUploading(false)
    }
  }

  return (
    <div className="h-full p-6">
      <div className="glass-card rounded-2xl p-6 max-w-2xl mx-auto">
        <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent mb-2">
          Upload Documents
        </h2>
        <p className="text-gray-400 text-sm mb-6">Add your study materials to enable AI-powered learning</p>
        
        <div className="border-2 border-dashed border-white/20 rounded-xl p-8 text-center hover:border-blue-500/50 transition-colors">
          <input
            type="file"
            onChange={(e) => handleUpload(e.target.files[0])}
            accept=".pdf,.docx,.pptx,.txt"
            className="hidden"
            id="file-upload"
          />
          <label htmlFor="file-upload" className="cursor-pointer">
            <div className="w-16 h-16 mx-auto mb-4 rounded-full bg-gradient-to-br from-blue-500/20 to-purple-500/20 flex items-center justify-center">
              <span className="text-3xl">📄</span>
            </div>
            <span className="text-blue-400 hover:text-blue-300 text-lg">
              {uploading ? 'Uploading...' : 'Click to upload files'}
            </span>
          </label>
          <p className="text-gray-500 text-sm mt-3">PDF, DOCX, PPTX, TXT</p>
        </div>
        <FileList />
      </div>
    </div>
  )
}