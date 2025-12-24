def generate_markdown(sector: str, analysis: str):
    return f"""
# Market Analysis Report: {sector.upper()}

## Overview
{analysis}

## Conclusion
The {sector} sector offers good trade opportunities.
"""
