from typing import Dict

# Pricing per 1M tokens (input, output)
PRICING = {
    "openai": {
        "gpt-4": (30.0, 60.0),
        "gpt-4-turbo": (10.0, 30.0),
        "gpt-3.5-turbo": (0.5, 1.5),
    },
    "anthropic": {
        "claude-3-opus-20240229": (15.0, 75.0),
        "claude-3-sonnet-20240229": (3.0, 15.0),
        "claude-3-haiku-20240307": (0.25, 1.25),
    },
}

def calculate_cost(provider: str, model: str, input_tokens: int, output_tokens: int) -> float:
    """Calculate cost based on token usage"""
    if provider not in PRICING or model not in PRICING[provider]:
        return 0.0
    
    input_price, output_price = PRICING[provider][model]
    cost = (input_tokens / 1_000_000 * input_price) + (output_tokens / 1_000_000 * output_price)
    return round(cost, 6)

def check_budget(company_budget: float, company_used: float, agent_budget: float, agent_used: float, estimated_cost: float) -> bool:
    """Check if there's enough budget for the operation"""
    company_remaining = company_budget - company_used
    agent_remaining = agent_budget - agent_used
    return company_remaining >= estimated_cost and agent_remaining >= estimated_cost

def estimate_cost(provider: str, model: str, prompt_length: int) -> float:
    """Estimate cost based on prompt length (rough estimate)"""
    estimated_tokens = prompt_length // 4  # ~4 chars per token
    input_tokens = estimated_tokens
    output_tokens = estimated_tokens // 2  # Assume output is half of input
    return calculate_cost(provider, model, input_tokens, output_tokens)
