#!/usr/bin/env python3
"""API Contract Validator - Validate response against expected schema."""
import json, re, sys

class ContractValidator:
    def validate(self, response, schema):
        """
        schema = {
            'required': ['id', 'name'],
            'types': {'id': 'int', 'name': 'str', 'email': 'str'},
            'patterns': {'email': r'^.+@.+\\..+$'}
        }
        """
        errors = []
        
        # Check required fields
        for field in schema.get('required', []):
            if field not in response:
                errors.append(f"Missing required field: {field}")
        
        # Check types
        for field, expected_type in schema.get('types', {}).items():
            if field in response:
                actual = type(response[field]).__name__
                if expected_type == 'int' and not isinstance(response[field], int):
                    errors.append(f"{field}: expected int, got {actual}")
                elif expected_type == 'str' and not isinstance(response[field], str):
                    errors.append(f"{field}: expected str, got {actual}")
                elif expected_type == 'bool' and not isinstance(response[field], bool):
                    errors.append(f"{field}: expected bool, got {actual}")
                elif expected_type == 'list' and not isinstance(response[field], list):
                    errors.append(f"{field}: expected list, got {actual}")
                elif expected_type == 'dict' and not isinstance(response[field], dict):
                    errors.append(f"{field}: expected dict, got {actual}")
        
        # Check patterns
        for field, pattern in schema.get('patterns', {}).items():
            if field in response and not re.match(pattern, str(response[field])):
                errors.append(f"{field}: does not match pattern {pattern}")
        
        # Check ranges
        for field, range_spec in schema.get('ranges', {}).items():
            if field in response:
                val = response[field]
                if 'min' in range_spec and val < range_spec['min']:
                    errors.append(f"{field}: {val} < min {range_spec['min']}")
                if 'max' in range_spec and val > range_spec['max']:
                    errors.append(f"{field}: {val} > max {range_spec['max']}")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors,
            'checked_fields': len(schema.get('required', [])) + len(schema.get('types', []))
        }

def main():
    if len(sys.argv) < 3:
        print("Usage: python contract_validator.py response.json schema.json")
        return
    resp = json.load(open(sys.argv[1]))
    schema = json.load(open(sys.argv[2]))
    print(json.dumps(ContractValidator().validate(resp, schema), indent=2))

if __name__ == '__main__': main()
