import React, { useState, useEffect } from 'react';
import { compareConfigs, getConfigs } from '../services/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

function ComparePage() {
  const [configs, setConfigs] = useState([]);
  const [selectedConfigs, setSelectedConfigs] = useState([]);
  const [queryText, setQueryText] = useState('');
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);

  useEffect(() => {
    loadConfigs();
  }, []);

  const loadConfigs = async () => {
    try {
      const data = await getConfigs();
      setConfigs(data);
      if (data.length >= 2) {
        setSelectedConfigs([data[0].id, data[1].id]);
      } else if (data.length === 1) {
        setSelectedConfigs([data[0].id]);
      }
    } catch (error) {
      console.error('Error loading configs:', error);
    }
  };

  const handleCompare = async () => {
    if (!queryText || selectedConfigs.length === 0) return;

    setLoading(true);
    try {
      const result = await compareConfigs({
        query: queryText,
        config_ids: selectedConfigs,
        document_ids: null
      });

      setResults(result);
    } catch (error) {
      console.error('Error comparing:', error);
      alert('Error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const toggleConfig = (configId) => {
    if (selectedConfigs.includes(configId)) {
      setSelectedConfigs(selectedConfigs.filter(id => id !== configId));
    } else {
      setSelectedConfigs([...selectedConfigs, configId]);
    }
  };

  const getChartData = () => {
    if (!results) return [];

    return results.results.map(result => ({
      name: result.config_name,
      responseTime: result.response.response_time_ms,
      chunksRetrieved: result.response.retrieved_chunks.length,
      avgScore: result.response.retrieved_chunks.reduce((sum, chunk) => sum + chunk.score, 0) /
                result.response.retrieved_chunks.length
    }));
  };

  return (
    <div className="px-4 sm:px-0">
      <h2 className="text-2xl font-bold text-gray-900">Compare Configurations</h2>
      <p className="mt-1 text-sm text-gray-500">
        Compare different RAG strategies side-by-side
      </p>

      <div className="mt-6 space-y-6">
        {/* Configuration Selection */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Select Configurations to Compare</h3>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {configs.map(config => (
              <label
                key={config.id}
                className={`relative flex items-start p-4 border rounded-lg cursor-pointer ${
                  selectedConfigs.includes(config.id)
                    ? 'border-primary-500 bg-primary-50'
                    : 'border-gray-300'
                }`}
              >
                <input
                  type="checkbox"
                  checked={selectedConfigs.includes(config.id)}
                  onChange={() => toggleConfig(config.id)}
                  className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded mt-1"
                />
                <div className="ml-3">
                  <span className="block text-sm font-medium text-gray-900">
                    {config.name}
                  </span>
                  <span className="block text-xs text-gray-500 mt-1">
                    {config.chunking.strategy} / {config.retrieval.method}
                  </span>
                </div>
              </label>
            ))}
          </div>

          {configs.length === 0 && (
            <p className="text-sm text-gray-500">No configurations available. Create some first.</p>
          )}
        </div>

        {/* Query Input */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Test Query</h3>

          <div className="space-y-4">
            <textarea
              value={queryText}
              onChange={(e) => setQueryText(e.target.value)}
              placeholder="Enter a question to compare across configurations..."
              rows={4}
              className="block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
            />

            <button
              onClick={handleCompare}
              disabled={loading || !queryText || selectedConfigs.length === 0}
              className="w-full px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Comparing...' : `Compare ${selectedConfigs.length} Configurations`}
            </button>
          </div>
        </div>

        {/* Results */}
        {results && (
          <>
            {/* Performance Metrics */}
            <div className="bg-white shadow rounded-lg p-6">
              <h3 className="text-lg font-medium text-gray-900 mb-4">Performance Comparison</h3>

              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={getChartData()}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip />
                  <Legend />
                  <Bar dataKey="responseTime" fill="#0ea5e9" name="Response Time (ms)" />
                </BarChart>
              </ResponsiveContainer>

              <div className="mt-6 grid grid-cols-3 gap-4">
                {results.results.map(result => (
                  <div key={result.config_id} className="text-center">
                    <p className="text-sm font-medium text-gray-900">{result.config_name}</p>
                    <p className="text-2xl font-bold text-primary-600 mt-2">
                      {result.response.response_time_ms.toFixed(0)}ms
                    </p>
                    <p className="text-xs text-gray-500 mt-1">
                      Avg Score: {(result.response.retrieved_chunks.reduce((sum, chunk) => sum + chunk.score, 0) /
                        result.response.retrieved_chunks.length).toFixed(3)}
                    </p>
                  </div>
                ))}
              </div>
            </div>

            {/* Side-by-Side Answers */}
            <div className="bg-white shadow rounded-lg p-6">
              <h3 className="text-lg font-medium text-gray-900 mb-4">Answers Comparison</h3>

              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                {results.results.map(result => (
                  <div key={result.config_id} className="border border-gray-200 rounded-lg p-4">
                    <div className="flex justify-between items-start mb-3">
                      <h4 className="text-md font-medium text-gray-900">{result.config_name}</h4>
                      <span className="text-xs bg-primary-100 text-primary-800 px-2 py-1 rounded">
                        {result.response.response_time_ms.toFixed(0)}ms
                      </span>
                    </div>

                    <div className="prose max-w-none text-sm">
                      <p className="text-gray-700 whitespace-pre-wrap">{result.response.answer}</p>
                    </div>

                    <div className="mt-4 pt-4 border-t">
                      <p className="text-xs font-medium text-gray-700 mb-2">
                        Top Sources ({result.response.retrieved_chunks.length}):
                      </p>
                      <div className="space-y-2">
                        {result.response.retrieved_chunks.slice(0, 2).map((chunk, idx) => (
                          <div key={chunk.chunk.id} className="bg-gray-50 p-2 rounded text-xs">
                            <div className="flex justify-between mb-1">
                              <span className="font-medium">{chunk.document_filename}</span>
                              <span className="text-gray-500">Score: {chunk.score.toFixed(3)}</span>
                            </div>
                            <p className="text-gray-600 line-clamp-2">{chunk.chunk.content}</p>
                          </div>
                        ))}
                      </div>
                    </div>

                    <div className="mt-3 text-xs text-gray-500">
                      <p>Strategy: {result.response.config_used.chunking.strategy} + {result.response.config_used.retrieval.method}</p>
                      <p>Model: {result.response.config_used.llm_model}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Summary */}
            <div className="bg-white shadow rounded-lg p-6">
              <h3 className="text-lg font-medium text-gray-900 mb-4">Summary</h3>

              <div className="space-y-3">
                <div className="flex justify-between items-center">
                  <span className="text-sm text-gray-700">Total Comparison Time:</span>
                  <span className="text-sm font-medium">{results.total_time_ms.toFixed(0)}ms</span>
                </div>

                <div className="flex justify-between items-center">
                  <span className="text-sm text-gray-700">Fastest Configuration:</span>
                  <span className="text-sm font-medium text-green-600">
                    {results.results.reduce((min, result) =>
                      result.response.response_time_ms < min.response.response_time_ms ? result : min
                    ).config_name}
                  </span>
                </div>

                <div className="flex justify-between items-center">
                  <span className="text-sm text-gray-700">Highest Avg Score:</span>
                  <span className="text-sm font-medium text-blue-600">
                    {results.results.reduce((max, result) => {
                      const avgScore = result.response.retrieved_chunks.reduce((sum, chunk) => sum + chunk.score, 0) /
                        result.response.retrieved_chunks.length;
                      const maxAvgScore = max.response.retrieved_chunks.reduce((sum, chunk) => sum + chunk.score, 0) /
                        max.response.retrieved_chunks.length;
                      return avgScore > maxAvgScore ? result : max;
                    }).config_name}
                  </span>
                </div>
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
}

export default ComparePage;
