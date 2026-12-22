class CircuitBreaker:
    """closed -> open after consecutive failures -> half_open after cooldown -> closed on success."""

    def __init__(self, failure_threshold: int, cooldown: float) -> None:
        # keep track of state, so number of consecutive failures, failure_threshold, cooldown
        self.consecutive_failures = 0
        self.failure_threshold = failure_threshold
        self.cooldown = cooldown
        self.state = "closed"
        self.opened_at = 0

        

    def allow(self, now: float) -> bool:
        """May a call be attempted at time `now`?"""
        if self.state == "closed":
            return True
        elif self.state == "open":
            time_since = now - self.opened_at
            if time_since < self.cooldown:
                return False
            else: 
                self.state = "half_open"
                return True
        else:
            return False
            
            

    def record_success(self, now: float) -> None:
        """
        When a tool or API is down, an agent that keeps calling it wastes time and money, and may hammer a service that is trying to recover. A **circuit breaker** wraps the calls and tracks failures.

        Modifies state in place and returns None.
        """
        self.consecutive_failures = 0
        self.state = "closed"

    def record_failure(self, now: float) -> None:
        """
        When a tool or API is down, an agent that keeps calling it wastes time and money, and may hammer a service that is trying to recover. A **circuit breaker** wraps the calls and tracks failures.

        Modifies state in place and returns None.
        """
        if self.state == "closed":
            self.consecutive_failures += 1
            if self.consecutive_failures == self.failure_threshold:
                self.state = "open"
                self.opened_at = now
        else:
            self.state = "open"
            self.opened_at = now
