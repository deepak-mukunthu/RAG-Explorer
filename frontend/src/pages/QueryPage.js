import React, { useState, useEffect } from 'react';
import { query, getConfigs, getDocuments } from '../services/api';

function QueryPage() {
  const [configs, setConfigs] = useState([]);
  const [documents, setDocuments] = useState([]);
  const [selectedConfig, setSelectedConfig] = useState('');
  const [selectedDocs, setSelectedDocs] = useState([]);
  const [queryText, setQueryText] = useState('');
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState(null);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    loadConfigs();
    loadDocuments();
  }, []);

  const loadConfigs = async () => {
    try {
      const data = await getConfigs();
      setConfigs(data);
      if (data.length > 0) {
        setSelectedConfig(data[0].id);
      }
    } catch (error) {
      console.error('Error loading configs:', error);
    }
  };

  const loadDocuments = async () => {
    try {
      const data = await getDocuments();
      setDocuments(data);
    } catch (error) {
      console.error('Error loading documents:', error);
    }
  };

  const handleQuery = async () => {
    if (!queryText || !selectedConfig) return;

    setLoading(true);
    try {
      const result = await query({
        query: queryText,
        config_id: selectedConfig,
        document_ids: selectedDocs.length > 0 ? selectedDocs : null
      });

      setResponse(result);
      setHistory([{ query: queryText, response: result }, ...history]);
    } catch (error) {
      console.error('Error querying:', error);
      alert('Error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const toggleDocument = (docId) => {
    if (selectedDocs.includes(docId)) {
      setSelectedDocs(selectedDocs.filter(id => id !== docId));
    } else {
      setSelectedDocs([...selectedDocs, docId]);
    }
  };

  return (
    <div className="px-4 sm:px-0">
      <h2 className="text-2xl font-bold text-gray-900">Query & Test</h2>
      <p className="mt-1 text-sm text-gray-500">
        Test your RAG configurations with interactive Q&A
      </p>

      <div className="mt-6 grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Configuration Panel */}
        <div className="lg:col-span-1 space-y-6">
          <div className="bg-white shadow rounded-lg p-6">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Configuration</h3>

            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700">Select Config</label>
                <select
                  value={selectedConfig}
                  onChange={(e) => setSelectedConfig(e.target.value)}
                  className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                >
                  {configs.map(config => (
                    <option key={config.id} value={config.id}>
                      {config.name}
                    </option>
                  ))}
                </select>
              </div>

              {selectedConfig && configs.find(c => c.id === selectedConfig) && (
                <div className="text-sm space-y-1 pt-2 border-t">
                  <div className="flex justify-between">
                    <span className="text-gray-500">Chunking:</span>
                    <span className="font-medium">
                      {configs.find(c => c.id === selectedConfig).chunking.strategy}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-500">Retrieval:</span>
                    <span className="font-medium">
                      {configs.find(c => c.id === selectedConfig).retrieval.method}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-500">LLM:</span>
                    <span className="font-medium">
                      {configs.find(c => c.id === selectedConfig).llm_model}
                    </span>
                  </div>
                </div>
              )}
            </div>
          </div>

          <div className="bg-white shadow rounded-lg p-6">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Documents</h3>
            <div className="space-y-2">
              {documents.map(doc => (
                <label key={doc.id} className="flex items-center">
                  <input
                    type="checkbox"
                    checked={selectedDocs.includes(doc.id)}
                    onChange={() => toggleDocument(doc.id)}
                    className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded"
                  />
                  <span className="ml-2 text-sm text-gray-700">{doc.filename}</span>
                </label>
              ))}
              {documents.length === 0 && (
                <p className="text-sm text-gray-500">No documents available</p>
              )}
            </div>
            <p className="mt-2 text-xs text-gray-500">
              Leave unchecked to search all documents
            </p>
          </div>
        </div>

        {/* Query & Results Panel */}
        <div className="lg:col-span-2 space-y-6">
          <div className="bg-white shadow rounded-lg p-6">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Ask a Question</h3>

            <div className="space-y-4">
              <textarea
                value={queryText}
                onChange={(e) => setQueryText(e.target.value)}
                placeholder="Enter your question here..."
                rows={4}
                className="block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
              />

              <button
                onClick={handleQuery}
                disabled={loading || !queryText || !selectedConfig}
                className="w-full px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {loading ? 'Processing...' : 'Ask Question'}
              </button>
            </div>
          </div>

          {/* Answer */}
          {response && (
            <div className="bg-white shadow rounded-lg p-6">
              <div className="flex justify-between items-start mb-4">
                <h3 className="text-lg font-medium text-gray-900">Answer</h3>
                <span className="text-sm text-gray-500">
                  {response.response_time_ms.toFixed(0)}ms
                </span>
              </div>

              <div className="prose max-w-none">
                <p className="text-gray-700 whitespace-pre-wrap">{response.answer}</p>
              </div>

              {/* Retrieved Chunks */}
              <div className="mt-6">
                <h4 className="text-md font-medium text-gray-900 mb-3">
                  Sources ({response.retrieved_chunks.length})
                </h4>

                <div className="space-y-3">
                  {response.retrieved_chunks.map((item, idx) => (
                    <div key={item.chunk.id} className="border border-gray-200 rounded-lg p-4">
                      <div className="flex justify-between items-start mb-2">
                        <span className="text-sm font-medium text-gray-700">
                          {item.document_filename}
                        </span>
                        <span className="text-xs bg-primary-100 text-primary-800 px-2 py-1 rounded">
                          Score: {item.score.toFixed(3)}
                        </span>
                      </div>
                      <p className="text-sm text-gray-600 line-clamp-3">
                        {item.chunk.content}
                      </p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Metadata */}
              <div className="mt-4 pt-4 border-t text-sm text-gray-500">
                <div className="flex justify-between">
                  <span>Chunks searched: {response.metadata.num_chunks_searched}</span>
                  <span>Retrieved: {response.metadata.num_retrieved}</span>
                </div>
              </div>
            </div>
          )}

          {/* Query History */}
          {history.length > 1 && (
            <div className="bg-white shadow rounded-lg p-6">
              <h3 className="text-lg font-medium text-gray-900 mb-4">Recent Queries</h3>

              <div className="space-y-3">
                {history.slice(1, 4).map((item, idx) => (
                  <div
                    key={idx}
                    className="border-l-4 border-primary-500 pl-4 py-2 cursor-pointer hover:bg-gray-50"
                    onClick={() => {
                      setQueryText(item.query);
                      setResponse(item.response);
                    }}
                  >
                    <p className="text-sm font-medium text-gray-900">{item.query}</p>
                    <p className="text-xs text-gray-500 mt-1">
                      {item.response.response_time_ms.toFixed(0)}ms
                    </p>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default QueryPage;
