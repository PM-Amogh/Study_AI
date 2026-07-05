import { useState } from 'react'
import { generateFlowchart, generateMindmap } from '../../services/api'

const nodeColors = {
  start: '#22c55e',
  end: '#ef4444',
  process: '#3b82f6',
  decision: '#f59e0b'
}

export default function GraphViewer() {
  const [topic, setTopic] = useState('')
  const [chartType, setChartType] = useState('flowchart')
  const [graphData, setGraphData] = useState(null)
  const [loading, setLoading] = useState(false)

  const generateGraph = async () => {
    if (!topic.trim()) return
    setLoading(true)
    try {
      const response = chartType === 'flowchart' 
        ? await generateFlowchart(topic, 15) 
        : await generateMindmap(topic, 15)
      setGraphData(chartType === 'flowchart' ? response.flowchart : response.mindmap)
    } catch (err) {
      console.error('Failed to generate graph:', err)
    }
    setLoading(false)
  }

  return (
    <div className="h-full flex flex-col p-6">
      <div className="flex items-center gap-4 mb-6">
        <select 
          value={chartType} 
          onChange={(e) => setChartType(e.target.value)}
          className="bg-gray-800 text-white px-4 py-2 rounded-lg border border-gray-700"
        >
          <option value="flowchart">Flowchart</option>
          <option value="mindmap">Mind Map</option>
        </select>
        <input
          type="text"
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          placeholder="Enter topic..."
          className="flex-1 bg-gray-800 text-white px-4 py-2 rounded-lg border border-gray-700 focus:border-blue-500 focus:outline-none"
          onKeyDown={(e) => e.key === 'Enter' && generateGraph()}
        />
        <button
          onClick={generateGraph}
          disabled={loading || !topic.trim()}
          className="bg-gradient-to-r from-blue-600 to-purple-600 text-white px-6 py-2 rounded-lg font-medium disabled:opacity-50"
        >
          {loading ? 'Generating...' : 'Generate'}
        </button>
      </div>

      <div className="flex-1 bg-gray-900 rounded-xl border border-gray-800 overflow-hidden">
        {graphData ? (
          <FlowchartRenderer nodes={graphData.nodes} edges={graphData.edges} />
        ) : (
          <div className="h-full flex items-center justify-center text-gray-500">
            Enter a topic and click Generate to create a {chartType}
          </div>
        )}
      </div>
    </div>
  )
}

function FlowchartRenderer({ nodes, edges }) {
  const nodePositions = calculatePositions(nodes, edges)
  
  return (
    <svg className="w-full h-full" viewBox="0 0 1000 600">
      <defs>
        <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
          <polygon points="0 0, 10 3.5, 0 7" fill="#6b7280" />
        </marker>
      </defs>
      
      {edges.map((edge, i) => {
        const from = nodePositions[edge.from]
        const to = nodePositions[edge.to]
        if (!from || !to) return null
        
        const midY = (from.y + to.y) / 2
        const path = from.y < to.y 
          ? `M ${from.x} ${from.y + 25} L ${to.x} ${to.y - 25}`
          : `M ${from.x} ${from.y - 25} L ${to.x} ${to.y + 25}`
        
        return (
          <g key={i}>
            <path
              d={path}
              stroke="#6b7280"
              strokeWidth="2"
              fill="none"
              markerEnd="url(#arrowhead)"
            />
            {edge.label && (
              <text
                x={(from.x + to.x) / 2}
                y={midY - 10}
                fill="#9ca3af"
                fontSize="12"
                textAnchor="middle"
              >
                {edge.label}
              </text>
            )}
          </g>
        )
      })}
      
      {nodes.map((node) => {
        const pos = nodePositions[node.id]
        if (!pos) return null
        
        const color = nodeColors[node.type] || nodeColors.process
        const isDiamond = node.type === 'decision'
        
        return (
          <g key={node.id} transform={`translate(${pos.x}, ${pos.y})`}>
            {isDiamond ? (
              <polygon
                points="0,-30 60,0 0,30 -60,0"
                fill={color}
                stroke="#fff"
                strokeWidth="2"
              />
            ) : node.type === 'start' || node.type === 'end' ? (
              <ellipse
                rx="50" ry="25"
                fill={color}
                stroke="#fff"
                strokeWidth="2"
              />
            ) : (
              <rect
                x="-60" y="-25"
                width="120" height="50"
                rx="8"
                fill={color}
                stroke="#fff"
                strokeWidth="2"
              />
            )}
            <text
              textAnchor="middle"
              dy={node.type === 'decision' ? 5 : 5}
              fill="#fff"
              fontSize="12"
              fontWeight="500"
            >
              {node.label.length > 20 ? node.label.slice(0, 18) + '...' : node.label}
            </text>
          </g>
        )
      })}
    </svg>
  )
}

function calculatePositions(nodes, edges) {
  const positions = {}
  const levels = {}
  const levelWidth = 180
  const levelHeight = 100
  
  const findLevel = (nodeId, visited = new Set()) => {
    if (visited.has(nodeId)) return 0
    visited.add(nodeId)
    
    const incoming = edges.filter(e => e.to === nodeId)
    if (incoming.length === 0) return 0
    
    let maxLevel = 0
    for (const edge of incoming) {
      const parentLevel = findLevel(edge.from, visited)
      maxLevel = Math.max(maxLevel, parentLevel + 1)
    }
    return maxLevel
  }
  
  const levelNodes = {}
  for (const node of nodes) {
    const level = findLevel(node.id)
    if (!levelNodes[level]) levelNodes[level] = []
    levelNodes[level].push(node.id)
  }
  
  for (const level in levelNodes) {
    const nodeIds = levelNodes[level]
    const startY = 300 - ((nodeIds.length - 1) * levelHeight) / 2
    nodeIds.forEach((nodeId, idx) => {
      positions[nodeId] = {
        x: 100 + parseInt(level) * levelWidth,
        y: startY + idx * levelHeight
      }
    })
  }
  
  return positions
}