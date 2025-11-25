# Qubit Chain

**Qubit Chain** is an innovative Lightning Network route optimization service that leverages quantum-inspired annealing algorithms to find the most efficient payment paths through the Lightning Network. Built as a full-stack web application, Qubit Chain combines cutting-edge optimization techniques with blockchain-based payment verification and transaction recording.

## What is Qubit Chain?

Qubit Chain addresses a fundamental challenge in the Lightning Network: finding optimal routes for payments that minimize fees, latency, and hop count. Traditional routing algorithms can be suboptimal, especially as the network grows and becomes more complex. Qubit Chain solves this by:

### Core Concept

1. **Route Optimization**: When a user needs to send a payment through the Lightning Network, Qubit Chain analyzes the network topology and uses advanced optimization algorithms (currently mock annealing, designed to be replaced with real quantum annealers) to find the best path between source and destination nodes.

2. **Blockchain-Based Payment System**: To ensure sustainable operation and prevent spam, users must pay a small fee in BSC20 tokens (on Binance Smart Chain) for each optimization request. This creates an economic model that aligns incentives between service providers and users.

3. **Immutable Transaction Recording**: Every successful optimization is recorded as a transaction on "Qubit Chain" - a simple, Python-based blockchain that serves as an auditable ledger of all optimizations performed. This provides transparency and allows users to verify the history of route optimizations.

4. **Future-Proof Architecture**: The system is designed with extensibility in mind. The mock annealing optimizer can be seamlessly replaced with real quantum annealing hardware from providers like Fixstars Amplify, Toshiba SQBM, or Fujitsu Digital Annealer, enabling true quantum-accelerated routing optimization in the future.

### Key Features

- **Multi-Parameter Optimization**: Considers fees, hop count, and latency simultaneously to find optimal routes
- **Lightning Network Integration**: Works with Lightning Network graph topology (currently using a mock graph, designed to integrate with real LN nodes)
- **Blockchain Payment Verification**: Automatic verification of BSC20 token payments before processing requests
- **Blockchain Explorer**: Built-in explorer to view all recorded optimizations and transactions
- **Real-Time Job Tracking**: Monitor optimization jobs from submission to completion
- **Simple Web Interface**: Clean, intuitive UI for submitting requests and viewing results

## How It Works

### User Flow

1. **Payment Submission**: User sends BSC20 tokens to the project's designated BSC address and receives a transaction hash
2. **Request Submission**: User submits a Lightning Network route optimization request through the web interface, including:
   - Lightning invoice details
   - Payment amount in satoshis
   - Source and destination nodes
   - BSC transaction hash as proof of payment
3. **Payment Verification**: Backend verifies the BSC20 payment transaction on Binance Smart Chain
4. **Graph Analysis**: System retrieves the current Lightning Network topology (graph structure)
5. **Route Optimization**: Advanced algorithms find the optimal route considering multiple factors
6. **Blockchain Recording**: Successful optimization is recorded as a transaction on Qubit Chain
7. **Result Delivery**: User receives the optimized route, total fees, and can explore the recorded transaction on the blockchain

### Technical Architecture

This is a monorepo with a clean separation of concerns:

```
qubit-chain/
├── backend/          # Python FastAPI backend
│   ├── core/        # Core blockchain and domain models
│   ├── services/    # Business logic (annealer, payment, routing)
│   ├── main.py      # FastAPI application entry point
│   └── db.py        # Database models and connection
├── frontend/         # React + TypeScript frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── api.ts       # API client
│   │   └── App.tsx      # Main application
│   └── package.json
└── api/              # Vercel serverless functions wrapper
```

### Backend Components

- **FastAPI REST API**: High-performance, modern Python web framework providing RESTful endpoints
- **SQLAlchemy ORM**: Database abstraction layer supporting SQLite (development) and PostgreSQL (production)
- **web3.py**: Ethereum/BSC blockchain interaction library for verifying BSC20 token payments
- **Qubit Chain Blockchain**: Custom lightweight blockchain implementation for recording optimization transactions with proof-of-work
- **Mock Annealer**: Dijkstra-based route optimization algorithm (designed to be replaced with quantum annealers)
- **Lightning Router**: Service for managing Lightning Network graph topology (currently mock, designed for real LN integration)

### Frontend Components

- **React 18**: Modern UI library with TypeScript for type safety
- **Vite**: Next-generation frontend build tool for fast development and optimized production builds
- **Axios**: HTTP client for API communication
- **Tabbed Interface**: Clean UI with three main sections:
  - Route Optimization Form
  - Job Status Tracker
  - Blockchain Explorer

## Use Cases

### For Lightning Network Users

- **Cost Optimization**: Find routes that minimize total fees when sending Lightning payments
- **Latency Reduction**: Optimize paths to reduce payment confirmation time
- **Large Payment Routing**: Get optimized routes for high-value transactions where fees matter most

### For Network Operators

- **Analytics**: View historical optimization data to understand routing patterns
- **Performance Metrics**: Analyze which routes are frequently optimized and why
- **Network Health**: Monitor optimization success rates and common routing challenges

### For Researchers

- **Algorithm Testing**: Test and compare different optimization algorithms
- **Network Analysis**: Study Lightning Network topology through optimization requests
- **Quantum Computing Integration**: Platform for integrating real quantum annealers

## Setup Instructions

### Prerequisites

- Python 3.9+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   Create a `.env` file in the `backend/` directory (or copy from `.env.example`):
   ```env
   # === BSC RPC Configuration ===
   # Public endpoint is fine for development/testing
   BSC_RPC_URL=https://bsc-dataseed.binance.org/
   
   # === BSC20 Token Contract Address ===
   # Test token: USDT on BSC (or any existing ERC20/BEP20 token)
   BSC20_CONTRACT_ADDRESS=0x55d398326f99059fF775485246999027B3197955
   
   # === Project BSC Receive Address ===
   # Your wallet address (dummy address works for demo, but payment verification will fail)
   PROJECT_BSC_RECEIVE_ADDRESS=0x1111111111111111111111111111111111111111
   
   # === Minimum Payment Amount ===
   # In wei units (18 decimals). Example: 0.1 token = 100000000000000000
   MIN_PAYMENT_AMOUNT=100000000000000000
   
   # === Database Configuration ===
   # SQLite for development, PostgreSQL for production
   DATABASE_URL=sqlite:///./qubit_chain.db
   
   # === Logging Configuration (Optional) ===
   # Log level: DEBUG, INFO, WARNING, ERROR, CRITICAL
   LOG_LEVEL=INFO
   
   # === Frontend URLs for CORS (Optional) ===
   # Comma-separated list of allowed origins
   FRONTEND_URLS=http://localhost:5173,https://your-domain.com
   ```

   **Quick Start Configuration:**
   - Copy `backend/.env.example` to `backend/.env` to get started quickly
   - `PROJECT_BSC_RECEIVE_ADDRESS` can be a dummy address for demos (payment verification will fail, but sufficient for testing)
   - To enable real BSC20 verification, set your actual BSC address in `PROJECT_BSC_RECEIVE_ADDRESS`
   - For production, use PostgreSQL: `DATABASE_URL=postgresql://user:password@host:port/database`

5. Run the backend server:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

   The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

   The frontend will be available at `http://localhost:5173`

## Usage

1. **Start both servers** (backend on port 8000, frontend on port 5173)

2. **Open the web interface** at `http://localhost:5173`

3. **Configure BSC Payment**:
   - The frontend will display the payment address and minimum amount
   - Send BSC20 tokens to the displayed address on BSC
   - Copy the transaction hash from your wallet

4. **Submit Optimization Request**:
   - Fill in the Lightning invoice (placeholder is fine for demo)
   - Enter the amount in sats
   - Select source and target nodes (A-H are available in the mock graph)
   - Paste the BSC transaction hash
   - Click "Optimize Route"

5. **View Results**:
   - The optimized route will be displayed
   - Check the "Blockchain Explorer" tab to see the transaction recorded on Qubit Chain
   - Use "Job Status" to check any job by ID

## Development Notes

### Configuration

The backend uses `.env` file for configuration. Copy `backend/.env.example` to `backend/.env` to get started quickly:

```bash
cd backend
cp .env.example .env
```

**Quick Start Configuration:**
- Uses public BSC RPC endpoints (no need to run your own node)
- Can use USDT on BSC or any existing ERC20/BEP20 token for testing
- `PROJECT_BSC_RECEIVE_ADDRESS` can be a dummy address for demos (payment verification will fail, but sufficient for testing)

**Production Configuration:**
- Set your actual BSC20 token contract address
- Configure your real BSC address to receive payments
- Adjust `MIN_PAYMENT_AMOUNT` to an appropriate value for your use case

### Mock Services (Development)

The current implementation uses mock services for development and demonstration:

- **Mock Annealer**: Uses a modified Dijkstra's algorithm that mimics annealing behavior by optimizing multiple parameters (fee, hops, latency)
- **Mock Lightning Router**: Returns a fixed 8-node graph with predefined edges, capacities, and fees
- **BSC Payment Verifier**: Uses public BSC RPC endpoints (gracefully degrades to mock mode if RPC unavailable)

These mock services allow the application to run and be demonstrated without external dependencies, making it easy to set up and test locally.

### Extending to Production Services

The architecture is designed for easy extension to real services:

#### Integrating Real Quantum Annealers

To replace the mock annealer with a real quantum annealing service (e.g., Fixstars Amplify, Toshiba SQBM, Fujitsu Digital Annealer):

1. Create a new client class in `backend/services/annealer.py` extending `AnnealerClient`
2. Implement the `find_optimal_route` method to:
   - Convert the graph to QUBO (Quadratic Unconstrained Binary Optimization) format
   - Submit to quantum annealing API
   - Parse results and return route information
3. Update `backend/main.py` to use your new client class

Example structure:
```python
class FixstarsAnnealerClient(AnnealerClient):
    def find_optimal_route(self, graph, source, target, amount):
        # Convert to QUBO
        # Call Fixstars API
        # Parse results
        return {"route": [...], "total_fee_sats": ..., "annealer_backend": "fixstars"}
```

#### Integrating Real Lightning Network Data

To use actual Lightning Network topology:

1. Update `backend/services/ln_router.py`
2. Connect to a Lightning Network node (using libraries like `python-lnd` or `lightning`)
3. Implement gossip protocol or direct node queries to get current network state
4. Transform LN graph data into the `NetworkGraph` format

Alternatively, use public Lightning Network APIs or data sources like:
- 1ML (1ml.com) API
- Lightning Network explorers
- Direct LND/CLN node connections

## API Endpoints

### Core Endpoints

- `POST /api/optimize-route` - Submit optimization request
  - Rate limit: 10 requests/minute per IP
  - Validates input, verifies payment, and returns optimized route
  - Prevents duplicate transaction hash usage

- `GET /api/jobs/{job_id}` - Get job status by ID
  - Rate limit: 30 requests/minute per IP
  - Returns job status, route, fees, and error messages if any

- `GET /api/blocks` - Get the current blockchain
  - Rate limit: 30 requests/minute per IP
  - Returns all blocks with automatic chain validation

- `GET /api/blocks/stats` - Get blockchain statistics
  - Rate limit: 30 requests/minute per IP
  - Returns chain length, transaction count, and validation status

- `GET /api/config/public` - Get public configuration
  - Rate limit: 60 requests/minute per IP
  - Returns payment address, minimum amount, and token information

### Monitoring Endpoints

- `GET /api/health` - Health check endpoint
  - No rate limit (for monitoring systems)
  - Returns service status, database connectivity, and blockchain integrity
  - HTTP 200 if healthy, 503 if degraded

- `GET /` - API information
  - Returns API version and available endpoints

### API Documentation

- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation (ReDoc)

All endpoints return JSON responses and include appropriate HTTP status codes.

## Technical Details

### Blockchain Implementation

Qubit Chain uses a simplified blockchain with the following characteristics:

- **Proof of Work**: Blocks are mined with a simple proof-of-work algorithm (hash starting with "0000")
- **Transaction Model**: Each optimization job creates a transaction containing:
  - Job ID and timestamp
  - User's BSC address and payment transaction hash
  - Lightning invoice details
  - Optimized route (node sequence)
  - Total fees calculated
  - Annealer backend identifier
- **Persistence**: Blocks are stored in SQLite database (development) or PostgreSQL (production)
- **Chain Integrity**: Genesis block is automatically created, and each new block references the previous block's hash

### Optimization Algorithm

The current implementation uses a modified Dijkstra's algorithm with weighted edges:

- **Fee Weight (α)**: Primary factor in route selection
- **Hop Count Weight (β)**: Penalizes routes with many intermediate nodes
- **Latency Weight (γ)**: Considers network latency between nodes

**Total path cost = α × total_fees + β × hop_count + γ × total_latency**

This design allows easy replacement with quantum annealing algorithms that can solve more complex optimization problems.

### Payment Verification

The system uses web3.py to interact with Binance Smart Chain:

1. Receives BSC transaction hash from user
2. Fetches transaction receipt from BSC RPC
3. Decodes ERC20 Transfer events
4. Verifies payment was sent to the correct contract address
5. Confirms payment amount meets minimum threshold
6. Extracts sender address for blockchain recording

### Database Schema

**optimization_jobs**: Stores all optimization requests and their results
- `id` (String, Primary Key): Unique job identifier (UUID)
- `status` (String): Job status (pending, running, succeeded, failed)
- `ln_invoice` (Text): Lightning Network invoice
- `amount_sats` (Integer): Payment amount in satoshis
- `source_node` (String): Source Lightning Network node
- `target_node` (String): Target Lightning Network node
- `bsc_tx_hash` (String): BSC transaction hash (indexed for duplicate detection)
- `route` (JSON): Optimized route as list of node IDs
- `total_fee_sats` (Integer): Total fees for the route
- `error_message` (Text): Error message if job failed
- `created_at` (DateTime): Job creation timestamp
- `updated_at` (DateTime): Last update timestamp

**blocks**: Stores Qubit Chain blockchain blocks
- `id` (Integer, Primary Key): Auto-incrementing block ID
- `index` (Integer): Block index in the chain
- `timestamp` (DateTime): Block creation timestamp
- `transactions` (JSON): List of transaction objects
- `prev_hash` (String): Previous block's hash
- `nonce` (Integer): Proof-of-work nonce
- `hash` (String, Unique): Block hash (SHA-256)

**Indexes**: The `bsc_tx_hash` field should be indexed for efficient duplicate detection.

### Database Options

**Development (SQLite)**: The SQLite database (`qubit_chain.db`) is automatically created and provides simple local development.

**Production (PostgreSQL)**: For production deployments, PostgreSQL is recommended. The same SQLAlchemy models work with PostgreSQL by simply changing the `DATABASE_URL` environment variable:

```
DATABASE_URL=postgresql://user:password@host:port/database
```

The application automatically adapts to the database type based on the connection string.

## Deployment

This application is designed for easy deployment with multiple options available.

### Recommended: Vercel (Single Platform)

**Best for**: Most users, especially for demos and production deployments.

**Why Vercel?**
- ✅ Deploy both frontend and backend in one place
- ✅ Minimal configuration required (already set up with `vercel.json`)
- ✅ No CORS issues (same domain)
- ✅ Generous free tier
- ✅ Automatic deployments from GitHub

**Quick Start:**
1. Push code to GitHub
2. Connect repository to Vercel (vercel.com)
3. Set Root Directory to `frontend`
4. Add environment variables
5. Deploy!

**For Production**: Add Vercel Postgres for persistent database storage (recommended over SQLite for serverless functions).

See `SIMPLE_DEPLOYMENT.md` and `RECOMMENDED_DEPLOYMENT.md` for detailed instructions.

### Alternative: Vercel + Railway

**Best for**: When you need always-on backend or have specific requirements.

- Deploy frontend on Vercel
- Deploy backend on Railway (separate service)
- More complex but offers more flexibility

### Deployment Options Summary

| Option | Complexity | Database | Best For |
|--------|-----------|----------|----------|
| **Vercel Single** | ⭐ Easiest | SQLite (temporary) | Demos, prototypes |
| **Vercel + Postgres** | ⭐⭐ Easy | PostgreSQL (persistent) | **Production (Recommended)** |
| **Vercel + Railway** | ⭐⭐⭐ Medium | Your choice | Advanced requirements |

All deployment methods are fully documented and require minimal configuration.

## Security Features

Qubit Chain implements multiple security measures to protect against common attacks and ensure system reliability:

### Input Validation and Sanitization

- **Transaction Hash Validation**: Validates BSC transaction hash format (64 hex characters)
- **Address Validation**: Validates BSC/Ethereum address format with checksum verification
- **Amount Validation**: Ensures payment amounts are within reasonable bounds (1 to 2.1M BTC in satoshis)
- **Node ID Validation**: Validates Lightning Network node identifiers
- **String Sanitization**: Removes control characters and enforces length limits to prevent injection attacks

### Rate Limiting

- **Per-IP Rate Limits**: Prevents abuse and DoS attacks
  - Optimization requests: 10 per minute per IP
  - Job status queries: 30 per minute per IP
  - Blockchain queries: 30 per minute per IP
  - Public config: 60 per minute per IP
- **Configurable Limits**: Rate limits can be adjusted via environment variables

### Replay Attack Prevention

- **Duplicate Transaction Detection**: Each BSC transaction hash can only be used once
- **Database-Level Enforcement**: Prevents the same payment from being reused for multiple optimizations
- **Automatic Rejection**: Duplicate transaction attempts are immediately rejected with clear error messages

### Blockchain Integrity

- **Chain Validation**: Automatic validation of blockchain integrity on startup
- **Block Verification**: Each block's hash, previous hash, and proof-of-work are verified
- **Genesis Block Validation**: Ensures the genesis block meets all requirements
- **Continuous Monitoring**: Health check endpoint monitors blockchain validity

### Error Handling and Logging

- **Structured Logging**: JSON-formatted logs for easy parsing and analysis
- **Comprehensive Error Handling**: All exceptions are caught and logged with context
- **Security Event Logging**: Failed authentication attempts, invalid inputs, and suspicious activities are logged
- **No Information Leakage**: Error messages don't expose internal system details

### Payment Verification Security

- **Transaction Status Check**: Verifies transactions were successful before processing
- **Address Matching**: Case-insensitive but secure address comparison
- **Minimum Amount Enforcement**: Prevents spam and ensures economic sustainability
- **Network Error Handling**: Graceful degradation when BSC RPC is unavailable

### API Security

- **CORS Configuration**: Restrictive CORS policy with configurable allowed origins
- **Request Validation**: Pydantic models ensure type safety and validation
- **Health Monitoring**: `/api/health` endpoint for monitoring service availability
- **Graceful Degradation**: System continues operating even if optional services fail

### Best Practices

- **SQL Injection Prevention**: SQLAlchemy ORM prevents SQL injection attacks
- **Type Safety**: Type hints throughout the codebase
- **Environment Variables**: Sensitive configuration via environment variables, not hardcoded
- **Database Connection Pooling**: Efficient database connection management

## Future Enhancements

Potential improvements and extensions:

1. **Quantum Annealing Integration**: Replace mock annealer with real quantum hardware (Fixstars Amplify, Toshiba SQBM, Fujitsu Digital Annealer)
2. **Real Lightning Network**: Integrate with actual LN nodes and gossip protocol
3. **Advanced Analytics**: Add dashboards and analytics for route optimization patterns
4. **Multi-Currency Support**: Extend to support multiple BSC tokens or other payment methods
5. **Caching Layer**: Add Redis caching for frequently accessed routes and graph data
6. **WebSocket Support**: Real-time job status updates without polling
7. **Mobile App**: Native mobile applications for iOS and Android
8. **API Authentication**: Optional API key authentication for advanced users
9. **Request Signing**: Cryptographic request signing for enhanced security
10. **Distributed Rate Limiting**: Shared rate limit state across multiple server instances

## Contributing

This is a demonstration project. Contributions and improvements are welcome! Areas for contribution:

- Quantum annealing algorithm implementations
- Lightning Network integration improvements
- UI/UX enhancements
- Performance optimizations
- Documentation improvements
- Test coverage expansion

## License

This is a prototype/demo project. Use at your own risk.

## Acknowledgments

Built with:
- **FastAPI** - Modern Python web framework
- **React** - UI library
- **SQLAlchemy** - Database toolkit
- **web3.py** - Ethereum/BSC interaction
- **Vite** - Next-generation frontend tooling

Designed to integrate with quantum annealing hardware from:
- **Fixstars Amplify**
- **Toshiba SQBM**
- **Fujitsu Digital Annealer**
