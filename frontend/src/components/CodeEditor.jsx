import Editor from '@monaco-editor/react'

export default function CodeEditor({ value, onChange }) {
  return (
    <div className="h-full border rounded-lg overflow-hidden">
      <Editor
        height="100%"
        defaultLanguage="python"
        value={value}
        onChange={onChange}
        theme="vs-dark"
        options={{ fontSize: 14, minimap: { enabled: false } }}
      />
    </div>
  )
}