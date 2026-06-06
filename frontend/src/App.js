import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import DocumentsPage from './pages/DocumentsPage';
import ConfigurationsPage from './pages/ConfigurationsPage';
import QueryPage from './pages/QueryPage';
import ComparePage from './pages/ComparePage';
import ChunksPage from './pages/ChunksPage';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        {/* Navigation */}
        <nav className="bg-white shadow-lg">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex">
                <div className="flex-shrink-0 flex items-center">
                  <h1 className="text-2xl font-bold text-primary-600">
                    RAG Explorer
                  </h1>
                </div>
                <div className="hidden sm:ml-6 sm:flex sm:space-x-8">
                  <Link
                    to="/"
                    className="border-transparent text-gray-500 hover:border-primary-500 hover:text-gray-700 inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium"
                  >
                    Documents
                  </Link>
                  <Link
                    to="/configurations"
                    className="border-transparent text-gray-500 hover:border-primary-500 hover:text-gray-700 inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium"
                  >
                    Configurations
                  </Link>
                  <Link
                    to="/query"
                    className="border-transparent text-gray-500 hover:border-primary-500 hover:text-gray-700 inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium"
                  >
                    Query & Test
                  </Link>
                  <Link
                    to="/compare"
                    className="border-transparent text-gray-500 hover:border-primary-500 hover:text-gray-700 inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium"
                  >
                    Compare
                  </Link>
                  <Link
                    to="/chunks"
                    className="border-transparent text-gray-500 hover:border-primary-500 hover:text-gray-700 inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium"
                  >
                    Chunks
                  </Link>
                </div>
              </div>
            </div>
          </div>
        </nav>

        {/* Main Content */}
        <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <Routes>
            <Route path="/" element={<DocumentsPage />} />
            <Route path="/configurations" element={<ConfigurationsPage />} />
            <Route path="/query" element={<QueryPage />} />
            <Route path="/compare" element={<ComparePage />} />
            <Route path="/chunks" element={<ChunksPage />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
