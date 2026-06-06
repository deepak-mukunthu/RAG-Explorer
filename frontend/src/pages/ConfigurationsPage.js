import React, { useState, useEffect } from 'react';
import { createConfig, getConfigs, deleteConfig, buildIndex, getDocuments } from '../services/api';

function ConfigurationsPage() {
  const [configs, setConfigs] = useState([]);
  const [documents, setDocuments] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [building, setBuilding] = useState({});
  const [newConfig, setNewConfig] = useState({
    name: '',
    description: '',
    chunking: {
      strategy: 'recursive',
      chunk_size: 1000,
      chunk_overlap: 200
    },
    embedding: {
      model: 'openai-ada-002'
    },
    retrieval: {
      method: 'vector_similarity',
      top_k: 5,
      similarity_threshold: 0.7,
      alpha: 0.5
    },
    indexing: {
      index_type: 'faiss'
    },
    llm_model: 'gpt-3.5-turbo'
  });

  useEffect(() => {
    loadConfigs();
    loadDocuments();
  }, []);

  const loadConfigs = async () => {
    try {
      const data = await getConfigs();
      setConfigs(data);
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

  const handleCreate = async () => {
    try {
      await createConfig(newConfig);
      setShowModal(false);
      setNewConfig({
        name: '',
        description: '',
        chunking: { strategy: 'recursive', chunk_size: 1000, chunk_overlap: 200 },
        embedding: { model: 'openai-ada-002' },
        retrieval: { method: 'vector_similarity', top_k: 5, similarity_threshold: 0.7, alpha: 0.5 },
        indexing: { index_type: 'faiss' },
        llm_model: 'gpt-3.5-turbo'
      });
      await loadConfigs();
    } catch (error) {
      console.error('Error creating config:', error);
      alert('Error creating configuration: ' + error.message);
    }
  };

  const handleDelete = async (configId) => {
    if (!window.confirm('Are you sure you want to delete this configuration?')) return;
    try {
      await deleteConfig(configId);
      await loadConfigs();
    } catch (error) {
      console.error('Error deleting config:', error);
      alert('Error deleting configuration: ' + error.message);
    }
  };

  const handleBuildIndex = async (configId) => {
    setBuilding({ ...building, [configId]: true });
    try {
      await buildIndex(configId, null);
      alert('Index built successfully!');
    } catch (error) {
      console.error('Error building index:', error);
      alert('Error building index: ' + error.message);
    } finally {
      setBuilding({ ...building, [configId]: false });
    }
  };

  return (
    <div className="px-4 sm:px-0">
      <div className="sm:flex sm:items-center sm:justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">RAG Configurations</h2>
          <p className="mt-1 text-sm text-gray-500">
            Create and manage different RAG strategy configurations
          </p>
        </div>
        <button
          onClick={() => setShowModal(true)}
          className="mt-4 sm:mt-0 px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
        >
          Create Configuration
        </button>
      </div>

      {/* Configurations Grid */}
      <div className="mt-6 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
        {configs.length === 0 ? (
          <div className="col-span-full bg-white shadow rounded-lg p-6 text-center">
            <p className="text-gray-500">No configurations yet. Create your first configuration to get started.</p>
          </div>
        ) : (
          configs.map((config) => (
            <div key={config.id} className="bg-white shadow rounded-lg p-6">
              <div className="flex justify-between items-start">
                <h3 className="text-lg font-medium text-gray-900">{config.name}</h3>
                <button
                  onClick={() => handleDelete(config.id)}
                  className="text-red-600 hover:text-red-900 text-sm"
                >
                  Delete
                </button>
              </div>

              {config.description && (
                <p className="mt-2 text-sm text-gray-500">{config.description}</p>
              )}

              <div className="mt-4 space-y-2">
                <div className="flex justify-between text-sm">
                  <span className="text-gray-500">Chunking:</span>
                  <span className="font-medium">{config.chunking.strategy}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-500">Chunk Size:</span>
                  <span className="font-medium">{config.chunking.chunk_size}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-500">Embedding:</span>
                  <span className="font-medium">{config.embedding.model}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-500">Retrieval:</span>
                  <span className="font-medium">{config.retrieval.method}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-500">Index Type:</span>
                  <span className="font-medium">{config.indexing.index_type}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-500">LLM:</span>
                  <span className="font-medium">{config.llm_model}</span>
                </div>
              </div>

              <button
                onClick={() => handleBuildIndex(config.id)}
                disabled={building[config.id] || documents.length === 0}
                className="mt-4 w-full px-4 py-2 bg-primary-100 text-primary-700 rounded-md hover:bg-primary-200 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {building[config.id] ? 'Building...' : 'Build Index'}
              </button>
            </div>
          ))
        )}
      </div>

      {/* Create Configuration Modal */}
      {showModal && (
        <div className="fixed z-10 inset-0 overflow-y-auto">
          <div className="flex items-center justify-center min-h-screen px-4">
            <div className="fixed inset-0 bg-gray-500 bg-opacity-75" onClick={() => setShowModal(false)}></div>

            <div className="relative bg-white rounded-lg max-w-2xl w-full p-6 z-20">
              <h3 className="text-lg font-medium text-gray-900 mb-4">Create Configuration</h3>

              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700">Name</label>
                  <input
                    type="text"
                    value={newConfig.name}
                    onChange={(e) => setNewConfig({ ...newConfig, name: e.target.value })}
                    className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700">Description</label>
                  <textarea
                    value={newConfig.description}
                    onChange={(e) => setNewConfig({ ...newConfig, description: e.target.value })}
                    rows={2}
                    className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                  />
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700">Chunking Strategy</label>
                    <select
                      value={newConfig.chunking.strategy}
                      onChange={(e) => setNewConfig({
                        ...newConfig,
                        chunking: { ...newConfig.chunking, strategy: e.target.value }
                      })}
                      className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                    >
                      <option value="fixed_size">Fixed Size</option>
                      <option value="recursive">Recursive</option>
                      <option value="semantic">Semantic</option>
                      <option value="sentence">Sentence</option>
                    </select>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700">Chunk Size</label>
                    <input
                      type="number"
                      value={newConfig.chunking.chunk_size}
                      onChange={(e) => setNewConfig({
                        ...newConfig,
                        chunking: { ...newConfig.chunking, chunk_size: parseInt(e.target.value) }
                      })}
                      className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                    />
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700">Embedding Model</label>
                    <select
                      value={newConfig.embedding.model}
                      onChange={(e) => setNewConfig({
                        ...newConfig,
                        embedding: { model: e.target.value }
                      })}
                      className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                    >
                      <option value="openai-ada-002">OpenAI Ada-002</option>
                      <option value="text-embedding-3-small">OpenAI Small</option>
                      <option value="text-embedding-3-large">OpenAI Large</option>
                      <option value="sentence-transformers/all-MiniLM-L6-v2">Sentence Transformer Mini</option>
                      <option value="sentence-transformers/all-mpnet-base-v2">Sentence Transformer Base</option>
                    </select>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700">Retrieval Method</label>
                    <select
                      value={newConfig.retrieval.method}
                      onChange={(e) => setNewConfig({
                        ...newConfig,
                        retrieval: { ...newConfig.retrieval, method: e.target.value }
                      })}
                      className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                    >
                      <option value="vector_similarity">Vector Similarity</option>
                      <option value="bm25">BM25</option>
                      <option value="hybrid">Hybrid</option>
                      <option value="rerank">Rerank</option>
                    </select>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700">Top K</label>
                    <input
                      type="number"
                      value={newConfig.retrieval.top_k}
                      onChange={(e) => setNewConfig({
                        ...newConfig,
                        retrieval: { ...newConfig.retrieval, top_k: parseInt(e.target.value) }
                      })}
                      className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                    />
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700">Index Type</label>
                    <select
                      value={newConfig.indexing.index_type}
                      onChange={(e) => setNewConfig({
                        ...newConfig,
                        indexing: { index_type: e.target.value }
                      })}
                      className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                    >
                      <option value="faiss">FAISS</option>
                      <option value="chroma">ChromaDB</option>
                      <option value="in_memory">In-Memory</option>
                    </select>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700">LLM Model</label>
                    <select
                      value={newConfig.llm_model}
                      onChange={(e) => setNewConfig({ ...newConfig, llm_model: e.target.value })}
                      className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm px-3 py-2 border"
                    >
                      <option value="gpt-3.5-turbo">GPT-3.5 Turbo</option>
                      <option value="gpt-4-turbo-preview">GPT-4 Turbo</option>
                      <option value="claude-3-opus-20240229">Claude 3 Opus</option>
                      <option value="claude-3-5-sonnet-20241022">Claude 3.5 Sonnet</option>
                    </select>
                  </div>
                </div>
              </div>

              <div className="mt-6 flex justify-end space-x-3">
                <button
                  onClick={() => setShowModal(false)}
                  className="px-4 py-2 border border-gray-300 rounded-md text-gray-700 hover:bg-gray-50"
                >
                  Cancel
                </button>
                <button
                  onClick={handleCreate}
                  disabled={!newConfig.name}
                  className="px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700 disabled:opacity-50"
                >
                  Create
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default ConfigurationsPage;
