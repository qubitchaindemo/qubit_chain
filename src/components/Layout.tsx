import React from 'react';

interface LayoutProps {
  children: React.ReactNode;
  activeTab: string;
  onTabChange: (tab: string) => void;
}

const Layout: React.FC<LayoutProps> = ({ children, activeTab, onTabChange }) => {
  return (
    <div style={styles.container}>
      <header style={styles.header}>
        <h1 style={styles.title}>Qubit Chain – LN Route Optimizer</h1>
      </header>
      
      <nav style={styles.nav}>
        <button
          style={{
            ...styles.navButton,
            ...(activeTab === 'optimize' ? styles.navButtonActive : {}),
          }}
          onClick={() => onTabChange('optimize')}
        >
          Optimize Route
        </button>
        <button
          style={{
            ...styles.navButton,
            ...(activeTab === 'status' ? styles.navButtonActive : {}),
          }}
          onClick={() => onTabChange('status')}
        >
          Job Status
        </button>
        <button
          style={{
            ...styles.navButton,
            ...(activeTab === 'blockchain' ? styles.navButtonActive : {}),
          }}
          onClick={() => onTabChange('blockchain')}
        >
          Blockchain Explorer
        </button>
      </nav>
      
      <main style={styles.main}>
        {children}
      </main>
    </div>
  );
};

const styles: { [key: string]: React.CSSProperties } = {
  container: {
    minHeight: '100vh',
    backgroundColor: '#f5f5f5',
  },
  header: {
    backgroundColor: '#2c3e50',
    color: 'white',
    padding: '1.5rem',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
  },
  title: {
    margin: 0,
    fontSize: '1.8rem',
    fontWeight: 'bold',
  },
  nav: {
    backgroundColor: 'white',
    padding: '0.5rem 1rem',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
    display: 'flex',
    gap: '0.5rem',
  },
  navButton: {
    padding: '0.75rem 1.5rem',
    border: 'none',
    backgroundColor: 'transparent',
    color: '#555',
    cursor: 'pointer',
    fontSize: '1rem',
    borderRadius: '4px',
    transition: 'all 0.2s',
  },
  navButtonActive: {
    backgroundColor: '#3498db',
    color: 'white',
  },
  main: {
    maxWidth: '1200px',
    margin: '2rem auto',
    padding: '0 1rem',
  },
};

export default Layout;
