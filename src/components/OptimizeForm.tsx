import React, { useState, useEffect } from 'react';
import { optimizeRoute, getPublicConfig, type OptimizationRequest, type OptimizationJob, type PublicConfig } from '../api';

const OptimizeForm: React.FC = () => {
  const [config, setConfig] = useState<PublicConfig | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<OptimizationJob | null>(null);
  
  const [formData, setFormData] = useState<OptimizationRequest>({
    ln_invoice: '',
    amount_sats: 100000,
    source_node: 'A',
    target_node: 'H',
    bsc_tx_hash: '',
  });

  // Available nodes from the backend graph
  const nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'];

  useEffect(() => {
    // Load public config on mount
    getPublicConfig()
      .then(setConfig)
      .catch((err) => console.error('Failed to load config:', err));
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setResult(null);

    try {
      const job = await optimizeRoute(formData);
      setResult(job);
    } catch (error: any) {
      setResult({
        id: '',
        status: 'failed',
        error_message: error.response?.data?.detail || error.message || 'Unknown error',
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.title}>Optimize Lightning Route</h2>
      
      {config && (
        <div style={styles.infoBox}>
          <h3 style={styles.infoTitle}>Payment Instructions</h3>
          <p><strong>Send BSC20 Token:</strong> {config.min_payment_amount / 1e18} {config.token_symbol}</p>
          <p><strong>To Address:</strong> <code style={styles.code}>{config.project_bsc_receive_address}</code></p>
          <p><strong>Network:</strong> BSC (Binance Smart Chain)</p>
          <p style={styles.infoText}>
            After sending the payment, copy the transaction hash and paste it in the form below.
          </p>
        </div>
      )}

      <form onSubmit={handleSubmit} style={styles.form}>
        <div style={styles.formGroup}>
          <label style={styles.label}>
            LN Invoice:
            <textarea
              value={formData.ln_invoice}
              onChange={(e) => setFormData({ ...formData, ln_invoice: e.target.value })}
              style={styles.textarea}
              placeholder="lnbc1..."
              required
            />
          </label>
        </div>

        <div style={styles.formGroup}>
          <label style={styles.label}>
            Amount (sats):
            <input
              type="number"
              value={formData.amount_sats}
              onChange={(e) => setFormData({ ...formData, amount_sats: parseInt(e.target.value) })}
              style={styles.input}
              required
              min="1"
            />
          </label>
        </div>

        <div style={styles.formRow}>
          <div style={styles.formGroup}>
            <label style={styles.label}>
              Source Node:
              <select
                value={formData.source_node}
                onChange={(e) => setFormData({ ...formData, source_node: e.target.value })}
                style={styles.select}
                required
              >
                {nodes.map((node) => (
                  <option key={node} value={node}>
                    {node}
                  </option>
                ))}
              </select>
            </label>
          </div>

          <div style={styles.formGroup}>
            <label style={styles.label}>
              Target Node:
              <select
                value={formData.target_node}
                onChange={(e) => setFormData({ ...formData, target_node: e.target.value })}
                style={styles.select}
                required
              >
                {nodes.map((node) => (
                  <option key={node} value={node}>
                    {node}
                  </option>
                ))}
              </select>
            </label>
          </div>
        </div>

        <div style={styles.formGroup}>
          <label style={styles.label}>
            BSC20 Payment Transaction Hash:
            <input
              type="text"
              value={formData.bsc_tx_hash}
              onChange={(e) => setFormData({ ...formData, bsc_tx_hash: e.target.value })}
              style={styles.input}
              placeholder="0x..."
              required
            />
          </label>
        </div>

        <button type="submit" disabled={loading} style={styles.submitButton}>
          {loading ? 'Optimizing...' : 'Optimize Route'}
        </button>
      </form>

      {result && (
        <div style={styles.resultBox}>
          <h3 style={styles.resultTitle}>Result</h3>
          <p><strong>Status:</strong> <span style={result.status === 'succeeded' ? styles.success : styles.error}>{result.status}</span></p>
          
          {result.id && <p><strong>Job ID:</strong> <code style={styles.code}>{result.id}</code></p>}
          
          {result.route && result.route.length > 0 && (
            <div>
              <p><strong>Route:</strong></p>
              <p style={styles.route}>{result.route.join(' → ')}</p>
            </div>
          )}
          
          {result.total_fee_sats !== undefined && (
            <p><strong>Total Fee:</strong> {result.total_fee_sats} sats</p>
          )}
          
          {result.error_message && (
            <div style={styles.errorBox}>
              <strong>Error:</strong> {result.error_message}
            </div>
          )}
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
  title: {
    marginTop: 0,
    marginBottom: '1.5rem',
    color: '#2c3e50',
  },
  infoBox: {
    backgroundColor: '#e8f4f8',
    padding: '1rem',
    borderRadius: '4px',
    marginBottom: '2rem',
    border: '1px solid #3498db',
  },
  infoTitle: {
    marginTop: 0,
    fontSize: '1.1rem',
    color: '#2980b9',
  },
  infoText: {
    marginBottom: 0,
    fontSize: '0.9rem',
  },
  form: {
    display: 'flex',
    flexDirection: 'column',
    gap: '1.5rem',
  },
  formRow: {
    display: 'grid',
    gridTemplateColumns: '1fr 1fr',
    gap: '1rem',
  },
  formGroup: {
    display: 'flex',
    flexDirection: 'column',
  },
  label: {
    marginBottom: '0.5rem',
    fontWeight: '500',
    color: '#333',
  },
  input: {
    padding: '0.75rem',
    border: '1px solid #ddd',
    borderRadius: '4px',
    fontSize: '1rem',
  },
  textarea: {
    padding: '0.75rem',
    border: '1px solid #ddd',
    borderRadius: '4px',
    fontSize: '1rem',
    minHeight: '80px',
    fontFamily: 'monospace',
    resize: 'vertical',
  },
  select: {
    padding: '0.75rem',
    border: '1px solid #ddd',
    borderRadius: '4px',
    fontSize: '1rem',
  },
  submitButton: {
    padding: '1rem',
    backgroundColor: '#3498db',
    color: 'white',
    border: 'none',
    borderRadius: '4px',
    fontSize: '1rem',
    cursor: 'pointer',
    fontWeight: 'bold',
    transition: 'background-color 0.2s',
  },
  resultBox: {
    marginTop: '2rem',
    padding: '1.5rem',
    backgroundColor: '#f9f9f9',
    borderRadius: '4px',
    border: '1px solid #ddd',
  },
  resultTitle: {
    marginTop: 0,
    color: '#2c3e50',
  },
  route: {
    fontSize: '1.2rem',
    fontWeight: 'bold',
    color: '#27ae60',
    padding: '0.5rem',
    backgroundColor: 'white',
    borderRadius: '4px',
    fontFamily: 'monospace',
  },
  success: {
    color: '#27ae60',
    fontWeight: 'bold',
  },
  error: {
    color: '#e74c3c',
    fontWeight: 'bold',
  },
  errorBox: {
    marginTop: '1rem',
    padding: '1rem',
    backgroundColor: '#fee',
    border: '1px solid #e74c3c',
    borderRadius: '4px',
    color: '#c0392b',
  },
  code: {
    backgroundColor: '#f0f0f0',
    padding: '0.2rem 0.4rem',
    borderRadius: '3px',
    fontFamily: 'monospace',
    fontSize: '0.9em',
  },
};

export default OptimizeForm;
