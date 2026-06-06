import React, { useState, useEffect } from 'react';
import { getConfigs, getChunks, getDocuments } from '../services/api';

function ChunksPage() {
  const [configs, setConfigs] = useState([]);
  const [documents, setDocuments] = useState({});
  const [selectedConfigId, setSelectedConfigId] = useState('');
  const [chunks, setChunks] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedDocFilter, setSelectedDocFilter] = useState('all');

  useEffect(() => {
    loadConfigs();
    loadDocuments();
  }, []);

  const loadConfigs = async () => {
    try {
      const configsList = await getConfigs();
      setConfigs(configsList);
      if (configsList.length > 0) {
        setSelectedConfigId(configsList[0].id);
      }
    } catch (error) {
      console.error('Error loading configs:', error);
    }
  };

  const loadDocuments = async () => {
    try {
      const docsList = await getDocuments();
      const docsMap = {};
      docsList.forEach(doc => {
        docsMap[doc.id] = doc;
      });
      setDocuments(docsMap);
    } catch (error) {
      console.error('Error loading documents:', error);
    }
  };

  const loadChunks = async () => {
    if (!selectedConfigId) return;

    setLoading(true);
    setError(null);
    try {
      const chunksData = await getChunks(selectedConfigId);
      setChunks(chunksData || []);
    } catch (error) {
      console.error('Error loading chunks:', error);
      setError(error.response?.data?.detail || 'Failed to load chunks. Make sure the index is built.');
      setChunks([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (selectedConfigId) {
      loadChunks();
    }
  }, [selectedConfigId]);

  const getDocumentName = (docId) => {
    return documents[docId]?.filename || 'Unknown Document';
  };

  const filteredChunks = chunks.filter(chunk => {
    const matchesSearch = searchTerm === '' ||
      chunk.content.toLowerCase().includes(searchTerm.toLowerCase()) ||
      getDocumentName(chunk.document_id).toLowerCase().includes(searchTerm.toLowerCase());

    const matchesDoc = selectedDocFilter === 'all' || chunk.document_id === selectedDocFilter;

    return matchesSearch && matchesDoc;
  });

  const uniqueDocuments = [...new Set(chunks.map(c => c.document_id))];

  return (
    <div className="px-4 sm:px-0">
      <div className="sm:flex sm:items-center sm:justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Chunks Explorer</h2>
          <p className="mt-1 text-sm text-gray-500">
            View and explore document chunks for each configuration
          </p>
        </div>
      </div>

      {/* Configuration Selector */}
      <div className="mt-6 bg-white shadow rounded-lg p-6">
        <div className="grid grid-cols-1 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Select Configuration
            </label>
            <select
              value={selectedConfigId}
              onChange={(e) => setSelectedConfigId(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-primary-500 focus:border-primary-500"
            >
              {configs.length === 0 ? (
                <option value="">No configurations available</option>
              ) : (
                configs.map((config) => (
                  <option key={config.id} value={config.id}>
                    {config.name}
                  </option>
                ))
              )}
            </select>
          </div>
        </div>
      </div>

      {/* Filters */}
      {chunks.length > 0 && (
        <div className="mt-6 bg-white shadow rounded-lg p-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Search Content
              </label>
              <input
                type="text"
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                placeholder="Search in chunks..."
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-primary-500 focus:border-primary-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Filter by Document
              </label>
              <select
                value={selectedDocFilter}
                onChange={(e) => setSelectedDocFilter(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-primary-500 focus:border-primary-500"
              >
                <option value="all">All Documents</option>
                {uniqueDocuments.map((docId) => (
                  <option key={docId} value={docId}>
                    {getDocumentName(docId)}
                  </option>
                ))}
              </select>
            </div>
          </div>
        </div>
      )}

      {/* Chunks Display */}
      <div className="mt-6">
        {loading ? (
          <div className="bg-white shadow rounded-lg p-6 text-center">
            <p className="text-gray-500">Loading chunks...</p>
          </div>
        ) : error ? (
          <div className="bg-red-50 border border-red-200 rounded-lg p-6">
            <p className="text-red-700">{error}</p>
          </div>
        ) : chunks.length === 0 ? (
          <div className="bg-white shadow rounded-lg p-6 text-center">
            <p className="text-gray-500">
              No chunks available. Please build an index for this configuration first.
            </p>
          </div>
        ) : (
          <div className="space-y-4">
            <div className="bg-white shadow rounded-lg p-4">
              <div className="flex justify-between items-center">
                <p className="text-sm text-gray-600">
                  Showing {filteredChunks.length} of {chunks.length} chunks
                </p>
                <p className="text-sm text-gray-600">
                  {uniqueDocuments.length} document(s)
                </p>
              </div>
            </div>

            <div className="space-y-3">
              {filteredChunks.map((chunk, index) => (
                <div
                  key={chunk.id || index}
                  className="bg-white shadow rounded-lg p-6 hover:shadow-md transition-shadow"
                >
                  <div className="flex justify-between items-start mb-3">
                    <div className="flex-1">
                      <h3 className="text-sm font-medium text-gray-900">
                        Chunk {chunk.chunk_index + 1}
                      </h3>
                      <p className="text-xs text-gray-500 mt-1">
                        Document: {getDocumentName(chunk.document_id)}
                      </p>
                    </div>
                    <div className="text-right">
                      <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-primary-100 text-primary-800">
                        {chunk.content.length} chars
                      </span>
                    </div>
                  </div>

                  <div className="mt-3">
                    <p className="text-sm text-gray-700 whitespace-pre-wrap break-words">
                      {chunk.content}
                    </p>
                  </div>

                  {chunk.metadata && Object.keys(chunk.metadata).length > 0 && (
                    <div className="mt-4 pt-3 border-t border-gray-200">
                      <p className="text-xs font-medium text-gray-500 mb-2">Metadata:</p>
                      <div className="flex flex-wrap gap-2">
                        {Object.entries(chunk.metadata).map(([key, value]) => (
                          <span
                            key={key}
                            className="inline-flex items-center px-2 py-1 rounded text-xs bg-gray-100 text-gray-700"
                          >
                            <span className="font-medium">{key}:</span>
                            <span className="ml-1">{String(value)}</span>
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default ChunksPage;
