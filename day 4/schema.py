schema = {
    "type": "object",
    "properties": {
        "translation": {
            "type": "string"
        },
        "technical_terms": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "term": {"type": "string"},
                    "explanation": {"type": "string"}
                },
                "required": ["term", "explanation"],
                "additionalProperties": False
            }
        }
    },
    "required": ["translation", "technical_terms"],
    "additionalProperties": False
}
