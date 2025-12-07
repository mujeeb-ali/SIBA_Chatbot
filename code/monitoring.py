"""Logging and monitoring utilities for SIBA AI chatbot."""
import logging
import json
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import threading


class ChatbotLogger:
    """Structured logging for chatbot interactions."""
    
    def __init__(self, log_file='logs/chatbot.log'):
        self.log_file = Path(log_file)
        self.log_file.parent.mkdir(exist_ok=True)
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger('SIBA_AI')
    
    def log_query(self, question, answer, source, confidence=None, llm_used=False):
        """Log a user query and response."""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'question': question,
            'answer_length': len(answer) if answer else 0,
            'source': source,  # 'FAQ', 'LLM', 'FAQ+LLM', 'DOC+LLM'
            'confidence': confidence,
            'llm_used': llm_used
        }
        self.logger.info(f"Query: {json.dumps(log_entry)}")
    
    def log_error(self, error, context=''):
        """Log an error."""
        self.logger.error(f"Error [{context}]: {error}")


class LLMUsageTracker:
    """Track LLM usage for cost monitoring and rate limiting."""
    
    def __init__(self, daily_limit=1000):
        self.daily_limit = daily_limit
        self.usage_file = Path('logs/llm_usage.json')
        self.usage_file.parent.mkdir(exist_ok=True)
        self._lock = threading.Lock()
        self._load_usage()
    
    def _load_usage(self):
        """Load usage stats from file."""
        if self.usage_file.exists():
            try:
                with open(self.usage_file) as f:
                    self.usage = json.load(f)
            except:
                self.usage = defaultdict(int)
        else:
            self.usage = defaultdict(int)
    
    def _save_usage(self):
        """Save usage stats to file."""
        with open(self.usage_file, 'w') as f:
            json.dump(dict(self.usage), f, indent=2)
    
    def get_today_key(self):
        """Get today's date key."""
        return datetime.now().strftime('%Y-%m-%d')
    
    def record_llm_call(self):
        """Record an LLM API call. Returns True if allowed, False if limit exceeded."""
        with self._lock:
            today = self.get_today_key()
            current = self.usage.get(today, 0)
            
            if current >= self.daily_limit:
                return False
            
            self.usage[today] = current + 1
            self._save_usage()
            return True
    
    def get_usage_today(self):
        """Get usage count for today."""
        return self.usage.get(self.get_today_key(), 0)
    
    def get_remaining_today(self):
        """Get remaining calls for today."""
        return max(0, self.daily_limit - self.get_usage_today())


class ResponseCache:
    """Simple LRU cache for responses to reduce LLM calls."""
    
    def __init__(self, max_size=100):
        self.max_size = max_size
        self.cache = {}
        self.access_order = []
        self._lock = threading.Lock()
    
    def _normalize_key(self, question):
        """Normalize question for cache key."""
        return question.lower().strip()
    
    def get(self, question):
        """Get cached response if available."""
        with self._lock:
            key = self._normalize_key(question)
            if key in self.cache:
                # Move to end (most recently used)
                self.access_order.remove(key)
                self.access_order.append(key)
                return self.cache[key]
            return None
    
    def put(self, question, answer):
        """Cache a response."""
        with self._lock:
            key = self._normalize_key(question)
            
            # Evict oldest if at capacity
            if len(self.cache) >= self.max_size and key not in self.cache:
                oldest = self.access_order.pop(0)
                del self.cache[oldest]
            
            self.cache[key] = answer
            if key in self.access_order:
                self.access_order.remove(key)
            self.access_order.append(key)
    
    def clear(self):
        """Clear the cache."""
        with self._lock:
            self.cache.clear()
            self.access_order.clear()
