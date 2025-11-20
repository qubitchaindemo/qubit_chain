import React, { useState, useEffect } from 'react';
import { getBlocks, type Block } from '../api';

const BlockchainView: React.FC = () => {
  const [blocks, setBlocks] = useState<Block[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadBlocks();
  }, []);

  const loadBlocks = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const data = await getBlocks();
      setBlocks(data);
    } catch (err: any) {
      setError(err.response?.data?.detail || err.message || 'Failed to load blockchain');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div style={styles.container}>
        <div style={styles.loading}>Loading blockchain...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div style={styles.container}>
        <div style={styles.errorBox}>
          <strong>Error:</strong> {error}
          <button onClick={loadBlocks} style={styles.retryButton}>
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <h2 style={styles.title}>Blockchain Explorer</h2>
        <button onClick={loadBlocks} style={styles.refreshButton}>
          Refresh
        </button>
      </div>
      
      <div style={styles.stats}>
        <p><strong>Total Blocks:</strong> {blocks.length}</p>
        <p><strong>Total Transactions:</strong> {blocks.reduce((sum, block) => sum + block.transactions.length, 0)}</p>
      </div>

      {blocks.length === 0 ? (
        <div style={styles.empty}>No blocks in the chain yet.</div>
      ) : (
        <div style={styles.blocksList}>
          {blocks.map((block) => (
            <div key={block.index} style={styles.blockCard}>
              <div style={styles.blockHeader}>
                <h3 style={styles.blockTitle}>Block #{block.index}</h3>
                <span style={styles.blockHash}>{block.hash.substring(0, 16)}...</span>
              </div>
              
              <div style={styles.blockInfo}>
                <p><strong>Timestamp:</strong> {new Date(block.timestamp).toLocaleString()}</p>
                <p><strong>Previous Hash:</strong> <code style={styles.code}>{block.prev_hash.substring(0, 16)}...</code></p>
                <p><strong>Nonce:</strong> {block.nonce}</p>
                <p><strong>Transactions:</strong> {block.transactions.length}</p>
              </div>

              {block.transactions.length > 0 && (
                <div style={styles.transactions}>
                  <h4 style={styles.transactionsTitle}>Transactions:</h4>
                  {block.transactions.map((tx, idx) => (
                    <div key={idx} style={styles.transaction}>
                      <div style={styles.transactionHeader}>
                        <strong>TX #{idx + 1}</strong>
                        <span style={styles.transactionId}>{tx.job_id.substring(0, 8)}...</span>
                      </div>
                      <div style={styles.transactionDetails}>
                        <p><strong>User BSC Address:</strong> <code style={styles.code}>{tx.user_bsc_address.substring(0, 12)}...</code></p>
                        <p><strong>BSC TX Hash:</strong> <code style={styles.code}>{tx.bsc_tx_hash.substring(0, 12)}...</code></p>
                        <p><strong>Amount:</strong> {tx.amount_sats} sats</p>
                        <p><strong>Route:</strong> <span style={styles.route}>{tx.route.join(' → ')}</span></p>
                        <p><strong>Total Fee:</strong> {tx.total_fee_sats} sats</p>
                        <p><strong>Annealer:</strong> {tx.annealer_backend}</p>
                        <p><strong>Timestamp:</strong> {new Date(tx.timestamp).toLocaleString()}</p>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

const styles: { [key: string]: React.CSSProperties } = {
  container: {
    backgroundColor: 'white',
    padding: '2rem',
    borderRadius: '8px',
    boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
  },
  header: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '1.5rem',
  },
  title: {
    margin: 0,
    color: '#2c3e50',
  },
  refreshButton: {
    padding: '0.5rem 1rem',
    backgroundColor: '#3498db',
    color: 'white',
    border: 'none',
    borderRadius: '4px',
    cursor: 'pointer',
    fontSize: '0.9rem',
  },
  stats: {
    backgroundColor: '#f0f0f0',
    padding: '1rem',
    borderRadius: '4px',
    marginBottom: '2rem',
    display: 'flex',
    gap: '2rem',
  },
  loading: {
    textAlign: 'center',
    padding: '2rem',
    color: '#666',
  },
  empty: {
    textAlign: 'center',
    padding: '2rem',
    color: '#999',
  },
  errorBox: {
    padding: '1rem',
    backgroundColor: '#fee',
    border: '1px solid #e74c3c',
    borderRadius: '4px',
    color: '#c0392b',
  },
  retryButton: {
    marginLeft: '1rem',
    padding: '0.5rem 1rem',
    backgroundColor: '#e74c3c',
    color: 'white',
    border: 'none',
    borderRadius: '4px',
    cursor: 'pointer',
  },
  blocksList: {
    display: 'flex',
    flexDirection: 'column',
    gap: '1.5rem',
  },
  blockCard: {
    border: '1px solid #ddd',
    borderRadius: '8px',
    padding: '1.5rem',
    backgroundColor: '#fafafa',
  },
  blockHeader: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '1rem',
    paddingBottom: '0.75rem',
    borderBottom: '2px solid #3498db',
  },
  blockTitle: {
    margin: 0,
    color: '#2c3e50',
  },
  blockHash: {
    fontFamily: 'monospace',
    fontSize: '0.9rem',
    color: '#7f8c8d',
  },
  blockInfo: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
    gap: '0.5rem',
    marginBottom: '1rem',
    fontSize: '0.9rem',
  },
  transactions: {
    marginTop: '1rem',
    paddingTop: '1rem',
    borderTop: '1px solid #ddd',
  },
  transactionsTitle: {
    marginTop: 0,
    marginBottom: '1rem',
    color: '#2c3e50',
  },
  transaction: {
    backgroundColor: 'white',
    padding: '1rem',
    borderRadius: '4px',
    marginBottom: '1rem',
    border: '1px solid #e0e0e0',
  },
  transactionHeader: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '0.75rem',
    paddingBottom: '0.5rem',
    borderBottom: '1px solid #eee',
  },
  transactionId: {
    fontFamily: 'monospace',
    fontSize: '0.85rem',
    color: '#7f8c8d',
  },
  transactionDetails: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))',
    gap: '0.5rem',
    fontSize: '0.9rem',
  },
  route: {
    color: '#27ae60',
    fontWeight: 'bold',
    fontFamily: 'monospace',
  },
  code: {
    backgroundColor: '#f0f0f0',
    padding: '0.1rem 0.3rem',
    borderRadius: '3px',
    fontFamily: 'monospace',
    fontSize: '0.85em',
  },
};

export default BlockchainView;
