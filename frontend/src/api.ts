import axios from 'axios';

// Vercelデプロイ時は同じドメインの/apiを使用、開発時は別ポート
const API_BASE_URL = import.meta.env.PROD 
  ? '/api'  // 本番環境: 同じドメインの/apiエンドポイントを使用
  : (import.meta.env.VITE_API_URL || 'http://localhost:8000');  // 開発環境

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// TypeScript interfaces mirroring backend Pydantic models

export interface OptimizationRequest {
  ln_invoice: string;
  amount_sats: number;
  source_node: string;
  target_node: string;
  bsc_tx_hash: string;
}

export interface OptimizationJob {
  id: string;
  status: 'pending' | 'running' | 'succeeded' | 'failed';
  route?: string[];
  total_fee_sats?: number;
  error_message?: string;
  created_at?: string;
  updated_at?: string;
}

export interface Transaction {
  job_id: string;
  timestamp: string;
  user_bsc_address: string;
  bsc_tx_hash: string;
  ln_invoice: string;
  amount_sats: number;
  route: string[];
  total_fee_sats: number;
  annealer_backend: string;
}

export interface Block {
  index: number;
  timestamp: string;
  transactions: Transaction[];
  prev_hash: string;
  nonce: number;
  hash: string;
}

export interface PublicConfig {
  project_bsc_receive_address: string;
  min_payment_amount: number;
  token_symbol: string;
  bsc_rpc_url: string;
}

// API functions

export async function getPublicConfig(): Promise<PublicConfig> {
  const response = await api.get<PublicConfig>('/api/config/public');
  return response.data;
}

export async function optimizeRoute(request: OptimizationRequest): Promise<OptimizationJob> {
  const response = await api.post<OptimizationJob>('/api/optimize-route', request);
  return response.data;
}

export async function getJob(jobId: string): Promise<OptimizationJob> {
  const response = await api.get<OptimizationJob>(`/api/jobs/${jobId}`);
  return response.data;
}

export async function getBlocks(): Promise<Block[]> {
  const response = await api.get<Block[]>('/api/blocks');
  return response.data;
}
