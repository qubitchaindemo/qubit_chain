import React, { useState } from 'react';
import Layout from './components/Layout';
import OptimizeForm from './components/OptimizeForm';
import JobStatus from './components/JobStatus';
import BlockchainView from './components/BlockchainView';

const App: React.FC = () => {
  const [activeTab, setActiveTab] = useState('optimize');

  const renderContent = () => {
    switch (activeTab) {
      case 'optimize':
        return <OptimizeForm />;
      case 'status':
        return <JobStatus />;
      case 'blockchain':
        return <BlockchainView />;
      default:
        return <OptimizeForm />;
    }
  };

  return (
    <Layout activeTab={activeTab} onTabChange={setActiveTab}>
      {renderContent()}
    </Layout>
  );
};

export default App;
