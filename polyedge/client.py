from __future__ import annotations
from typing import Optional, Dict, Any, List
import httpx
from .stream import PolyEdgeStream
from . import types

class StreamsService:
    """Service client for Streams operations."""
    def __init__(self, client: PolyEdgeClient):
        self._client = client

    def connect(self, stream_id: str, heartbeat_timeout: float = 45.0) -> PolyEdgeStream:
        """Connects to real-time SSE order stream with watchdog keep-alive."""
        return PolyEdgeStream(
            stream_id=stream_id,
            api_key=self._client.api_key,
            stream_base_url=self._client.stream_base_url,
            heartbeat_timeout=heartbeat_timeout,
        )

    def list(self) -> Dict[str, Any]:
        """List User Streams
        Returns custom and managed real-time streams provisioned by the user
        """
        return self._client._request(self._client.stream_base_url, 'GET', f"/streams", json_body=None, params=None)

    def create(self, req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Create Filtered Order Stream
        Provisions a new custom real-time stream subject to account quotas (max_streams, max_naked_streams, max_filter_addrs, max_filter_tags, max_filter_series)
        :param req: Request payload dictionary
        """
        return self._client._request(self._client.stream_base_url, 'POST', f"/streams", json_body=req, params=None)

    def delete(self, id: str) -> Dict[str, Any]:
        """Delete Stream
        Permanently removes a stream and gracefully disconnects all connected listener sessions
        :param id: Stream ID
        """
        return self._client._request(self._client.stream_base_url, 'DELETE', f"/streams/{id}", json_body=None, params=None)

    def update_metadata(self, id: str, req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Update Stream Metadata
        Updates operational attributes of the stream, such as nickname or enabled/disabled status
        :param id: Stream ID
        :param req: Request payload dictionary
        """
        return self._client._request(self._client.stream_base_url, 'PUT', f"/streams/{id}/meta", json_body=req, params=None)

    def update_subscription(self, id: str, req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Update Stream Filter Subscription
        Dynamically mutates monitored wallet addresses, market tags, or series slugs without disconnecting SSE clients
        :param id: Stream ID
        :param req: Request payload dictionary
        """
        return self._client._request(self._client.stream_base_url, 'PUT', f"/streams/{id}/subscription", json_body=req, params=None)

    def get_active_sessions(self, *, stream_id: Optional[str] = None) -> Dict[str, Any]:
        """List All User Active Sessions
        Returns all currently connected active SSE listener sessions across all streams owned by the user
        :param stream_id: Optional Stream ID filter
        """
        params: Dict[str, Any] = {}
        if stream_id is not None: params['stream_id'] = stream_id
        return self._client._request(self._client.stream_base_url, 'GET', f"/sessions", json_body=None, params=params)

    def disconnect_session(self, id: str) -> Dict[str, Any]:
        """Disconnect User Stream Connection
        Terminates an active SSE stream connection owned by the authenticated user using conn_id
        :param id: Connection ID (conn_...)
        """
        return self._client._request(self._client.stream_base_url, 'DELETE', f"/sessions/{id}", json_body=None, params=None)

    def get_session_history(self, *, stream_id: Optional[str] = None) -> Dict[str, Any]:
        """List User Stream Session History
        Returns historical SSE connection logs (duration, pushed transaction count, disconnect reasons) for the authenticated user, up to 100 records
        :param stream_id: Optional Stream ID filter
        """
        params: Dict[str, Any] = {}
        if stream_id is not None: params['stream_id'] = stream_id
        return self._client._request(self._client.stream_base_url, 'GET', f"/sessions/history", json_body=None, params=params)

class AnalyticsService:
    """Service client for Analytics operations."""
    def __init__(self, client: PolyEdgeClient):
        self._client = client

    def get_deposits(self, limit: Optional[int] = None, offset: Optional[int] = None, *, addresses: Optional[str] = None, min_amount: Optional[float] = None, max_amount: Optional[float] = None, first_deposit_min: Optional[str] = None, first_deposit_max: Optional[str] = None, last_deposit_min: Optional[str] = None, last_deposit_max: Optional[str] = None, first_trade_min: Optional[str] = None, first_trade_max: Optional[str] = None, last_trade_min: Optional[str] = None, last_trade_max: Optional[str] = None, sort_by: Optional[str] = None, order: Optional[str] = None) -> Dict[str, Any]:
        """60-Day Trader Deposit Analytics
        Returns 60-day aggregated deposit summaries for trader addresses with cumulative deposits >= 100 pUSD.
        Requires an Individual plan subscription or higher.
        :param limit: Number of records to return (1-200)
        :param offset: Pagination offset
        :param addresses: Ethereum wallet addresses (comma-separated, max 100 addresses, case-insensitive, e.g. 0x...,0x...)
        :param min_amount: Minimum total deposit amount in USD (e.g. 100 for $100)
        :param max_amount: Maximum total deposit amount in USD (e.g. 50000 for $50,000)
        :param first_deposit_min: Earliest 60-day first deposit time (RFC3339)
        :param first_deposit_max: Latest 60-day first deposit time (RFC3339)
        :param last_deposit_min: Earliest last deposit time (RFC3339)
        :param last_deposit_max: Latest last deposit time (RFC3339)
        :param first_trade_min: Earliest first trade time (RFC3339)
        :param first_trade_max: Latest first trade time (RFC3339)
        :param last_trade_min: Earliest last trade time (RFC3339)
        :param last_trade_max: Latest last trade time (RFC3339)
        :param sort_by: Sorting field (one of: total_deposit, deposit_count, first_deposit_at, last_deposit_at, first_trade_at, last_trade_at)
        :param order: Sort order (one of: desc, asc)
        """
        params: Dict[str, Any] = {}
        if addresses is not None: params['addresses'] = addresses
        if min_amount is not None: params['min_amount'] = min_amount
        if max_amount is not None: params['max_amount'] = max_amount
        if first_deposit_min is not None: params['first_deposit_min'] = first_deposit_min
        if first_deposit_max is not None: params['first_deposit_max'] = first_deposit_max
        if last_deposit_min is not None: params['last_deposit_min'] = last_deposit_min
        if last_deposit_max is not None: params['last_deposit_max'] = last_deposit_max
        if first_trade_min is not None: params['first_trade_min'] = first_trade_min
        if first_trade_max is not None: params['first_trade_max'] = first_trade_max
        if last_trade_min is not None: params['last_trade_min'] = last_trade_min
        if last_trade_max is not None: params['last_trade_max'] = last_trade_max
        if sort_by is not None: params['sort_by'] = sort_by
        if order is not None: params['order'] = order
        if limit is not None: params['limit'] = limit
        if offset is not None: params['offset'] = offset
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/analytics/deposits", json_body=None, params=params)

    def get_leaderboard(self, limit: Optional[int] = None, offset: Optional[int] = None, *, time_frame: Optional[str] = None, sort_by: Optional[str] = None, tag: Optional[str] = None, min_win_rate: Optional[float] = None, max_win_rate: Optional[float] = None, min_roi: Optional[float] = None, max_roi: Optional[float] = None, min_pnl: Optional[int] = None, min_market_count: Optional[int] = None, max_market_count: Optional[int] = None, last_active_hours: Optional[int] = None) -> Dict[str, Any]:
        """Top Traders PnL Leaderboard
        Queries ranked traders across timeframes (1H, 4H, 1D, 3D, 7D, 30D) with optional filters
        :param limit: Number of traders to return (1-100)
        :param offset: Offset for pagination
        :param time_frame: Time window (1H, 4H, 1D, 3D, 7D, 30D)
        :param sort_by: Ranking metric (one of: pnl, roi, win_rate, market_count)
        :param tag: Market category tag slug (one of: all, sports, crypto, geopolitics, politics, finance, esports, pop-culture, tech, economy, weather, elections, tweets-markets, basketball, baseball, hockey, soccer, tennis, counter-strike-2, dota-2, league-of-legends, 5M, 15M)
        :param min_win_rate: Minimum win rate filter (0.0 - 100.0)
        :param max_win_rate: Maximum win rate filter (0.0 - 100.0)
        :param min_roi: Minimum ROI percentage filter
        :param max_roi: Maximum ROI percentage filter
        :param min_pnl: Minimum realized PnL in whole USD (e.g. 100 for $100)
        :param min_market_count: Minimum resolved prediction markets traded
        :param max_market_count: Maximum resolved prediction markets traded
        :param last_active_hours: Filter traders active within the last N hours
        """
        params: Dict[str, Any] = {}
        if time_frame is not None: params['time_frame'] = time_frame
        if sort_by is not None: params['sort_by'] = sort_by
        if tag is not None: params['tag'] = tag
        if limit is not None: params['limit'] = limit
        if offset is not None: params['offset'] = offset
        if min_win_rate is not None: params['min_win_rate'] = min_win_rate
        if max_win_rate is not None: params['max_win_rate'] = max_win_rate
        if min_roi is not None: params['min_roi'] = min_roi
        if max_roi is not None: params['max_roi'] = max_roi
        if min_pnl is not None: params['min_pnl'] = min_pnl
        if min_market_count is not None: params['min_market_count'] = min_market_count
        if max_market_count is not None: params['max_market_count'] = max_market_count
        if last_active_hours is not None: params['last_active_hours'] = last_active_hours
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/analytics/leaderboard", json_body=None, params=params)

    def get_market(self, id: str, *, include_orders: Optional[bool] = None) -> Dict[str, Any]:
        """Get Prediction Market Detail
        Fetches standardized market metadata matching exporter format, total volume, distributed PnL, trader counts, and top 20 winners with execution orders (supports lookup by numeric ID, condition ID, or market slug)
        :param id: Polymarket market numeric ID, condition ID (0x...), or URL slug
        :param include_orders: Include individual fill orders for top earners
        """
        params: Dict[str, Any] = {}
        if include_orders is not None: params['include_orders'] = include_orders
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/markets/{id}", json_body=None, params=params)

    def get_trader(self, address: str, *, tag: Optional[str] = None, series: Optional[str] = None) -> Dict[str, Any]:
        """Get Trader Intelligence Profile
        Fetches trader identity dossier, pUSD balance, taker tier, and top category tag breakdowns
        :param address: EVM address (0x...)
        :param tag: Market category tag filter (e.g. sports, crypto, politics, all)
        :param series: Optional series slug filter
        """
        params: Dict[str, Any] = {}
        if tag is not None: params['tag'] = tag
        if series is not None: params['series'] = series
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/traders/{address}", json_body=None, params=params)

    def get_trader_hourly_stats(self, address: str, *, tag: Optional[str] = None, series: Optional[str] = None) -> Dict[str, Any]:
        """Get Hourly PnL Equity Curve
        Provides 1-hour bucketed historical equity changes, trading volumes, cost basis, fees, and win counts
        :param address: EVM address (0x...)
        :param tag: Market category tag filter
        :param series: Market series filter
        """
        params: Dict[str, Any] = {}
        if tag is not None: params['tag'] = tag
        if series is not None: params['series'] = series
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/traders/{address}/hourly_stats", json_body=None, params=params)

    def get_trader_markets(self, address: str, limit: Optional[int] = None, offset: Optional[int] = None, *, tag: Optional[str] = None, series: Optional[str] = None, status: Optional[str] = None, include_orders: Optional[bool] = None) -> Dict[str, Any]:
        """Get Trader Market Participation History
        Queries resolved and active prediction market positions, PnL per market, and execution records
        :param address: EVM address (0x...)
        :param limit: Page limit (1-100)
        :param offset: Pagination offset
        :param tag: Market category tag filter
        :param series: Market series filter
        :param status: Filter by market resolution status: 'active', 'resolved', or 'all' (default: 'all')
        :param include_orders: Include individual fill orders for each market
        """
        params: Dict[str, Any] = {}
        if limit is not None: params['limit'] = limit
        if offset is not None: params['offset'] = offset
        if tag is not None: params['tag'] = tag
        if series is not None: params['series'] = series
        if status is not None: params['status'] = status
        if include_orders is not None: params['include_orders'] = include_orders
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/traders/{address}/markets", json_body=None, params=params)

    def get_trader_market_orders(self, address: str, id: str) -> Dict[str, Any]:
        """Get Trader Orders in Market
        Returns chronological compacted order fills (execution time, outcome, side, shares, USDC value, taker flag, and fee) executed by a trader in a specific prediction market
        :param address: EVM address (0x...)
        :param id: Polymarket numeric market ID
        """
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/traders/{address}/markets/{id}/orders", json_body=None, params=None)

class AccountService:
    """Service client for Account operations."""
    def __init__(self, client: PolyEdgeClient):
        self._client = client

    def get_profile(self) -> Dict[str, Any]:
        """Get Current Profile
        Returns user identity, subscription tier, expiration, and deposit balance
        """
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/user/me", json_body=None, params=None)

    def list_keys(self) -> Dict[str, Any]:
        """List API Keys
        Returns all API keys owned by the user
        """
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/user/keys", json_body=None, params=None)

    def create_key(self, req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Create API Key
        Generates a new secure "polyedge-v2-" API key subject to account tier key limits
        :param req: Request payload dictionary
        """
        return self._client._request(self._client.api_base_url, 'POST', f"/v2/user/keys", json_body=req, params=None)

    def update_key(self, key: str, req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Update API Key
        Updates attributes of an existing API key, such as name or active/disabled status
        :param key: API Key string (polyedge-v2-...)
        :param req: Request payload dictionary
        """
        return self._client._request(self._client.api_base_url, 'PATCH', f"/v2/user/keys/{key}", json_body=req, params=None)

    def delete_key(self, key: str) -> Dict[str, Any]:
        """Revoke API Key
        Permanently disables and deletes an API key
        :param key: API Key string (polyedge-v2-...)
        """
        return self._client._request(self._client.api_base_url, 'DELETE', f"/v2/user/keys/{key}", json_body=None, params=None)

    def get_ledger(self) -> Dict[str, Any]:
        """List User Balance Ledger
        Returns unified financial audit trail (deposits, subscription payments, administrative adjustments)
        """
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/user/ledger", json_body=None, params=None)

    def get_telemetry(self, *, date: Optional[str] = None) -> Dict[str, Any]:
        """Get Account Telemetry & Limits
        Returns quota consumption, daily QPS telemetry, and request count breakdown
        :param date: Target date (YYYY-MM-DD), defaults to today
        """
        params: Dict[str, Any] = {}
        if date is not None: params['date'] = date
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/user/telemetry", json_body=None, params=params)

class SubscriptionService:
    """Service client for Subscription operations."""
    def __init__(self, client: PolyEdgeClient):
        self._client = client

    def list_tiers(self) -> Dict[str, Any]:
        """List Public Tiers Catalog
        Returns tiers (Free, Starter, Pro, Growth) with monthly/quarterly/yearly pricing in micro-USD and stream limits
        """
        return self._client._request(self._client.api_base_url, 'GET', f"/v2/tiers", json_body=None, params=None)

    def get_quote(self, req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Get Subscription Quote
        Calculates cost, prorated credit from active plan, and discount without committing purchase
        :param req: Request payload dictionary
        """
        return self._client._request(self._client.api_base_url, 'POST', f"/v2/user/subscribe/quote", json_body=req, params=None)

    def subscribe(self, req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Purchase / Upgrade Tier Subscription
        Deducts USDC balance to activate or extend a tier plan for monthly, quarterly, or yearly duration
        :param req: Request payload dictionary
        """
        return self._client._request(self._client.api_base_url, 'POST', f"/v2/user/subscribe", json_body=req, params=None)

    def validate_promo_code(self, req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Validate Promo Code
        Validates promo code eligibility, expiration, and calculates the resulting discount
        :param req: Request payload dictionary
        """
        return self._client._request(self._client.api_base_url, 'POST', f"/v2/user/promo-codes/validate", json_body=req, params=None)

class PolyEdgeClient:
    """PolyEdge official API client."""
    def __init__(
        self,
        api_key: str,
        api_base_url: str = "https://api.polyedge.dev",
        stream_base_url: str = "https://stream.polyedge.dev",
    ):
        if not api_key: raise ValueError("api_key is required")
        self.api_key = api_key
        self.api_base_url = api_base_url.rstrip("/")
        self.stream_base_url = stream_base_url.rstrip("/")

        self.streams = StreamsService(self)
        self.analytics = AnalyticsService(self)
        self.account = AccountService(self)
        self.subscription = SubscriptionService(self)

    def _get_headers(self) -> Dict[str, str]:
        return {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "X-PolyEdge-Key": self.api_key,
        }

    def _request(self, base_url: str, method: str, endpoint: str, json_body: Optional[Any] = None, params: Optional[Dict[str, Any]] = None) -> Any:
        with httpx.Client(base_url=base_url, headers=self._get_headers(), trust_env=False) as client:
            resp = client.request(method, endpoint, json=json_body, params=params)
            resp.raise_for_status()
            return resp.json()

    def stream(self, stream_id: str, heartbeat_timeout: float = 45.0) -> PolyEdgeStream:
        """Direct helper to connect to real-time SSE order stream."""
        return self.streams.connect(stream_id, heartbeat_timeout=heartbeat_timeout)
