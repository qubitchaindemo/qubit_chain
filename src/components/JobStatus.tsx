import React, { useState } from 'react';
import { getJob, type OptimizationJob } from '../api';

const JobStatus: React.FC = () => {
  const [jobId, setJobId] = useState('');
  const [loading, setLoading] = useState(false);
  const [job, setJob] = useState<OptimizationJob | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleFetch = async () => {
    if (!jobId.trim()) {
      setError('Please enter a job ID');
      return;
    }

    setLoading(true);
    setError(null);
    setJob(null);

    try {
      const result = await getJob(jobId.trim());
      setJob(result);
    } catch (err: any) {
      setError(err.response?.data?.detail || err.message || 'Failed to fetch job');
      setJob(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.title}>Check Job Status</h2>
      
      <div style={styles.form}>
        <div style={styles.formGroup}>
          <label style={styles.label}>
            Job ID:
            <input
              type="text"
              value={jobId}
              onChange={(e) => setJobId(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleFetch()}
              style={styles.input}
              placeholder="Enter job ID..."
            />
          </label>
        </div>
        
        <button onClick={handleFetch} disabled={loading} style={styles.button}>
          {loading ? 'Fetching...' : 'Fetch Status'}
        </button>
      </div>

      {error && (
        <div style={styles.errorBox}>
          <strong>Error:</strong> {error}
        </div>
      )}

      {job && (
        <div style={styles.jobBox}>
          <h3 style={styles.jobTitle}>Job Details</h3>
          
          <div style={styles.jobInfo}>
            <p><strong>Job ID:</strong> <code style={styles.code}>{job.id}</code></p>
            <p>
              <strong>Status:</strong>{' '}
              <span style={job.status === 'succeeded' ? styles.success : job.status === 'failed' ? styles.error : styles.pending}>
                {job.status.toUpperCase()}
              </span>
            </p>
            
            {job.created_at && (
              <p><strong>Created:</strong> {new Date(job.created_at).toLocaleString()}</p>
            )}
            
            {job.updated_at && (
              <p><strong>Updated:</strong> {new Date(job.updated_at).toLocaleString()}</p>
            )}
            
            {job.route && job.route.length > 0 && (
              <div>
                <p><strong>Route:</strong></p>
                <p style={styles.route}>{job.route.join(' → ')}</p>
              </div>
            )}
            
            {job.total_fee_sats !== undefined && (
              <p><strong>Total Fee:</strong> {job.total_fee_sats} sats</p>
            )}
            
            {job.error_message && (
              <div style={styles.errorBox}>
                <strong>Error Message:</strong> {job.error_message}
              </div>
            )}
          </div>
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
  form: {
    display: 'flex',
    gap: '1rem',
    marginBottom: '2rem',
  },
  formGroup: {
    flex: 1,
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
  button: {
    padding: '0.75rem 2rem',
    backgroundColor: '#3498db',
    color: 'white',
    border: 'none',
    borderRadius: '4px',
    fontSize: '1rem',
    cursor: 'pointer',
    fontWeight: 'bold',
    alignSelf: 'flex-end',
  },
  jobBox: {
    marginTop: '2rem',
    padding: '1.5rem',
    backgroundColor: '#f9f9f9',
    borderRadius: '4px',
    border: '1px solid #ddd',
  },
  jobTitle: {
    marginTop: 0,
    color: '#2c3e50',
  },
  jobInfo: {
    display: 'flex',
    flexDirection: 'column',
    gap: '0.75rem',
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
  pending: {
    color: '#f39c12',
    fontWeight: 'bold',
  },
  errorBox: {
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

export default JobStatus;
